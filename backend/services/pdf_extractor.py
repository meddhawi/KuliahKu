"""Ekstraksi teks per halaman dari berkas PDF (PyMuPDF) beserta pemecahan chunk."""

from dataclasses import dataclass
import re

from backend import config
from backend.errors import ValidationError

_MIN_ALNUM_CHARS = 25
_TARGET_CHUNK_CHARS = 480
_MAX_CHUNK_CHARS = 680
_OVERLAP_SENTENCES = 1


@dataclass(frozen=True)
class ExtractedChunk:
    page_number: int
    chunk_index: int
    content: str


@dataclass(frozen=True)
class ExtractedPDF:
    page_count: int
    readable_pages: int
    chunks: tuple[ExtractedChunk, ...]
    preview_page: int
    preview_quote: str


def _normalize_page_text(raw_text: str) -> str:
    text = (raw_text or "").replace("\r\n", "\n").replace("\r", "\n")
    text = re.sub(r"-\n(?=[a-zA-Z])", "", text)
    lines = [re.sub(r"[ \t]+", " ", ln).strip() for ln in text.split("\n")]
    paragraphs: list[str] = []
    buf: list[str] = []
    for ln in lines:
        if not ln:
            if buf:
                paragraphs.append(" ".join(buf))
                buf = []
        else:
            buf.append(ln)
    if buf:
        paragraphs.append(" ".join(buf))
    return "\n\n".join(paragraphs).strip()


def _split_sentences(paragraph: str) -> list[str]:
    parts = re.split(r"(?<=[.!?])\s+", paragraph.strip())
    return [p.strip() for p in parts if p.strip()]


def chunk_page_text(page_number: int, text: str) -> list[ExtractedChunk]:
    """Pecah teks satu halaman menjadi beberapa potongan kontekstual yang bertumpang tindih."""
    cleaned = _normalize_page_text(text)
    if not cleaned:
        return []

    units: list[str] = []
    for para in cleaned.split("\n\n"):
        para = para.strip()
        if not para:
            continue
        if len(para) <= _TARGET_CHUNK_CHARS:
            units.append(para)
        else:
            units.extend(_split_sentences(para))

    chunks: list[str] = []
    current: list[str] = []
    current_len = 0

    for unit in units:
        if len(unit) > _MAX_CHUNK_CHARS:
            if current:
                chunks.append(" ".join(current))
                current = []
                current_len = 0
            for start in range(0, len(unit), _TARGET_CHUNK_CHARS):
                piece = unit[start : start + _MAX_CHUNK_CHARS].strip()
                if piece:
                    chunks.append(piece)
            continue

        projected = current_len + (1 if current else 0) + len(unit)
        if current and projected > _TARGET_CHUNK_CHARS:
            chunks.append(" ".join(current))
            carry = current[-_OVERLAP_SENTENCES:] if _OVERLAP_SENTENCES > 0 else []
            current = list(carry)
            current_len = sum(len(s) for s in current) + max(0, len(current) - 1)
        current.append(unit)
        current_len += (1 if len(current) > 1 else 0) + len(unit)

    if current:
        final_text = " ".join(current)
        if not chunks or final_text != chunks[-1]:
            chunks.append(final_text)

    return [
        ExtractedChunk(page_number=page_number, chunk_index=idx, content=chunk_text)
        for idx, chunk_text in enumerate(chunks)
        if chunk_text.strip()
    ]


def _build_preview_quote(text: str, max_chars: int = 300) -> str:
    compact = re.sub(r"\s+", " ", (text or "")).strip()
    if len(compact) <= max_chars:
        return compact
    cut = compact[:max_chars].rsplit(" ", 1)[0].rstrip(" ,;:")
    return f"{cut}…"


def extract_pdf_bytes(data: bytes, filename: str = "") -> ExtractedPDF:
    """Validasi dan ekstrak teks per halaman dari byte berkas PDF dengan PyMuPDF."""
    cleaned_name = (filename or "").strip()
    if cleaned_name and not cleaned_name.lower().endswith(".pdf"):
        raise ValidationError("Berkas yang dipilih harus berformat .pdf.")
    if not data:
        raise ValidationError("Berkas PDF kosong dan tidak dapat dibaca.")
    if len(data) > config.MAX_PDF_BYTES:
        max_mb = config.MAX_PDF_BYTES // (1024 * 1024)
        raise ValidationError(f"Ukuran berkas PDF melebihi batas {max_mb} MB.")
    if not data[:1024].lstrip().startswith(b"%PDF-"):
        raise ValidationError("Berkas bukan dokumen PDF yang valid atau berkas rusak.")

    try:
        import pymupdf
    except ImportError as exc:
        raise ValidationError("Pustaka pembaca PDF (PyMuPDF) belum terpasang pada lingkungan ini.") from exc

    try:
        doc = pymupdf.open(stream=data, filetype="pdf")
    except Exception as exc:
        raise ValidationError("Berkas bukan dokumen PDF yang valid atau berkas rusak.") from exc

    try:
        if doc.is_encrypted and not doc.authenticate(""):
            raise ValidationError("Berkas PDF terkunci kata sandi sehingga teksnya tidak dapat dibaca.")
        page_count = int(doc.page_count)
        if page_count < 1:
            raise ValidationError("Berkas PDF tidak memiliki halaman yang dapat dibaca.")

        all_chunks: list[ExtractedChunk] = []
        readable_pages = 0
        total_alnum = 0
        preview_page = 1
        preview_quote = ""

        for page_idx in range(page_count):
            page_no = page_idx + 1
            raw_text = doc.load_page(page_idx).get_text("text") or ""
            normalized = _normalize_page_text(raw_text)
            alnum_len = len(re.findall(r"[a-zA-Z0-9]", normalized))
            if alnum_len > 0:
                readable_pages += 1
                total_alnum += alnum_len
                page_chunks = chunk_page_text(page_no, normalized)
                all_chunks.extend(page_chunks)
                if not preview_quote and page_chunks:
                    preview_page = page_no
                    preview_quote = _build_preview_quote(page_chunks[0].content)

        if total_alnum < _MIN_ALNUM_CHARS or not all_chunks:
            raise ValidationError(
                "Teks tidak ditemukan dalam PDF ini (kemungkinan PDF pindaian/gambar). "
                "Aplikasi saat ini hanya membaca PDF berbasis teks."
            )

        return ExtractedPDF(
            page_count=page_count,
            readable_pages=readable_pages,
            chunks=tuple(all_chunks),
            preview_page=preview_page,
            preview_quote=preview_quote,
        )
    finally:
        doc.close()
