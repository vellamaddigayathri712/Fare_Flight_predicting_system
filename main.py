from flask import Flask, render_template, request, redirect, session
import pandas as pd
import pickle
import sqlite3
from datetime import datetime
from email_alert import send_email

from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)

# Used to manage login sessions.
# Change this to a long, random secret before deployment.
app.secret_key = "change-this-to-a-random-secret-key"

# Load the trained machine learning model.
with open("models/flight_model.pkl", "rb") as file:
    model, model_columns = pickle.load(file)


# Connect to the SQLite database.
def get_database():
    connection = sqlite3.connect("flight_fare.db")
    connection.row_factory = sqlite3.Row
    return connection


# Home page and flight fare prediction.
@app.route("/", methods=["GET", "POST"])
def home():
    predicted_price = None
    saved_message = ""

    if request.method == "POST":
        airline = request.form["airline"]
        source = request.form["source"]
        destination = request.form["destination"]
        stops = request.form["stops"]

        # Prepare the flight details for prediction.
        flight_data = pd.DataFrame([{
            "Airline": airline,
            "Source": source,
            "Destination": destination,
            "Total_Stops": stops
        }])

        flight_data = pd.get_dummies(flight_data)
        flight_data = flight_data.reindex(
            columns=model_columns,
            fill_value=0
        )

        # Predict the flight fare.
        predicted_price = round(
            float(model.predict(flight_data)[0]), 2
        )

        # Save the route and prediction in SQLite.
        connection = get_database()
        cursor = connection.cursor()

        try:
            cursor.execute("""
                INSERT INTO flight_routes
                (source, destination, airline, travel_date)
                VALUES (?, ?, ?, ?)
            """, (source, destination, airline, "Not specified"))

            route_id = cursor.lastrowid

            cursor.execute("""
                INSERT INTO predictions
                (route_id, prediction_date, predicted_fare,
                 trend_direction, model_version)
                VALUES (?, ?, ?, ?, ?)
            """, (
                route_id,
                datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                predicted_price,
                "Not calculated",
                "RandomForestRegressor"
            ))

            connection.commit()
            saved_message = "Prediction saved successfully!"

        except sqlite3.Error as error:
            connection.rollback()
            saved_message = "Prediction could not be saved: " + str(error)

        finally:
            connection.close()

    return render_template(
        "index.html",
        predicted_price=predicted_price,
        saved_message=saved_message,
        session=session
    )


# User registration.
@app.route("/register", methods=["GET", "POST"])
def register():
    message = ""

    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        password = request.form["password"]

        password_hash = generate_password_hash(password)

        connection = get_database()
        cursor = connection.cursor()

        try:
            cursor.execute("""
                INSERT INTO users (name, email, password_hash)
                VALUES (?, ?, ?)
            """, (name, email, password_hash))

            connection.commit()
            message = "Registration successful! Please log in."

        except sqlite3.IntegrityError:
            message = "This email is already registered."

        finally:
            connection.close()

    return render_template("register.html", message=message)


# User login.
@app.route("/login", methods=["GET", "POST"])
def login():
    message = ""

    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]

        connection = get_database()
        cursor = connection.cursor()

        cursor.execute(
            "SELECT * FROM users WHERE email = ?",
            (email,)
        )

        user = cursor.fetchone()
        connection.close()

        if user and check_password_hash(
            user["password_hash"], password
        ):
            session["user_id"] = user["user_id"]
            session["user_name"] = user["name"]

            return redirect("/")

        message = "Invalid email or password."

    return render_template("login.html", message=message)


# User logout.
@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")
# Prediction history and analytics dashboard.

# Prediction history and analytics dashboard.
@app.route("/history")
def history():

    connection = get_database()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            flight_routes.source,
            flight_routes.destination,
            flight_routes.airline,
            predictions.predicted_fare,
            predictions.prediction_date
        FROM predictions
        JOIN flight_routes
        ON predictions.route_id = flight_routes.route_id
        ORDER BY predictions.prediction_id DESC
    """)

    records = cursor.fetchall()

    cursor.execute("""
        SELECT COUNT(*), AVG(predicted_fare),
               MIN(predicted_fare), MAX(predicted_fare)
        FROM predictions
    """)

    statistics = cursor.fetchone()

    connection.close()

    # Prepare data for graphs.
    chart_labels = [
        record[0] + " to " + record[1]
        for record in records
    ]

    chart_values = [
        record[3] for record in records
    ]

    fare_statistics = [
        statistics[1] or 0,
        statistics[2] or 0,
        statistics[3] or 0
    ]

    return render_template(
        "history.html",
        records=records,
        statistics=statistics,
        chart_labels=chart_labels,
        chart_values=chart_values,
        fare_statistics=fare_statistics
    )

@app.route("/alerts", methods=["GET", "POST"])
def alerts():

    if "user_id" not in session:
        return redirect("/login")

    message = ""
    drop_percentage = None

    if request.method == "POST":

        source = request.form["source"]
        destination = request.form["destination"]
        airline = request.form["airline"]

        previous_fare = float(request.form["previous_fare"])
        current_fare = float(request.form["current_fare"])

        if previous_fare <= 0:
            message = "Previous fare must be greater than zero."

        elif current_fare >= previous_fare:
            message = "No fare drop detected. Keep monitoring!"

        else:
            drop_percentage = round(
                ((previous_fare - current_fare)
                 / previous_fare) * 100, 2
            )

            if drop_percentage >= 10:

                connection = get_database()
                cursor = connection.cursor()

                try:
                    # Get the logged-in user's email.
                    cursor.execute(
                        "SELECT email FROM users WHERE user_id = ?",
                        (session["user_id"],)
                    )

                    user = cursor.fetchone()

                    if not user:
                        message = "User account not found."

                    else:
                        receiver_email = user["email"]

                        # Save the flight route.
                        cursor.execute("""
                            INSERT INTO flight_routes
                            (source, destination, airline, travel_date)
                            VALUES (?, ?, ?, ?)
                        """, (
                            source, destination, airline, "Not specified"
                        ))

                        route_id = cursor.lastrowid

                        # Save the fare alert.
                        cursor.execute("""
                            INSERT INTO alerts
                            (user_id, route_id, previous_fare,
                             current_fare, drop_percentage,
                             alert_time, status)
                            VALUES (?, ?, ?, ?, ?, ?, ?)
                        """, (
                            session["user_id"],
                            route_id,
                            previous_fare,
                            current_fare,
                            drop_percentage,
                            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                            "New"
                        ))

                        connection.commit()

                        # Send the email after saving the alert.
                        email_sent = send_email(
                            receiver_email,
                            previous_fare,
                            current_fare,
                            drop_percentage
                        )

                        if email_sent:
                            message = (
                                "Fare drop detected! Alert saved "
                                "and email sent successfully!"
                            )
                        else:
                            message = (
                                "Fare alert saved, but email sending "
                                "failed. Please check your email settings."
                            )

                except sqlite3.Error as error:
                    connection.rollback()
                    message = "Database error: " + str(error)

                finally:
                    connection.close()

            else:
                message = (
                    "Fare dropped, but the reduction is below 10%. "
                    "No alert generated."
                )

    return render_template(
        "alerts.html",
        message=message,
        drop_percentage=drop_percentage
    )
if __name__ == "__main__":
    app.run(debug=True)