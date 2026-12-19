"""Service pencarian materi hybrid (BM25 + normalisasi ID/EN + kemiripan vektor n-gram).

Mencari pada potongan teks hasil ekstraksi PDF nyata (`material_chunks`) dan tetap
kompatibel dengan kutipan contoh PPT (`sample_quote`) bila materi belum memiliki chunk PDF.
"""

from collections import Counter
import math
import re

from backend import config, db
from backend.models import Material, SearchHit
from backend.repositories import chunks as chunk_repo
from backend.repositories import materials as mat_repo

_SHORT_KEEP = frozenset({"1nf", "2nf", "3nf", "ml", "ai", "sql", "wal", "pdf", "f1", "pk", "fk", "ui", "ux"})

_EXTRA_STOP_WORDS = frozenset({
    "apa", "bagaimana", "mengapa", "kenapa", "kapan", "siapa", "mana", "berapa",
    "sebutkan", "uraikan", "terangkan", "berikan", "contoh", "tentang", "saat",
    "ketika", "jika", "bila", "agar", "supaya", "harus", "dapat", "tidak", "bukan",
    "telah", "sudah", "belum", "masih", "saja", "lebih", "paling", "setiap", "semua",
    "what", "how", "why", "when", "where", "which", "who", "the", "and", "for",
    "with", "from", "that", "this", "are", "was", "were", "does", "can", "into",
    "explain", "describe", "compare", "difference", "between", "about", "using",
})

_ALL_STOP_WORDS = config.STOP_WORDS | _EXTRA_STOP_WORDS

# Jembatan istilah akademik dwibahasa (ID <-> EN) untuk mendukung pencarian semantik lintas bahasa
_SYNONYM_GROUPS = (
    ("database", "basis", "basisdata", "rdbms"),
    ("deadline", "tenggat", "jatuh", "batas"),
    ("classification", "klasifikasi"),
    ("clustering", "pengelompokan", "klaster", "klastering", "cluster"),
    ("regression", "regresi"),
    ("normalization", "normalisasi", "normal"),
    ("transaction", "transaksi"),
    ("atomic", "atomik", "atomicity", "atomisitas"),
    ("index", "indeks", "pengindeksan", "indexing", "btree"),
    ("testing", "pengujian", "uji", "test"),
    ("architecture", "arsitektur", "lapisan", "berlapis"),
    ("evaluation", "evaluasi", "metrik", "metric"),
    ("precision", "presisi"),
    ("recall", "perolehan"),
    ("scan", "pindaian", "gambar", "ocr"),
    ("quote", "kutipan", "citation", "sitasi", "rujukan"),
    ("page", "halaman"),
    ("backup", "cadangan", "pemulihan", "recovery", "rollback"),
    ("license", "lisensi", "izin", "hak"),
    ("privacy", "privasi", "pribadi"),
    ("supervised", "terawasi"),
    ("unsupervised", "klasterisasi"),
    ("overfitting", "generalization", "generalisasi", "regularisasi", "regularization"),
    ("validation", "validasi", "silang", "kfold"),
    ("semantic", "semantik", "makna", "embedding", "vektor"),
    ("persistence", "persistensi", "tersimpan", "sqlite"),
    ("foreign", "asing", "referential", "referensial"),
    ("primary", "primer", "utama"),
    ("isolation", "isolasi", "konkurensi", "concurrency"),
    ("risk", "risiko", "mitigasi", "mitigation"),
)

_SYNONYM_MAP: dict[str, frozenset[str]] = {}
for _group in _SYNONYM_GROUPS:
    _gset = frozenset(_group)
    for _term in _group:
        _SYNONYM_MAP[_term] = _SYNONYM_MAP.get(_term, frozenset()) | _gset


def _stem_token(tok: str) -> str:
    """Stemming ringan untuk sufiks/prefiks umum Indonesia dan Inggris."""
    w = tok.lower()
    if len(w) <= 4 or w in _SHORT_KEEP:
        return w
    for suf in ("kannya", "annya", "inya", "nya", "kan", "tion", "ing", "ies"):
        if w.endswith(suf) and len(w) - len(suf) >= 4:
            w = w[: -len(suf)]
            break
    else:
        for suf in ("an", "ed", "es", "s"):
            if w.endswith(suf) and len(w) - len(suf) >= 4:
                w = w[: -len(suf)]
                break
    for pref in ("meng", "meny", "mem", "men", "peng", "pen", "ber", "ter", "per", "di", "ke"):
        if w.startswith(pref) and len(w) - len(pref) >= 4:
            candidate = w[len(pref) :]
            if candidate not in _ALL_STOP_WORDS:
                w = candidate
                break
    return w


