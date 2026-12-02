
# Import required libraries

import pandas as pd

from sklearn.model_selection import train_test_split

from sklearn.ensemble import RandomForestRegressor

from sklearn.metrics import mean_absolute_error

import pickle


# STEP 1: Read the dataset

data = pd.read_excel("dataset/Flight_Fare.xlsx")

print("Dataset loaded successfully")

print(data.head())


# STEP 2: Remove missing values

data = data.dropna()

print("Missing values removed")


# STEP 3: Select input columns

X = data[
    [
        "Airline",
        "Source",
        "Destination",
        "Total_Stops"
    ]
]


# STEP 4: Select output column

y = data["Price"]


# STEP 5: Convert text columns into numbers

X = pd.get_dummies(X)


# STEP 6: Split data into training and testing

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)


# STEP 7: Create the model

model = RandomForestRegressor(
    n_estimators=100,
    random_state=42
)


# STEP 8: Train the model

model.fit(X_train, y_train)

print("Model training completed")


# STEP 9: Predict ticket prices

predictions = model.predict(X_test)


# STEP 10: Calculate prediction error

error = mean_absolute_error(
    y_test,
    predictions
)

print("Mean Absolute Error:", error)


# STEP 11: Save the trained model

with open("models/flight_model.pkl", "wb") as file:

    pickle.dump(
        (model, X.columns.tolist()),
        file
    )


print("Model saved successfully")
