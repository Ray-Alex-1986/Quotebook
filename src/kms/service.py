from __future__ import annotations

from typing import List

from .models import KnowledgeItem, Note, Role, User
from .rbac import ACTION_COMMENT, ACTION_CREATE, ACTION_READ, ROLE_PERMISSIONS, is_allowed
from .search import search_items
from .storage import KnowledgeStore


class AuthorizationError(PermissionError):
    pass


class KnowledgeService:
    def __init__(self, store: KnowledgeStore) -> None:
        self.store = store

    def _require(self, user: User, action: str) -> None:
        if not is_allowed(user.role, action):
            allowed = ", ".join(sorted(ROLE_PERMISSIONS[user.role]))
            raise AuthorizationError(f"{user.username} cannot perform '{action}'. Allowed actions: {allowed}")

    def create_item(self, user: User, title: str, content: str, tags: List[str]) -> KnowledgeItem:
        self._require(user, ACTION_CREATE)
        item = KnowledgeItem.new(title=title, content=content, tags=tags, created_by=user.username)
        return self.store.save_item(item)

    def list_items(self, user: User) -> List[KnowledgeItem]:
        self._require(user, ACTION_READ)
        return self.store.list_items()

    def get_item(self, user: User, item_id: str) -> KnowledgeItem:
        self._require(user, ACTION_READ)
        item = self.store.get_item(item_id)
        if not item:
            raise KeyError(f"Item {item_id} not found")
        return item

    def add_note(self, user: User, item_id: str, body: str) -> KnowledgeItem:
        self._require(user, ACTION_COMMENT)
        item = self.get_item(user, item_id)
        item.notes.append(Note(author=user.username, body=body))
        return self.store.save_item(item)

    def search(self, user: User, query: str | None = None, tags: List[str] | None = None) -> List[KnowledgeItem]:
        self._require(user, ACTION_READ)
        items = self.store.list_items()
        return search_items(items, query=query, tags=tags)


__all__ = ["KnowledgeService", "AuthorizationError"]
