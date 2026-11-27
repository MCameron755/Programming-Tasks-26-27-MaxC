"""
TASK: 03 Simple Sql Crud

# Create Read Update Delete all with SQL
Have an SQLite table: students(id, name, score)
Implement:
- INSERT
- UPDATE
- DELETE
- SELECT
using Python

TODO:
- Fill in functions
- Add demonstration code under `if __name__ == "__main__":`
"""

import sqlite3

def create_table(conn):
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            score INTEGER NOT NULL
        )
    """)
    conn.commit()

def insert_student(conn, name, score):
    cursor = conn.cursor()
    cursor.execute("INSERT INTO students (name, score) VALUES (?, ?)", (name, score))
    conn.commit()
    return cursor.lastrowid

def update_student_score(conn, student_id, new_score):
    cursor = conn.cursor()
    cursor.execute("UPDATE students SET score = ? WHERE id = ?", (new_score, student_id))
    conn.commit()

def delete_student(conn, student_id):
    cursor = conn.cursor()
    cursor.execute("DELETE FROM students WHERE id = ?", (student_id,))
    conn.commit()

def select_all_students(conn):
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM students")
    return cursor.fetchall()

def main():
    conn = sqlite3.connect(':memory:')
    create_table(conn)
    bob_id = insert_student(conn, "Bob", 85)
    harry_id = insert_student(conn, "Harry", 75)
    print("After INSERT:", select_all_students(conn))
    update_student_score(conn, bob_id, 90)
    print("After UPDATE:", select_all_students(conn))
    delete_student(conn, harry_id)
    print("After DELETE:", select_all_students(conn))
    conn.close()

if __name__ == "__main__":
    main()