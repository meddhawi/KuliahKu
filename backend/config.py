"""Konfigurasi dan konstanta bersama untuk backend KuliahKu."""

from pathlib import Path
from zoneinfo import ZoneInfo

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_DATABASE = PROJECT_ROOT / "data" / "kuliahku.sqlite3"
DATABASE = DEFAULT_DATABASE

STATUSES = ("To Do", "In Progress", "Completed")
ASSESSMENT_TYPES = ("Tugas", "Proposal", "Demo", "Produk", "UTS", "UAS", "Lainnya")
STUDY_STATUSES = ("Belum dibuka", "Sudah dibaca", "Sudah dipahami")
WIB = ZoneInfo("Asia/Jakarta")

MAX_PDF_BYTES = 20 * 1024 * 1024  # 20 MB batas pencatatan metadata PDF
MAX_SEARCH_RESULTS = 3

COURSE_COLORS = {
    "Machine Learning": "#D9822B",
    "PPPTIK": "#2F7A57",
    "Basis Data": "#3E6FB0",
    "Deep Learning": "#A44A3F",
}

COLOR_PALETTE = (
    ("#2F7A57", "Hijau"),
    ("#D9822B", "Oranye"),
    ("#3E6FB0", "Biru"),
    ("#A44A3F", "Merah bata"),
    ("#6B5CA5", "Ungu"),
    ("#2B7A78", "Teal"),
)

DEFAULT_COURSE_COLOR = "#2F7A57"

STOP_WORDS = frozenset({
    "dan", "atau", "yang", "di", "ke", "dari", "pada", "untuk", "dengan",
    "antara", "dua", "ini", "itu", "adalah", "dalam", "ada", "akan", "bisa",
    "jelaskan", "bandingkan", "perbedaan", "metode", "cara", "materi", "tugas",
})
