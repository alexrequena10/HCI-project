from flask import Flask, render_template, request, redirect, url_for, session
import json
from pathlib import Path

app = Flask(__name__)
app.secret_key = "super_secret_key"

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
    selected_stops = request.args.getlist("stops")
    selected_times = request.args.getlist("time")

    flights = [enrich_flight(flight) for flight in load_flights()]

    try:
        max_price_value = int(max_price)
    except ValueError:
        max_price_value = 500

    # Price filter
    flights = [
        flight for flight in flights
        if flight["totalPrice"] <= max_price_value
    ]

    # Stops filter
    if selected_stops:
        filtered_flights = []

        for flight in flights:
            if "nonstop" in selected_stops and flight["stops"] == 0:
                filtered_flights.append(flight)
            elif "1stop" in selected_stops and flight["stops"] == 1:
                filtered_flights.append(flight)
            elif "2plus" in selected_stops and flight["stops"] >= 2:
                filtered_flights.append(flight)

        flights = filtered_flights

    # Departure time filter
    if selected_times:
        filtered_flights = []

        for flight in flights:
            minutes = parse_time_to_minutes(flight["departureTime"])

            if "morning" in selected_times and 300 <= minutes < 720:
                filtered_flights.append(flight)
            elif "afternoon" in selected_times and 720 <= minutes < 1080:
                filtered_flights.append(flight)
            elif "evening" in selected_times and 1080 <= minutes <= 1439:
                filtered_flights.append(flight)

        flights = filtered_flights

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
        selected_stops=selected_stops,
        selected_times=selected_times,
    )


@app.route("/compare")
def compare_page():
    selected_flights = request.args.getlist("flight")

    flights = [enrich_flight(flight) for flight in load_flights()]

    compare_flights = [
        flight for flight in flights
        if flight["flightNumber"] in selected_flights
    ]

    return render_template(
        "compare.html",
        flights=compare_flights
    )

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email")

        # fake login (no database yet)
        session["user"] = {
            "email": email
        }

        return redirect(url_for("profile"))

    return render_template("login.html")


@app.route("/signup", methods=["GET", "POST"])
def signup():
    if request.method == "POST":
        email = request.form.get("email")

        # fake account creation
        session["user"] = {
            "email": email
        }

        return redirect(url_for("profile"))

    return render_template("signup.html")

@app.route("/add-to-cart")
def add_to_cart():
    flight_number = request.args.get("flight")
    fare_type = request.args.get("fare", "bare")

    session["cart"] = {
        "flight_number": flight_number,
        "fare_type": fare_type
    }

    return redirect(url_for("cart"))

@app.route("/cart")
def cart():
    cart_data = session.get("cart")

    selected_flight = None

    if cart_data:
        flight_number = cart_data.get("flight_number")
        fare_type = cart_data.get("fare_type", "bare")

        flights = [enrich_flight(flight) for flight in load_flights()]

        selected_flight = next(
            (f for f in flights if f["flightNumber"] == flight_number),
            None
        )

        if selected_flight:
            if fare_type == "standard":
                selected_flight["selectedPrice"] = selected_flight["standardPrice"]
                selected_flight["selectedFare"] = "Standard"
            else:
                selected_flight["selectedPrice"] = selected_flight["totalPrice"]
                selected_flight["selectedFare"] = "Bare Fare"

    return render_template("cart.html", flight=selected_flight)

@app.route("/profile")
def profile():
    user = session.get("user")
    return render_template("profile.html", user=user)


@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect(url_for("booking_page"))

@app.route("/trips")
def trips():
    return render_template("trips.html")

@app.route("/checkin")
def checkin():
    return render_template("checkin.html")

@app.route("/status")
def status():
    return render_template("status.html")

@app.route("/home")
def home():
    return render_template("home.html")

@app.route("/payment")
def payment():
    cart_data = session.get("cart")

    if not cart_data:
        return redirect(url_for("cart"))

    return render_template("payment.html")


@app.route("/confirmation")
def confirmation():
    cart_data = session.get("cart")

    if not cart_data:
        return redirect(url_for("booking_page"))

    session.pop("cart", None)

    return render_template("confirmation.html")


@app.route("/clear-cart")
def clear_cart():
    session.pop("cart", None)
    return redirect(url_for("cart"))

if __name__ == "__main__":
    app.run(debug=True)