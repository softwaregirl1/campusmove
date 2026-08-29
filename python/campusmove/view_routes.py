import sqlite3


connection = sqlite3.connect("campusmove.db")
cursor = connection.cursor()

cursor.execute("""
    SELECT
        routes.id,
        routes.name,
        routes.estimated_time,
        routes.fare
    FROM routes
""")

routes = cursor.fetchall()

for route in routes:
    print(route)

connection.close()