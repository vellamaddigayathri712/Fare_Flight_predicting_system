
# Previous fare

previous_fare = 10000


# Current fare

current_fare = 8500


# Calculate percentage drop

drop_percentage = (
    (previous_fare - current_fare)
    / previous_fare
) * 100


# Alert threshold

threshold = 10


# Check fare drop

if drop_percentage >= threshold:

    print("FARE DROP ALERT!")

    print("Previous Fare:", previous_fare)

    print("Current Fare:", current_fare)

    print("Drop Percentage:", drop_percentage)

else:

    print("No significant fare drop")
