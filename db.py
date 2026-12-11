import sqlite3

connection = sqlite3.connect("task_manager.db")
cur = connection.cursor()

#cur.execute("""DROP TABLE Tasks;""")
def init_tasks() -> None: #create table called Tasks
    command = """CREATE TABLE IF NOT EXISTS Tasks(
        task_id INTEGER PRIMARY KEY AUTOINCREMENT,
        task_name VARCHAR CHECK(length(task_name) <= 25),
        task_description VARCHAR CHECK(length(task_description) <= 250),
        date_created DATETIME DEFAULT CURRENT_TIMESTAMP,
        active INTEGER NOT NULL DEFAULT 1
    );"""
    cur.execute(command)
    connection.commit()

def init_task_history() -> None:
    command = """CREATE TABLE IF NOT EXISTSTaskHistory (
        history_id INTEGER PRIMARY KEY AUTOINCREMENT,
        task_id INTEGER,
        action VARCHAR,
        date_changed DATETIME DEFAULT CURRENT_DATE)
        """
    cur.execute(command)
    connection.commit()

def init_db():
    init_tasks()
    init_task_history()


def add_task(name : str, description : str) -> None:
    name = name[:25]
    description = description[:250]
    cur.execute("""
    INSERT INTO Tasks (task_name, task_description)
    VALUES (?,?); """, (name, description))
    connection.commit()

def delete_task(id : int) -> bool:
    #SET TASK IN Tasks ACTIVE FIELD = 0 (NOT ACTIVE TASK)
    command = ("""
    UPDATE Tasks SET active = 0 WHERE task_id = (?) AND active = 1;
      """)
    cur.execute(command,(id,))
    if cur.rowcount == 0:
        return False
    
    #ADD TO TaskHistory TABLE
    command = ("""
    INSERT INTO TaskHistory (task_id, action)
    VALUES (?, 'deleted');
    """)
    cur.execute(command, (id,))
    
    connection.commit()
    return True



if __name__ == "__main__":
    cur.execute("DROP TABLE *")
    init_db()
    cur.execute("""SELECT * FROM Tasks;""")
    print(cur.fetchall())