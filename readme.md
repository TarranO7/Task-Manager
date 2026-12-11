# Task Manager

A task manager built in Python with SQLite, being turned into a Flask web app.

## Status

Early development. The database layer (`db.py`) is working:

- `Tasks` and `TaskHistory` tables, created automatically on first run
- Add tasks (name up to 50 characters, description up to 1000)
- Edit a task's name or description
- Complete or delete tasks (soft delete: tasks are marked inactive, not removed)
- Every change is logged in `TaskHistory`
- Fetch active tasks and the full history

## Planned

- Flask web interface (list, add, edit, complete, delete)
- History page

## Requirements

- Python 3.10+
- No external packages yet (uses the built-in `sqlite3`)

## Running

```
python db.py
```

This runs a short test: it creates a task, deletes it, and prints both tables. It resets the database each time, so don't run it on data you want to keep.

The database file (`task_manager.db`) is created on first run and is not tracked by git.