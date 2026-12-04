from __future__ import annotations

import json
from pathlib import Path
from typing import Dict, List

from .models import KnowledgeItem


class KnowledgeStore:
    def __init__(self, path: Path) -> None:
        self.path = path
        self.path.parent.mkdir(parents=True, exist_ok=True)
        if not self.path.exists():
            self._write([])

    def _read(self) -> List[KnowledgeItem]:
        raw = json.loads(self.path.read_text())
        return [KnowledgeItem.from_dict(item) for item in raw]

    def _write(self, items: List[KnowledgeItem]) -> None:
        serializable = [item.to_dict() for item in items]
        self.path.write_text(json.dumps(serializable, indent=2))

    def list_items(self) -> List[KnowledgeItem]:
        return self._read()

    def save_item(self, item: KnowledgeItem) -> KnowledgeItem:
        items = self._read()
        existing: Dict[str, KnowledgeItem] = {entry.id: entry for entry in items}
        existing[item.id] = item
        self._write(list(existing.values()))
        return item

    def get_item(self, item_id: str) -> KnowledgeItem | None:
        items = self._read()
        for item in items:
            if item.id == item_id:
                return item
        return None

    def replace_items(self, items: List[KnowledgeItem]) -> None:
        self._write(items)


__all__ = ["KnowledgeStore"]
