from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)


def get_stops():
    connection = sqlite3.connect("campusmove.db")
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM stops")

    stops = cursor.fetchall()

    connection.close()

    return stops


def find_route(start, destination):
    connection = sqlite3.connect("campusmove.db")
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            routes.id,
            routes.name,
            routes.estimated_time,
            routes.fare
        FROM routes
        JOIN route_stops AS start_route_stop
            ON routes.id = start_route_stop.route_id
        JOIN stops AS start_stop
            ON start_route_stop.stop_id = start_stop.id
        JOIN route_stops AS destination_route_stop
            ON routes.id = destination_route_stop.route_id
        JOIN stops AS destination_stop
            ON destination_route_stop.stop_id = destination_stop.id
        WHERE start_stop.name = ?
        AND destination_stop.name = ?
        AND start_route_stop.stop_order < destination_route_stop.stop_order
        LIMIT 1
    """, (start, destination))

    route = cursor.fetchone()

    if route is None:
        connection.close()
        return None

    route_id = route[0]

    cursor.execute("""
        SELECT stops.name
        FROM route_stops
        JOIN stops
            ON route_stops.stop_id = stops.id
        WHERE route_stops.route_id = ?
        ORDER BY route_stops.stop_order
    """, (route_id,))

    route_stops = cursor.fetchall()

    connection.close()

    return {
        "id": route[0],
        "name": route[1],
        "time": route[2],
        "fare": route[3],
        "stops": [stop[0] for stop in route_stops]
    }


@app.route("/")
def home():
    stops = get_stops()

    return render_template(
        "index.html",
        stops=stops
    )


@app.route("/search", methods=["POST"])
def search():

    start = request.form["start"]
    destination = request.form["destination"]

    route = find_route(start, destination)

    return render_template(
        "result.html",
        start=start,
        destination=destination,
        route=route
    )


if __name__ == "__main__":
    app.run(debug=True)