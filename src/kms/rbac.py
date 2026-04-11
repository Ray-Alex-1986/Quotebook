from __future__ import annotations

from typing import Set

from .models import Role


ACTION_CREATE = "create"
ACTION_READ = "read"
ACTION_UPDATE = "update"
ACTION_COMMENT = "comment"


ROLE_PERMISSIONS = {
    Role.ADMIN: {ACTION_CREATE, ACTION_READ, ACTION_UPDATE, ACTION_COMMENT},
    Role.EDITOR: {ACTION_CREATE, ACTION_READ, ACTION_UPDATE, ACTION_COMMENT},
    Role.VIEWER: {ACTION_READ, ACTION_COMMENT},
}


def is_allowed(role: Role, action: str) -> bool:
    permissions: Set[str] = ROLE_PERMISSIONS.get(role, set())
    return action in permissions


__all__ = [
    "ACTION_CREATE",
    "ACTION_READ",
    "ACTION_UPDATE",
    "ACTION_COMMENT",
    "ROLE_PERMISSIONS",
    "is_allowed",
]
