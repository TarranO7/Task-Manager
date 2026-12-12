import sqlite3
from contextlib import closing

#sqlite setup
def get_connection():
    connection = sqlite3.connect("task_manager.db")
    connection.execute("PRAGMA foreign_keys = ON")
    return connection


def init_tasks() -> None:
    """Creates Tasks Table"""
    with closing(get_connection()) as connection:
        cur = connection.cursor()

        command = """CREATE TABLE IF NOT EXISTS Tasks(
            task_id INTEGER PRIMARY KEY AUTOINCREMENT,
            task_name VARCHAR CHECK(length(task_name) <= 50),
            task_description VARCHAR CHECK(length(task_description) <= 1000),
            date_created DATETIME DEFAULT CURRENT_DATE,
            active INTEGER NOT NULL DEFAULT 1,
            completed INTEGER NOT NULL DEFAULT 0
        );"""
        cur.execute(command)
        connection.commit()

def init_task_history() -> None:
    """Creates TaskHistory Table"""
    with closing(get_connection()) as connection:
        cur = connection.cursor()

        command = """CREATE TABLE IF NOT EXISTS TaskHistory (
            history_id INTEGER PRIMARY KEY AUTOINCREMENT,
            task_id INTEGER NOT NULL,
            action VARCHAR,
            date_changed DATETIME DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (task_id) REFERENCES Tasks(task_id))
            """
        cur.execute(command)
        connection.commit()

def init_db():
    """initiates both tables in the task_manager database"""
    init_tasks()
    init_task_history()

def reset_db():
    """clears all the tables in the task_manager database"""
    with closing(get_connection()) as connection:
        cur = connection.cursor()
        cur.execute("DROP TABLE IF EXISTS TaskHistory;")
        cur.execute("DROP TABLE IF EXISTS Tasks;")
        init_db()
        connection.commit()

def add_task(name : str, description : str) -> bool:
    """takes task name and description as parameters and creates a record using that in Tables, it also will create a record in
    TaskHistory using the newly created task_id from the Task table"""
    description = description[:1000]
    name = name[:50]
    if not description.strip() or not name.strip(): #prevent any empty inputs
            return False
    with closing(get_connection()) as connection:
        cur = connection.cursor()
        command = """
        INSERT INTO Tasks (task_name, task_description)
        VALUES (?,?); 
        """
        cur.execute(command, (name, description))

        command = """  
        INSERT INTO TaskHistory (task_id, action)
        VALUES (?, 'created')
        """
        cur.execute(command, (cur.lastrowid,))

        connection.commit()
        return True

def complete_task(id : int) -> bool:
    """Changes the active value of a task from 1 (active) to 0 (not active), changes the completed column from 0 (not completed) to 1 (completed) and adds it to TaskHistory with the action "completed" """
    with closing(get_connection()) as connection:
        cur = connection.cursor()
        command = """UPDATE Tasks 
        SET active = 0, completed = 1
        WHERE task_id = ? AND active = 1
        """
        cur.execute(command, (id,))
        if cur.rowcount == 0: #nothing changed
            return False
        command = """
        INSERT INTO TaskHistory (task_id, action)
        VALUES (?, 'completed')
        """
        cur.execute(command, (id,))
        connection.commit()
        return True



def delete_task(id : int) -> bool:
    """Sets a task to 0 (false) in the active column of Tasks table and says it is deleted in the action column of TaskHistory"""
    with closing(get_connection()) as connection:
        cur = connection.cursor()
        #SET TASK IN Tasks ACTIVE FIELD = 0 (NOT ACTIVE TASK)
        command = ("""
        UPDATE Tasks SET active = 0 WHERE task_id = (?) AND active = 1;
          """)
        cur.execute(command,(id,))
        if cur.rowcount == 0: #Nothing has changed
            return False
        
        #ADD TO TaskHistory TABLE
        command = ("""
        INSERT INTO TaskHistory (task_id, action)
        VALUES (?, 'deleted');
        """)
        cur.execute(command, (id,))
        
        connection.commit()
        return True

def edit_task_name(id : int, name : str) -> bool:
    """Edits the name of a task in Tasks and adds it to TaskHistory"""
    name = name[:50]
    if not name.strip(): #prevent empty name
            return False
    with closing(get_connection()) as connection:
        cur = connection.cursor()

        command = """
        UPDATE TASKS
        SET task_name = ?
        WHERE task_id = ? AND task_name != ? AND active = 1
        """
        cur.execute(command, (name, id, name))
        if cur.rowcount == 0: #nothing changed
            return False
        command = """
        INSERT INTO TaskHistory (task_id, action)
        VALUES (?, 'name updated')
        """
        cur.execute(command, (id,))
        connection.commit()
        return True

def edit_task_description(id : int ,description : str) -> bool:
    """Edits the description of a task in Tasks and adds it to TaskHistory"""
    description = description[:1000]
    if not description.strip(): #prevent empty description
        return False
    with closing(get_connection()) as connection:
        cur = connection.cursor()
        command = """
        UPDATE Tasks
        SET task_description = ?
        WHERE task_id = ? AND active = 1 AND task_description != ?
        """
        cur.execute(command, (description, id, description))

        if cur.rowcount == 0:
            return False
        command = """
        INSERT INTO TaskHistory (task_id, action)
        VALUES (?,'description updated')
        """
        cur.execute(command, (id,))
        connection.commit()
        return True
 
def get_active_tasks() -> list:
    """returns a list of all the tasks in the Tasks table that have an active value of 1"""
    with closing(get_connection()) as connection:
        cur = connection.cursor()
        command = """
        SELECT task_id, task_name, task_description, date_created 
        FROM Tasks 
        WHERE active = 1;
        """
        cur.execute(command)
        return cur.fetchall()

def get_task_history() -> list:
    """Returns a list of all the records inside of the TaskHistory table in descending order of history_id"""
    with closing(get_connection()) as connection:
        cur = connection.cursor()
        command = """
        SELECT TaskHistory.history_id, Tasks.task_id, Tasks.task_name, TaskHistory.action, TaskHistory.date_changed 
        FROM TaskHistory
        JOIN Tasks ON Tasks.task_id = TaskHistory.task_id
        ORDER BY TaskHistory.history_id DESC;
        """
        cur.execute(command)
        return cur.fetchall()

def get_completed_tasks() -> list:
    """
    Returns a list of all the tasks that have been marked as completed in descending order of when they were completed
    """
    with closing(get_connection()) as connection:
        cur = connection.cursor()
        command = """
        SELECT Tasks.task_id, Tasks.task_name, Tasks.task_description, Tasks.date_created, TaskHistory.date_changed
        FROM Tasks 
        JOIN TaskHistory ON Tasks.task_id = TaskHistory.task_id
        WHERE Tasks.completed = 1 AND TaskHistory.action = 'completed'
        ORDER BY TaskHistory.history_id DESC; 
        """
        cur.execute(command)
        return cur.fetchall()


if __name__ == "__main__":
    with closing(get_connection()) as connection:
        cur = connection.cursor()
        reset_db()
        print(get_completed_tasks())
        add_task("db.py", "blablabla")
        connection.execute("INSERT INTO TaskHistory (task_id, action) VALUES (999, 'test')")
        add_task("make tables", "blabla2nd")
        complete_task(1)
        complete_task(2)
        print(get_completed_tasks())