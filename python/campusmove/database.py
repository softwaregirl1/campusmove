import sqlite3


def create_database():

    connection = sqlite3.connect("campusmove.db")
    cursor = connection.cursor()

    # -------------------------
    # STOPS TABLE
    # -------------------------
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS stops (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL UNIQUE
        )
    """)

    # -------------------------
    # ROUTES TABLE
    # -------------------------
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS routes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            estimated_time INTEGER NOT NULL,
            fare INTEGER
        )
    """)

    # -------------------------
    # ROUTE STOPS TABLE
    # -------------------------
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS route_stops (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            route_id INTEGER NOT NULL,
            stop_id INTEGER NOT NULL,
            stop_order INTEGER NOT NULL,

            FOREIGN KEY (route_id) REFERENCES routes(id),
            FOREIGN KEY (stop_id) REFERENCES stops(id)
        )
    """)

    # -------------------------
    # CAMPUS STOPS
    # -------------------------
    stops = [
        ("University Gate",),
        ("Block A",),
        ("Female Hostel",),
        ("Male Hostel",),
        ("Software Building",),
        ("Clinic",),
        ("Chapel",),
        ("Medical Building",),
        ("Block B",),
        ("Block C",),
        ("Block D",),
        ("Pharmacy Building",)
    ]

    cursor.executemany(
        "INSERT OR IGNORE INTO stops (name) VALUES (?)",
        stops
    )

    connection.commit()
    connection.close()


if __name__ == "__main__":
    create_database()