
# Current ticket price

current_price = 5000


# Predicted ticket price

predicted_price = 4500


# Calculate the difference

difference = predicted_price - current_price


# Booking recommendation

if predicted_price < current_price:

    print("Recommendation: Wait and monitor the fare")

elif predicted_price > current_price:

    print("Recommendation: Consider booking now")

else:

    print("Recommendation: Fare is stable")


# Display the prices

print("Current Fare:", current_price)

print("Predicted Fare:", predicted_price)

print("Price Difference:", difference)
