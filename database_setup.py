
import sqlite3


# STEP 1: Connect to database

connection = sqlite3.connect("flight_fare.db")


# STEP 2: Create cursor

cursor = connection.cursor()


# STEP 3: Create users table

cursor.execute("""
CREATE TABLE IF NOT EXISTS users (

    user_id INTEGER PRIMARY KEY AUTOINCREMENT,

    name TEXT,

    email TEXT UNIQUE,

    password_hash TEXT,

    alert_preferences TEXT

)
""")


# STEP 4: Create flight routes table

cursor.execute("""
CREATE TABLE IF NOT EXISTS flight_routes (

    route_id INTEGER PRIMARY KEY AUTOINCREMENT,

    source TEXT,

    destination TEXT,

    airline TEXT,

    travel_date TEXT

)
""")


# STEP 5: Create fare records table

cursor.execute("""
CREATE TABLE IF NOT EXISTS fare_records (

    fare_id INTEGER PRIMARY KEY AUTOINCREMENT,

    route_id INTEGER,

    recorded_date TEXT,

    fare REAL,

    booking_date TEXT,

    travel_date TEXT,

    FOREIGN KEY (route_id)
    REFERENCES flight_routes(route_id)

)
""")


# STEP 6: Create predictions table

cursor.execute("""
CREATE TABLE IF NOT EXISTS predictions (

    prediction_id INTEGER PRIMARY KEY AUTOINCREMENT,

    route_id INTEGER,

    prediction_date TEXT,

    predicted_fare REAL,

    trend_direction TEXT,

    model_version TEXT,

    FOREIGN KEY (route_id)
    REFERENCES flight_routes(route_id)

)
""")


# STEP 7: Create alerts table

cursor.execute("""
CREATE TABLE IF NOT EXISTS alerts (

    alert_id INTEGER PRIMARY KEY AUTOINCREMENT,

    user_id INTEGER,

    route_id INTEGER,

    previous_fare REAL,

    current_fare REAL,

    drop_percentage REAL,

    alert_time TEXT,

    status TEXT,

    FOREIGN KEY (user_id)
    REFERENCES users(user_id),

    FOREIGN KEY (route_id)
    REFERENCES flight_routes(route_id)

)
""")


# STEP 8: Save database changes

connection.commit()


# STEP 9: Display created tables

cursor.execute("""
SELECT name FROM sqlite_master
WHERE type='table'
""")

tables = cursor.fetchall()


print("Database created successfully!")

print("Available tables:")

for table in tables:

    print(table[0])


# STEP 10: Close connection

connection.close()
