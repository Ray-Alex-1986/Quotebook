# Knowledge Management System Design

## Goals
- Centralize archival knowledge in a single repository for all teams.
- Support fast retrieval via keyword and tag-based search.
- Provide note taking and contextual discussion on each knowledge item.
- Enforce role-based permissions for administrators, editors, and viewers.

## Domain Model
- **User**: identified by username and a role (`admin`, `editor`, `viewer`).
- **KnowledgeItem**: immutable identifier, title, content body, tags, author, timestamps.
- **Note**: lightweight comment bound to a knowledge item; stores author and timestamp.

## Roles and Permissions
| Role    | Create | Read | Update | Comment |
|---------|:------:|:----:|:------:|:-------:|
| Admin   | ✅     | ✅   | ✅     | ✅      |
| Editor  | ✅     | ✅   | ✅     | ✅      |
| Viewer  | ❌     | ✅   | ❌     | ✅      |

Permissions are defined in `src/kms/rbac.py` and enforced by the `KnowledgeService`.

## Storage
- JSON file store (`data/knowledge_store.json`) to keep the example self contained.
- `KnowledgeStore` wraps reads/writes and deserializes to domain objects.
- Can be swapped for a database-backed implementation later without changing the service layer.

## Services
`KnowledgeService` provides the orchestration and validation layer:
- `create_item`: create and persist knowledge with tags.
- `list_items`/`get_item`: retrieval with role checks.
- `search`: keyword and tag filters over stored items.
- `add_note`: append notes while preserving history.

## Search Strategy
- Keyword search performs lowercase substring checks over titles and bodies.
- Tag search requires all requested tags to be present on the item.

## Example Usage
A runnable demonstration is available in `main.py`:
1. Seeds demo knowledge when the store is empty.
2. Searches onboarding content as a viewer.
3. Adds a note as an editor and prints the updated note list.

Run the demo:
```bash
python main.py
```

The script emits discovered documents and appended notes, showcasing the centralized archive and role-aware interactions.
