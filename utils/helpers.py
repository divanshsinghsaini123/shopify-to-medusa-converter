"""Helper utilities for parsing and formatting CSV values."""

from typing import Any, Dict, Optional


def get_field(row: Dict[str, str], *keys: str) -> str:
    """Return the first non-empty value for any of the given column names."""
    for key in keys:
        value = row.get(key, "")
        if value is not None and str(value).strip():
            return str(value).strip()
    return ""


def parse_float(value: str) -> Optional[float]:
    if not value or not str(value).strip():
        return None
    try:
        return float(str(value).replace(",", "").strip())
    except ValueError:
        return None


def parse_int(value: str, default: int = 0) -> int:
    if not value or not str(value).strip():
        return default
    try:
        return int(float(str(value).replace(",", "").strip()))
    except ValueError:
        return default


def parse_bool(value: str, default: bool = False) -> bool:
    if value is None or not str(value).strip():
        return default
    normalized = str(value).strip().lower()
    if normalized in {"true", "yes", "1", "y"}:
        return True
    if normalized in {"false", "no", "0", "n"}:
        return False
    return default


def grams_to_kg(grams: float) -> float:
    if grams <= 0:
        return 0.0
    return round(grams / 1000, 4)


def split_tags(value: str) -> list[str]:
    if not value or not str(value).strip():
        return []
    return [tag.strip() for tag in str(value).split(",") if tag.strip()]


def normalize_status(published: bool, status: str) -> str:
    if status:
        normalized = status.strip().lower()
        if normalized in {"draft", "archived"}:
            return normalized
    return "published" if published else "draft"


def safe_str(value: Any) -> str:
    if value is None:
        return ""
    return str(value).strip()
