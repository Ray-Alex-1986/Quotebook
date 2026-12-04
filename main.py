from pathlib import Path
from typing import List

from src.kms import KnowledgeService, KnowledgeStore, Role, User


def bootstrap_store(path: Path) -> KnowledgeService:
    store = KnowledgeStore(path=path)
    return KnowledgeService(store)


def seed_demo_data(service: KnowledgeService, admin: User) -> List[str]:
    items = []
    items.append(
        service.create_item(
            admin,
            title="Onboarding Guide",
            content="Steps for new hires including tooling, access, and project glossary.",
            tags=["onboarding", "process"],
        ).id
    )
    items.append(
        service.create_item(
            admin,
            title="Incident Postmortem: API Latency",
            content="Root cause analysis for the April latency regression and remediation plan.",
            tags=["incident", "postmortem", "api"],
        ).id
    )
    return items


def demo() -> None:
    admin = User(username="admin", role=Role.ADMIN)
    editor = User(username="editor1", role=Role.EDITOR)
    viewer = User(username="viewer1", role=Role.VIEWER)
    service = bootstrap_store(Path("data/knowledge_store.json"))

    if not service.store.list_items():
        seed_demo_data(service, admin)

    onboarding_items = service.search(viewer, query="onboarding")
    for item in onboarding_items:
        print(f"Found: {item.title} (tags: {', '.join(item.tags)})")

    target = onboarding_items[0]
    service.add_note(editor, target.id, "Updated the access request section for 2024 tools.")
    updated_item = service.get_item(viewer, target.id)
    print("Notes:")
    for note in updated_item.notes:
        print(f"- {note.created_at} | {note.author}: {note.body}")


if __name__ == "__main__":
    demo()
