from flask import Flask, render_template, request
import json
from pathlib import Path

app = Flask(__name__)

BASE_DIR = Path(__file__).parent
FLIGHTS_FILE = BASE_DIR / "flights.json"


def load_flights():
    with open(FLIGHTS_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def parse_time_to_minutes(time_text):
    time_part, meridiem = time_text.split()
    hour, minute = map(int, time_part.split(":"))

    if meridiem.upper() == "PM" and hour != 12:
        hour += 12
    if meridiem.upper() == "AM" and hour == 12:
        hour = 0

    return hour * 60 + minute


def enrich_flight(flight):
    total_price = flight["baseFare"] + flight["taxes"] + flight["fees"]
    standard_price = total_price + 65
    return {
        **flight,
        "totalPrice": total_price,
        "standardPrice": standard_price,
        "stopsLabel": "Nonstop" if flight["stops"] == 0 else f'{flight["stops"]} Stop',
    }


def sort_flights(flights, sort_by):
    if sort_by == "price_low":
        return sorted(flights, key=lambda flight: flight["totalPrice"])
    if sort_by == "price_high":
        return sorted(flights, key=lambda flight: flight["totalPrice"], reverse=True)
    if sort_by == "departure":
        return sorted(flights, key=lambda flight: parse_time_to_minutes(flight["departureTime"]))
    return flights


@app.route("/")
def booking_page():
    sort_by = request.args.get("sort", "recommended")
    max_price = request.args.get("max_price", "500")

    flights = [enrich_flight(flight) for flight in load_flights()]

    try:
        max_price_value = int(max_price)
    except ValueError:
        max_price_value = 500

    flights = [flight for flight in flights if flight["totalPrice"] <= max_price_value]
    flights = sort_flights(flights, sort_by)

    trip_summary = {
        "fromAirport": "LAX",
        "toAirport": "JFK",
        "departureDate": "Mar 15",
        "returnDate": "Mar 22, 2026",
        "passengers": "1 Passenger",
    }

    return render_template(
        "booking.html",
        flights=flights,
        trip=trip_summary,
        sort_by=sort_by,
        max_price=max_price_value,
    )


if __name__ == "__main__":
    app.run(debug=True)