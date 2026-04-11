from __future__ import annotations

from typing import Iterable, List, Optional

from .models import KnowledgeItem


def _matches_query(item: KnowledgeItem, query: str) -> bool:
    query_lower = query.lower()
    return query_lower in item.title.lower() or query_lower in item.content.lower()


def _matches_tags(item: KnowledgeItem, tags: Iterable[str]) -> bool:
    item_tags = {tag.lower() for tag in item.tags}
    return all(tag.lower() in item_tags for tag in tags)


def search_items(items: List[KnowledgeItem], query: Optional[str] = None, tags: Optional[List[str]] = None) -> List[KnowledgeItem]:
    results = items
    if query:
        results = [item for item in results if _matches_query(item, query)]
    if tags:
        results = [item for item in results if _matches_tags(item, tags)]
    return results


__all__ = ["search_items"]
