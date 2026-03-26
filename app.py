from flask import Flask, render_template
import json
from pathlib import Path

app = Flask(__name__)

BASE_DIR = Path(__file__).parent
FLIGHTS_FILE = BASE_DIR / "flights.json"


def load_flights():
    with open(FLIGHTS_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


@app.route("/")
def booking_page():
    flights = load_flights()
    return render_template("booking.html", flights=flights)


if __name__ == "__main__":
    app.run(debug=True)