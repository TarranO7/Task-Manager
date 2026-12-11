import sqlite3

connection = sqlite3.connect("task_manager.db")
cur = connection.cursor()

#cur.execute("""DROP TABLE Tasks;""")
def init_db():
    cur.execute("""CREATE TABLE IF NOT EXISTS Tasks(
    task_id INTEGER PRIMARY KEY AUTOINCREMENT,
    task_name VARCHAR CHECK(length(task_name) <= 25),
    task_description VARCHAR CHECK(length(task_description) <= 250),
    date_created DATETIME DEFAULT CURRENT_TIMESTAMP);""")
    connection.commit()

def add_task(name : str, description : str) -> None:
    name = name[:25]
    description = description[:250]
    cur.execute("""
    INSERT INTO Tasks (task_name, task_description)
    VALUES (?,?); """, (name, description))
    connection.commit()

if __name__ == "__main__":
    init_db()
    cur.execute("""SELECT * FROM Tasks;""")
    print(cur.fetchall())