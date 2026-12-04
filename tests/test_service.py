import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from src.kms import KnowledgeService, KnowledgeStore, Role, User


class KnowledgeServiceTests(unittest.TestCase):
    def test_create_and_search_items(self):
        with TemporaryDirectory() as tmpdir:
            store_path = Path(tmpdir) / "store.json"
            service = KnowledgeService(KnowledgeStore(store_path))
            admin = User(username="alice", role=Role.ADMIN)
            viewer = User(username="bob", role=Role.VIEWER)

            item = service.create_item(admin, "API Guide", "How to use the API", ["api", "guide"])
            fetched = service.get_item(viewer, item.id)
            self.assertEqual(fetched.title, "API Guide")

            results = service.search(viewer, query="api")
            self.assertTrue(any(result.id == item.id for result in results))

    def test_notes_and_permissions(self):
        with TemporaryDirectory() as tmpdir:
            store_path = Path(tmpdir) / "store.json"
            service = KnowledgeService(KnowledgeStore(store_path))
            admin = User(username="alice", role=Role.ADMIN)
            viewer = User(username="bob", role=Role.VIEWER)
            editor = User(username="ed", role=Role.EDITOR)

            item = service.create_item(admin, "Incident", "Postmortem", ["incident"])
            service.add_note(editor, item.id, "Needs follow-up actions.")
            updated = service.get_item(viewer, item.id)

            self.assertEqual(len(updated.notes), 1)
            self.assertEqual(updated.notes[0].author, "ed")


if __name__ == "__main__":
    unittest.main()
