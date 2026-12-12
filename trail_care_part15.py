# === Stage 15: Постраничный вывод ===
# Project: TrailCare
from typing import List, Dict, Any

TrailItem = Dict[str, Any]

DEFAULT_PAGE_SIZE = 20


def paginate(items: List[TrailItem], page: int = 1, page_size: int = DEFAULT_PAGE_SIZE) -> Dict[str, Any]:
    if page < 1:
        page = 1
    if page_size < 1:
        page_size = DEFAULT_PAGE_SIZE

    total = len(items)
    total_pages = (total + page_size - 1) // page_size if total else 0
    if total_pages < 1:
        total_pages = 1
    if page > total_pages:
        page = total_pages

    start = (page - 1) * page_size
    end = start + page_size
    page_items = items[start:end]

    return {
        "page": page,
        "page_size": page_size,
        "total": total,
        "total_pages": total_pages,
        "items": page_items,
    }


def build_url(path: str, page: int, page_size: int, base: str = "") -> str:
    if page < 1 or page_size < 1:
        return base + path
    params = f"?page={page}&page_size={page_size}"
    return base + path + params
