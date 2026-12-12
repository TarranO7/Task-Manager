# Task Manager

A task manager built with Python and SQLite, being turned into a Flask web app. Tasks are stored in a two-table SQL database, and every change is recorded in a history table.

## Status

Work in progress.

**Database layer (`db.py`): working**

- `Tasks` and `TaskHistory` tables, created automatically on first run
- Foreign key from `TaskHistory` to `Tasks`, enforced with `PRAGMA foreign_keys = ON`
- Add tasks (name up to 50 characters, description up to 1000), with empty input rejected
- Edit a task's name or description
- Complete tasks (`completed` flag) and soft-delete tasks (`active` flag), so no data is ever lost
- Every action is logged in `TaskHistory` with a timestamp
- Queries for active tasks, completed tasks and the full history (joins `TaskHistory` to `Tasks`)

**Web interface: in progress**

- Flask app serving the main page (`app.py`)
- `index.html` layout with the task table and an add-task form
- Not connected to the database yet

## Planned

- JSON API routes for add, edit, complete and delete
- JavaScript (`fetch`) to load and update the task table without reloading the page
- Completed tasks and history pages
- Styling

## Database schema

```sql
CREATE TABLE Tasks (
    task_id          INTEGER PRIMARY KEY AUTOINCREMENT,
    task_name        VARCHAR CHECK(length(task_name) <= 50),
    task_description VARCHAR CHECK(length(task_description) <= 1000),
    date_created     DATETIME DEFAULT CURRENT_DATE,
    active           INTEGER NOT NULL DEFAULT 1,
    completed        INTEGER NOT NULL DEFAULT 0
);

CREATE TABLE TaskHistory (
    history_id   INTEGER PRIMARY KEY AUTOINCREMENT,
    task_id      INTEGER NOT NULL,
    action       VARCHAR,
    date_changed DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (task_id) REFERENCES Tasks(task_id)
);
```

Deleting or completing a task sets `active = 0` instead of removing the row, so the history always has a task to point to. Completed tasks also get `completed = 1`.

Example query (the history view):

```sql
SELECT TaskHistory.history_id, Tasks.task_id, Tasks.task_name,
       TaskHistory.action, TaskHistory.date_changed
FROM TaskHistory
JOIN Tasks ON Tasks.task_id = TaskHistory.task_id
ORDER BY TaskHistory.history_id DESC;
```

## Project structure

```
Task-Manager/
├── app.py          Flask app
├── db.py           all SQL and database access
├── static/         CSS and JavaScript
└── templates/
    └── index.html  main page
```

`db.py` is the only file that imports `sqlite3`, so the web layer never touches SQL directly.

## Requirements

- Python 3.10+
- Flask (`pip install flask`)

## Running

```
python app.py
```

Then open http://127.0.0.1:5000 in a browser.

The database file (`task_manager.db`) is created on first run and is not tracked by git. During development the database is reset each time the app starts.