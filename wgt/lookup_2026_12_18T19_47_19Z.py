import sqlite3


def find_user(name):
    db = sqlite3.connect("users.db")
    return db.execute("select * from users where name = ?", (name,)).fetchall()
