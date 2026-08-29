import sqlite3


def add_route(cursor, name, stops, estimated_time, fare):
    # Add the route
    cursor.execute(
        """
        INSERT INTO routes (name, estimated_time, fare)
        VALUES (?, ?, ?)
        """,
        (name, estimated_time, fare)
    )

    route_id = cursor.lastrowid

    # Add each stop to the route
    for order, stop_name in enumerate(stops, start=1):

        cursor.execute(
            "SELECT id FROM stops WHERE name = ?",
            (stop_name,)
        )

        result = cursor.fetchone()

        if result is None:
            print(f"ERROR: Stop '{stop_name}' does not exist.")
            continue

        stop_id = result[0]

        cursor.execute(
            """
            INSERT INTO route_stops
            (route_id, stop_id, stop_order)
            VALUES (?, ?, ?)
            """,
            (route_id, stop_id, order)
        )


connection = sqlite3.connect("campusmove.db")
cursor = connection.cursor()


# --------------------------------
# OUR CAMPUS ROUTES
# --------------------------------

add_route(
    cursor,
    "Male Hostel to University Gate",
    [
        "Male Hostel",
        "Block D",
        "Block C",
        "Block B",
        "Block A",
        "University Gate"
    ],
    5,
    100
)


add_route(
    cursor,
    "Male Hostel to Software Building",
    [
        "Male Hostel",
        "Block D",
        "Block C",
        "Block B",
        "Block A",
        "Software Building"
    ],
    7,
    100
)


add_route(
    cursor,
    "Software Building to Clinic",
    [
        "Software Building",
        "Clinic"
    ],
    3,
    100
)


add_route(
    cursor,
    "Clinic to Pharmacy Building",
    [
        "Clinic",
        "Medical Building",
        "Pharmacy Building"
    ],
    3,
    100
)


add_route(
    cursor,
    "Female Hostel to Medical Building",
    [
        "Female Hostel",
        "Pharmacy Building",
        "Medical Building"
    ],
    3,
    100
)


add_route(
    cursor,
    "Block A to Chapel",
    [
        "Block A",
        "Software Building",
        "Chapel"
    ],
    2,
    100
)


connection.commit()
connection.close()

print("Routes added successfully!")