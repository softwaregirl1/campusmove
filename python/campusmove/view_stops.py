import sqlite3

connection = sqlite3.connect("campusmove.db")
cursor = connection.cursor()

cursor.execute("SELECT * FROM stops")

stops = cursor.fetchall()

for stop in stops:
    print(stop)

connection.close()