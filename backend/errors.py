"""Exception domain backend KuliahKu."""


class DomainError(Exception):
    """Error dasar logika bisnis KuliahKu."""


class ValidationError(DomainError, ValueError):
    """Input pengguna tidak valid (tetap turunan ValueError untuk kompatibilitas)."""


class NotFoundError(DomainError):
    """Entitas yang diminta tidak ditemukan di basis data."""


class ConflictError(DomainError, ValueError):
    """Operasi melanggar aturan relasi atau keunikan data."""
