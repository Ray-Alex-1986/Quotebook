from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from typing import List
import uuid


class Role(str, Enum):
    ADMIN = "admin"
    EDITOR = "editor"
    VIEWER = "viewer"


@dataclass
class User:
    username: str
    role: Role


@dataclass
class Note:
    author: str
    body: str
    created_at: str = field(default_factory=lambda: datetime.utcnow().isoformat())


@dataclass
class KnowledgeItem:
    id: str
    title: str
    content: str
    tags: List[str]
    created_by: str
    created_at: str = field(default_factory=lambda: datetime.utcnow().isoformat())
    notes: List[Note] = field(default_factory=list)

    @classmethod
    def new(cls, title: str, content: str, tags: List[str], created_by: str) -> "KnowledgeItem":
        return cls(id=str(uuid.uuid4()), title=title, content=content, tags=tags, created_by=created_by)

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "title": self.title,
            "content": self.content,
            "tags": self.tags,
            "created_by": self.created_by,
            "created_at": self.created_at,
            "notes": [note.__dict__ for note in self.notes],
        }

    @classmethod
    def from_dict(cls, data: dict) -> "KnowledgeItem":
        item = cls(
            id=data["id"],
            title=data["title"],
            content=data["content"],
            tags=data.get("tags", []),
            created_by=data["created_by"],
            created_at=data.get("created_at", datetime.utcnow().isoformat()),
            notes=[Note(**note) for note in data.get("notes", [])],
        )
        return item


__all__ = ["Role", "User", "Note", "KnowledgeItem"]
