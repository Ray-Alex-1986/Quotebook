# Quotebook Knowledge Management System

This repository contains a lightweight Knowledge Management System (KMS) that centralizes archived information with role-aware access, search, and note-taking.

## Features
- **Single repository** for storing knowledge items with titles, content, tags, and authorship.
- **Role-based access control** for admins, editors, and viewers.
- **Search** by keyword and tag.
- **Notes** to annotate knowledge items while preserving history.

## Running the demo
```bash
python main.py
```
The script seeds sample data on first run, performs a viewer search, and appends a note as an editor.

See `docs/knowledge_management_system.md` for architecture details.
