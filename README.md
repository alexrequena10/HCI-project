# Spirit Booking Redesign

## Overview
This project is a redesigned airline booking interface inspired by Spirit Airlines.  
It focuses on improving user experience, layout clarity, and interactivity while simulating a real booking flow.

The application allows users to:
- Browse and filter flights
- Compare selected flights
- Choose fare types (Bare vs Standard)
- Add flights to a cart
- Simulate login and view a profile

---

## Project Structure

This project is organized using a standard Flask layout:

- **app.py**  
  The main backend file.  
  It handles all routes (pages), processes user input, applies filters/sorting, and manages session data (login, cart, etc.).

- **templates/**  
  Contains all HTML files rendered by Flask using Jinja2:
  - `booking.html` – main flight search and selection page  
  - `compare.html` – shows selected flights side-by-side  
  - `cart.html` – displays the selected flight before checkout  
  - `login.html` – user sign-in / sign-up page  
  - `profile.html` – shows user info and recent activity  
  - `trips.html` – placeholder for booked trips  

- **static/**  
  Holds static assets like CSS and images:
  - `css/style.css` – main stylesheet for the entire UI  

- **data/** (optional)  
  Used to store mock flight data if applicable.

- **README.md**  
  Project documentation with setup instructions and explanations.

---

## Major Components

### 1. Booking Page
- Displays available flights
- Includes filters (price, stops, time)
- Allows selecting fare type (Bare / Standard)
- Updates price dynamically

### 2. Compare Page
- Displays selected flights side-by-side
- Uses card-based layout
- Allows selecting a flight to proceed

### 3. Cart Page
- Shows selected flight details
- Displays selected fare and price
- Prepares user for checkout (UI only)

### 4. Authentication System (Simulated)
- Login page stores user in session
- Profile page displays user info
- Logout functionality clears session

### 5. Navigation System
- Top navigation bar across all pages
- Active tab highlighting
- Profile + Cart icons

---

## Technologies Used

- **Python (Flask)** — backend framework
- **HTML5 + Jinja2** — templating and rendering
- **CSS3** — styling and layout
- **JavaScript (Vanilla)** — interactivity (fare selection, UI updates)

---

## How to Run the Project

### 1. Install Python
Make sure Python 3 is installed.

### 2. Install Flask
pip install flask

### 3. Run the application
python app.py

### 4. Open in browser
Go to: http://127.0.0.1:5000

---

## Notes
This project uses simulated data (no real database)
Authentication is not secure (for demo purposes only)
The cart and checkout are UI-only (no real payment processing)

---

## Future Improvements
Connect to a real database for flight information (SQLite / PostgreSQL)
Add full checkout and payment processing
Improve mobile responsiveness
Add persistent cart storage

---