def tokenize(text: str) -> list[str]:
    """Ekstrak token kata kunci bermakna dari kueri atau teks dokumen."""
    raw_tokens = re.findall(r"[a-zA-Z0-9]+", (text or "").lower())
    seen: set[str] = set()
    tokens: list[str] = []
    for tok in raw_tokens:
        if (len(tok) >= 3 or tok in _SHORT_KEEP) and tok not in _ALL_STOP_WORDS and tok not in seen:
            seen.add(tok)
            tokens.append(tok)
    return tokens


def _expand_token(tok: str) -> set[str]:
    stem = _stem_token(tok)
    expanded = {tok, stem}
    for base in (tok, stem):
        if base in _SYNONYM_MAP:
            expanded.update(_SYNONYM_MAP[base])
            expanded.update(_stem_token(s) for s in _SYNONYM_MAP[base])
    return expanded


def _char_ngrams(text: str) -> Counter[str]:
    clean = " ".join(re.findall(r"[a-z0-9]+", (text or "").lower()))
    if len(clean) < 3:
        return Counter()
    grams: Counter[str] = Counter()
    for n in (3, 4):
        for i in range(len(clean) - n + 1):
            g = clean[i : i + n]
            if " " not in g:
                grams[g] += 1
    return grams


def _cosine_similarity(vec_a: Counter[str], vec_b: Counter[str]) -> float:
    if not vec_a or not vec_b:
        return 0.0
    if len(vec_a) > len(vec_b):
        vec_a, vec_b = vec_b, vec_a
    dot = sum(val * vec_b[k] for k, val in vec_a.items() if k in vec_b)
    if dot <= 0:
        return 0.0
    norm_a = math.sqrt(sum(v * v for v in vec_a.values()))
    norm_b = math.sqrt(sum(v * v for v in vec_b.values()))
    return dot / (norm_a * norm_b) if norm_a and norm_b else 0.0


def _excerpt_around_matches(text: str, matched_terms: list[str], max_chars: int = 340) -> str:
    compact = re.sub(r"\s+", " ", (text or "")).strip()
    if len(compact) <= max_chars:
        return compact
    low = compact.lower()
    first_pos = len(compact)
    for term in matched_terms:
        idx = low.find(term.lower())
        if 0 <= idx < first_pos:
            first_pos = idx
    if first_pos == len(compact):
        start = 0
    else:
        start = max(0, first_pos - 70)
        if start > 0:
            space_idx = compact.find(" ", start)
            if 0 <= space_idx < first_pos:
                start = space_idx + 1
    end = min(len(compact), start + max_chars)
    snippet = compact[start:end]
    if end < len(compact):
        snippet = snippet.rsplit(" ", 1)[0].rstrip(" ,;:") + "…"
    if start > 0:
        snippet = "…" + snippet
    return snippet


