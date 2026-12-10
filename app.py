import sqlite3

password = "admin123"

def get_user(username):
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    query = "SELECT * FROM users WHERE name = '" + username + "'"
    cursor.execute(query)
    return cursor.fetchall()

def average(numbers):
    total = 0
    for n in numbers:
        total = total + n
    return total / len(numbers)

def calc(x,y):
  return x/y
