import smtplib
import os
from email.message import EmailMessage

def send_email(receiver_email, previous_fare,
               current_fare, drop_percentage):

    sender_email = os.getenv("SENDER_EMAIL")
    app_password = os.getenv("EMAIL_APP_PASSWORD")

    if not sender_email or not app_password:
        print("Email credentials are not configured.")
        return False

    message = EmailMessage()
    message["Subject"] = "Flight Fare Drop Alert!"
    message["From"] = sender_email
    message["To"] = receiver_email

    message.set_content(f"""
Hello!

Your flight fare has dropped.

Previous Fare: Rs. {previous_fare}
Current Fare: Rs. {current_fare}
Fare Reduction: {drop_percentage}%

Please check the latest fare before booking.

Flight Fare Prediction Platform
""")

    try:
        with smtplib.SMTP("smtp.gmail.com", 587, timeout=30) as server:
            server.ehlo()
            server.starttls()
            server.ehlo()
            server.login(sender_email, app_password)
            server.send_message(message)

        print("Email alert sent successfully!")
        return True

    except Exception as error:
        print("Email sending failed:", error)
        return False