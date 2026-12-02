
import pandas as pd

import pickle


# STEP 1: Load the trained model

with open("models/flight_model.pkl", "rb") as file:

    model, columns = pickle.load(file)


# STEP 2: Enter flight details

flight = pd.DataFrame(
    [
        {
            "Airline": "IndiGo",
            "Source": "Delhi",
            "Destination": "Mumbai",
            "Total_Stops": "non-stop"
        }
    ]
)


# STEP 3: Convert text into numerical columns

flight = pd.get_dummies(flight)


# STEP 4: Match the training columns

flight = flight.reindex(
    columns=columns,
    fill_value=0
)


# STEP 5: Predict the price

price = model.predict(flight)


# STEP 6: Display the result

print("Predicted Flight Fare:")

print("Rs.", round(price[0], 2))
