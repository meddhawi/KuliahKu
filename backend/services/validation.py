"""Fungsi validasi input terpusat untuk semua service backend."""

import re
from datetime import datetime, timezone
from typing import Optional

from backend import config
from backend.errors import ValidationError

_HEX_COLOR_RE = re.compile(r"^#[0-9a-fA-F]{6}$")


def require_text(value: Optional[str], error_message: str) -> str:
    cleaned = (value or "").strip()
    if not cleaned:
        raise ValidationError(error_message)
    return cleaned


def clean_optional_text(value: Optional[str]) -> str:
    return (value or "").strip()


def validate_status(status: str) -> str:
    if status not in config.STATUSES:
        raise ValidationError("Status tugas tidak dikenal.")
    return status


def validate_color(color: Optional[str], fallback_index: int = 0) -> str:
    if not color:
        return config.COLOR_PALETTE[fallback_index % len(config.COLOR_PALETTE)][0]
    cleaned = color.strip()
    if not _HEX_COLOR_RE.match(cleaned):
        raise ValidationError("Format warna penanda tidak valid (gunakan kode hex #RRGGBB).")
    return cleaned.upper()


def to_utc_iso(dt: Optional[datetime]) -> Optional[str]:
    if dt is None:
        return None
    if dt.utcoffset() is None:
        raise ValidationError("Tenggat perlu zona waktu.")
    return dt.astimezone(timezone.utc).isoformat()


def validate_pdf_upload(filename: str, file_size_bytes: int) -> tuple[str, int]:
    cleaned_name = (filename or "").strip()
    size = max(0, int(file_size_bytes or 0))
    if cleaned_name and not cleaned_name.lower().endswith(".pdf"):
        raise ValidationError("Berkas yang dipilih harus berformat .pdf.")
    if size > config.MAX_PDF_BYTES:
        max_mb = config.MAX_PDF_BYTES // (1024 * 1024)
        raise ValidationError(f"Ukuran berkas PDF melebihi batas {max_mb} MB.")
    return cleaned_name, size


def validate_pages(page_count: int, sample_page: int) -> tuple[int, int]:
    pages = int(page_count or 1)
    sample = int(sample_page or 1)
    if pages < 1:
        raise ValidationError("Jumlah halaman minimal 1.")
    if sample < 1:
        raise ValidationError("Halaman kutipan minimal 1.")
    if sample > pages:
        raise ValidationError("Halaman kutipan tidak boleh melebihi jumlah halaman dokumen.")
    return pages, sample


def validate_weight(weight) -> float:
    try:
        value = float(0 if weight is None else weight)
    except (TypeError, ValueError) as exc:
        raise ValidationError("Bobot nilai harus berupa angka antara 0 dan 100.") from exc
    if value < 0 or value > 100:
        raise ValidationError("Bobot nilai harus di antara 0 dan 100%.")
    return round(value, 2)


def validate_assessment_type(assessment_type: Optional[str]) -> str:
    cleaned = (assessment_type or "Tugas").strip()
    if cleaned not in config.ASSESSMENT_TYPES:
        raise ValidationError("Jenis penilaian tidak dikenal.")
    return cleaned


def validate_source_url(url: Optional[str]) -> str:
    cleaned = (url or "").strip()
    if not cleaned:
        return ""
    lowered = cleaned.lower()
    if not (lowered.startswith("https://") or lowered.startswith("http://")):
        raise ValidationError("Tautan sumber harus diawali http:// atau https://.")
    return cleaned


def validate_study_status(status: Optional[str]) -> str:
    cleaned = (status or "Belum dibuka").strip()
    if cleaned not in config.STUDY_STATUSES:
        raise ValidationError("Status pemahaman materi tidak dikenal.")
    return cleaned