def search_materials(
    course_id: int,
    query: str,
    limit: int = config.MAX_SEARCH_RESULTS,
    db_path=None,
) -> list[SearchHit]:
    """Cari potongan materi relevan pada satu mata kuliah (PDF nyata & simulasi contoh)."""
    tokens = tokenize(query)
    if not tokens:
        return []

    with db.readonly_connection(db_path) as conn:
        materials = mat_repo.list_by_course(conn, course_id)
        chunks_by_mat = chunk_repo.list_by_course(conn, course_id)

    # Kumpulkan kandidat (prioritas chunk PDF nyata; fallback ke sample_quote bila belum ada chunk)
    candidates: list[tuple[Material, int, str, str]] = []
    for mat in materials:
        if not mat.can_index:
            continue
        mat_chunks = chunks_by_mat.get(mat.id, [])
        if mat_chunks:
            for ch in mat_chunks:
                candidates.append((mat, ch.page_number, ch.content, "pdf"))
        elif mat.sample_quote.strip():
            candidates.append((mat, mat.sample_page, mat.sample_quote, "sample"))

    if not candidates:
        return []

    # Pra-komputasi indeks dokumen untuk pembobotan BM25-IDF
    doc_word_sets: list[set[str]] = []
    doc_stem_sets: list[set[str]] = []
    doc_title_sets: list[set[str]] = []
    doc_title_stems: list[set[str]] = []
    df_counts: Counter[str] = Counter()

    for mat, _, content, _ in candidates:
        c_words = set(re.findall(r"[a-zA-Z0-9]+", content.lower()))
        c_stems = {_stem_token(w) for w in c_words}
        t_words = set(re.findall(r"[a-zA-Z0-9]+", mat.title.lower()))
        t_stems = {_stem_token(w) for w in t_words}
        doc_word_sets.append(c_words)
        doc_stem_sets.append(c_stems)
        doc_title_sets.append(t_words)
        doc_title_stems.append(t_stems)
        combined = c_words | c_stems | t_words | t_stems
        for w in combined:
            df_counts[w] += 1

    total_docs = len(candidates)
    query_ngrams = _char_ngrams(" ".join(tokens))
    expanded_tokens = [(tok, _expand_token(tok)) for tok in tokens]

    best_per_page: dict[tuple[int, int], SearchHit] = {}
    for idx, (mat, page_no, content, source_mode) in enumerate(candidates):
        c_words = doc_word_sets[idx]
        c_stems = doc_stem_sets[idx]
        t_words = doc_title_sets[idx]
        t_stems = doc_title_stems[idx]

        matched_highlight: list[str] = []
        exact_hits = 0
        semantic_hits = 0
        lexical_score = 0.0

        for tok, variants in expanded_tokens:
            stem = _stem_token(tok)
            df = max(1, df_counts.get(tok, 0), df_counts.get(stem, 0))
            idf = math.log((total_docs + 1.0) / (df + 0.5)) + 1.0

            in_exact = tok in c_words
            in_title_exact = tok in t_words
            in_stem_or_syn = bool(variants & (c_words | c_stems))
            in_title_sem = bool(variants & (t_words | t_stems))

            if in_exact:
                exact_hits += 1
                semantic_hits += 1
                lexical_score += 2.2 * idf
                matched_highlight.append(tok)
                if in_title_exact:
                    lexical_score += 0.65 * idf
            elif in_stem_or_syn:
                semantic_hits += 1
                lexical_score += 1.45 * idf
                # Pilih kata aktual yang ada pada isi agar highlight akurat
                actual = next((w for w in c_words if w in variants or _stem_token(w) in variants), tok)
                matched_highlight.append(actual)
                if in_title_sem:
                    lexical_score += 0.4 * idf
            elif in_title_exact or in_title_sem:
                semantic_hits += 1
                lexical_score += 0.75 * idf
                matched_highlight.append(tok)

        if semantic_hits == 0:
            continue

        coverage = semantic_hits / len(tokens)
        char_sim = _cosine_similarity(query_ngrams, _char_ngrams(content))

        # Gerbang ambang batas agar pertanyaan tanpa jawaban bersih mengembalikan "Materi belum ditemukan"
        if source_mode == "pdf":
            if len(tokens) >= 4 and semantic_hits < 2 and char_sim < 0.24:
                continue
            if len(tokens) >= 3 and exact_hits == 0 and semantic_hits < 2 and char_sim < 0.22:
                continue
            if len(tokens) >= 2 and coverage < 0.25 and exact_hits < 1 and char_sim < 0.20:
                continue
            if lexical_score < 1.35 and char_sim < 0.22:
                continue

        combined_score = round(lexical_score + (char_sim * 3.0) + (coverage * 1.5), 4)
        unique_terms = tuple(dict.fromkeys(matched_highlight))
        quote_display = (
            _excerpt_around_matches(content, list(unique_terms))
            if source_mode == "pdf"
            else content
        )
        hit = SearchHit(
            material=mat,
            score=combined_score,
            matched_terms=unique_terms,
            page_number=page_no,
            quote=quote_display,
            source_mode=source_mode,
        )
        page_key = (mat.id, page_no)
        prev = best_per_page.get(page_key)
        if prev is None or hit.score > prev.score:
            best_per_page[page_key] = hit

    ranked = sorted(
        best_per_page.values(),
        key=lambda h: (-h.score, -len(h.matched_terms), h.material.id, h.page_number),
    )
    return ranked[: max(1, limit)]
