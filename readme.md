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

- Flask app (`app.py`) serving the main page and a small JSON API
- `index.html` with the task table and an add-task form
- JavaScript (`fetch`) loads the active tasks into the table and adds new tasks without reloading the page
- In progress: click a cell to edit a task's name or description

## Planned

- Done and delete buttons on each task
- Completed tasks and history pages
- Styling

## API routes

| Method | Route        | What it does                               |
|--------|--------------|--------------------------------------------|
| GET    | `/`          | Serves the main page                       |
| GET    | `/tasks`     | Returns all active tasks as JSON           |
| POST   | `/tasks/add` | Adds a task (JSON body: name, description) |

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
├── app.py            Flask app and API routes
├── db.py             all SQL and database access
├── static/
│   ├── script.js     fetches tasks and updates the page
│   └── style.css     styling
└── templates/
    └── index.html    main page
```

`db.py` is the only file that imports `sqlite3`, so the web layer never touches SQL directly.

## Requirements

- Python 3.10+
- Flask

## Running

Set up a virtual environment and install Flask:

```
python3 -m venv venv
source venv/bin/activate
pip install flask
```

Start the app and open http://127.0.0.1:5000 in a browser:

```
python app.py
```

The database file (`task_manager.db`) is created on first run and is not tracked by git.