import sqlite3
from email_alert import send_email

connection = sqlite3.connect("flight_fare.db")
cursor = connection.cursor()

# Get the latest two fares for route ID 1
cursor.execute("""
    SELECT fare, recorded_date
    FROM fare_records
    WHERE route_id = 1
    ORDER BY recorded_date DESC, fare_id DESC
    LIMIT 2
""")

fares = cursor.fetchall()
connection.close()

if len(fares) < 2:
    print("Not enough fare records to compare.")
else:
    current_fare = fares[0][0]
    previous_fare = fares[1][0]

    print("Previous fare: Rs.", previous_fare)
    print("Current fare: Rs.", current_fare)

    if current_fare < previous_fare:
        drop = ((previous_fare - current_fare) / previous_fare) * 100

        print("Fare drop:", round(drop, 2), "%")

        if drop >= 10:
            print("Alert! Fare dropped by 10% or more.")

            send_email(
             receiver_email="gayathriramesh333riramesh333@gmail.com",
             previous_fare=previous_fare,
             current_fare=current_fare,
             drop_percentage=round(drop, 2)
       )
        else:
            print("Fare drop is below 10%.")
    else:
        print("No fare decrease detected.")