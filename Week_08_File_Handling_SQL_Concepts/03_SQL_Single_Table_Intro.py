"""
TASK: 03 Sql Single Table Intro

# You will need to visit https://www.w3schools.com/python/ref_module_sqlite3.asp
Provide an SQLite database with one table- Tasks:
- Connect using Python sqlite3 import
- Run simple SELECT queries
- Insert new records
- Display table in formatted text output

TODO:
- Fill in functions
- Add demonstration code under `if __name__ == "__main__":`
"""

import sqlite3

def create_connection(db_name="student.db"):
    return sqlite3.connect(db_name)

def setup_table(conn):
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            grade INTEGER
        )
    """)
    conn.commit()

def insertrecord(conn, name, grade):
    cursor = conn.cursor()
    cursor.execute("INSERT INTO Tasks (name, grade) VALUES (?, ?)", (name, grade))
    conn.commit()

def fetchallrecords(conn):
    cursor = conn.cursor()
    cursor.execute("SELECT id, name, grade FROM students")
    return cursor.fetchall()

def displaytable(records):
    print(f"{'ID':<5} {'Name':<20} {'Grade':<5}")
    print("-" * 31)
    for record in records:
        print(f"{record[0]:<5} {record[1]:<20} {record[2]:<5}")

if __name__ == "__main__":
    connection = create_connection()
    setup_table(connection)
    insertrecord(connection, "Alice", 92)
    insertrecord(connection, "Bob", 85)
    insertrecord(connection, "Charlie", 78)
    rows = fetchallrecords(connection)
    displaytable(rows)
    connection.close()