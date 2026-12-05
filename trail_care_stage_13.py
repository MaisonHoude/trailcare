# === Stage 13: Теги ===
# Project: TrailCare
from typing import List, Optional, Dict


class TagError(Exception):
    pass


class TrailTag:
    def __init__(self, name: str):
        if not name or not name.strip():
            raise TagError("Название тега не может быть пустым")
        self.name = name.strip()

    def __str__(self) -> str:
        return self.name

    def __repr__(self) -> str:
        return f"TrailTag({self.name!r})"

    def __eq__(self, other: object) -> bool:
        if isinstance(other, TrailTag):
            return self.name == other.name
        return NotImplemented

    def __hash__(self) -> int:
        return hash(self.name)


class Trail:
    def __init__(self, name: str, length: float, status: str, check_date: Optional[str] = None):
        self.name = name
        self.length = length
        self.status = status
        self.check_date = check_date
        self._tags: Dict[str, TrailTag] = {}

    def add_tag(self, name: str) -> TrailTag:
        tag = TrailTag(name)
        if tag.name in self._tags:
            raise TagError(f"Тег {tag.name!r} уже присутствует на участке {self.name!r}")
        self._tags[tag.name] = tag
        return tag

    def remove_tag(self, name: str) -> bool:
        if name not in self._tags:
            return False
        del self._tags[name]
        return True

    def has_tag(self, name: str) -> bool:
        return name in self._tags

    def tags(self) -> List[TrailTag]:
        return list(self._tags.values())

    def get_tag(self, name: str) -> Optional[TrailTag]:
        return self._tags.get(name)

    def search_by_tag(self, name: str) -> List["Trail"]:
        return [trail for trail in self._tags.values() if trail.name == name]
