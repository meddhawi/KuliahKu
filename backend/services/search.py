"""Service simulasi pencarian kata kunci pada kutipan contoh (belum membaca isi PDF)."""

import re

from backend import config, db
from backend.models import SearchHit
from backend.repositories import materials as mat_repo


def tokenize(text: str) -> list[str]:
    raw_tokens = re.findall(r"[a-zA-Z0-9]+", (text or "").lower())
    seen: set[str] = set()
    tokens: list[str] = []
    for tok in raw_tokens:
        if len(tok) >= 3 and tok not in config.STOP_WORDS and tok not in seen:
            seen.add(tok)
            tokens.append(tok)
    return tokens


def search_materials(
    course_id: int,
    query: str,
    limit: int = config.MAX_SEARCH_RESULTS,
    db_path=None,
) -> list[SearchHit]:
    tokens = tokenize(query)
    if not tokens:
        return []
    with db.readonly_connection(db_path) as conn:
        rows = mat_repo.list_by_course(conn, course_id)

    hits: list[SearchHit] = []
    for mat in rows:
        if not mat.can_index or not mat.sample_quote.strip():
            continue
        quote_words = set(re.findall(r"[a-zA-Z0-9]+", mat.sample_quote.lower()))
        title_words = set(re.findall(r"[a-zA-Z0-9]+", mat.title.lower()))
        matched: list[str] = []
        score = 0
        for tok in tokens:
            in_quote = tok in quote_words
            in_title = tok in title_words
            if in_quote or in_title:
                matched.append(tok)
                if in_quote:
                    score += 2
                if in_title:
                    score += 1
        if matched:
            hits.append(SearchHit(material=mat, score=score, matched_terms=tuple(matched)))

    hits.sort(key=lambda h: (-h.score, -len(h.matched_terms), h.material.id))
    return hits[: max(1, limit)]
