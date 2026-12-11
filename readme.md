# Task Manager

A task manager built in Python with SQLite, planned to become the backend of a Flask website.

## Status

Early development. Currently working:

- SQLite database setup (`Tasks` and `TaskHistory` tables)
- Adding tasks (name up to 25 characters, description up to 250)
- Soft-deleting tasks (marked inactive, with a history entry)

## Planned

- Listing, editing and completing tasks
- Command loop for terminal use
- Flask web interface

## Requirements

- Python 3.10+
- No external packages yet (uses the built-in `sqlite3`)

## Running

```
python db.py
```

The database file (`task_manager.db`) is created on first run.