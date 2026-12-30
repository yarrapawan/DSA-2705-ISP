import sqlite3

db = sqlite3.connect(":memory:")
db.execute("create table users (name text, password text)")
db.execute("insert into users values ('admin', '1234')")

name = input("Enter name: ")
password = input("Enter password: ")

query = "select * from users where name = ? and password = ?"
row = db.execute(query, (name, password)).fetchone()
print("Login successful" if row else "Login failed")
