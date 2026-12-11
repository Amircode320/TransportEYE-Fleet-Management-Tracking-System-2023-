import os
import logging
from email.message import EmailMessage
import smtplib

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def send_welcome_email(driver_data, driver_id):
    # Email configuration
    sender_email = os.getenv("EMAIL_SENDER", "transporteyesystem@gmail.com")
    sender_password = os.getenv("EMAIL_APP_PASSWORD")
    receiver_email = driver_data.get("Email")  # Dynamically fetch receiver email

    if not sender_password:
        logging.error("App password for email is missing. Please set it as an environment variable (EMAIL_APP_PASSWORD).")
        return

    if not receiver_email:
        logging.error("Receiver email is not provided in driver data.")
        return

    # Email content
    subject = f"🚛 Welcome to TransportEYE, {driver_data.get('Full Name', 'Driver')}!"
    body = f"""
Dear {driver_data.get('Full Name', 'Driver')},

Welcome to the TransportEYE Family! 🌟
We’re excited to have you join our team of professional drivers.

🚛 Your Driver ID: {driver_id}

💼 Your Registered Details:
Name          : {driver_data.get('Full Name', 'N/A')}
Driver ID     : {driver_id}
Contact       : {driver_data.get('Contact', 'N/A')}
Address       : {driver_data.get('Address', 'N/A')}
License No.   : {driver_data.get('License Number', 'N/A')}
Vehicle Type  : {driver_data.get('Vehicle Type', 'N/A')}
Joining Date  : (Auto-generated on system)

Remember, your dedication drives our success. We’re here to support you always!

With love & respect,
Team TransportEYE ❤️
"""

    # Constructing the email
    msg = EmailMessage()
    msg['Subject'] = subject
    msg['From'] = sender_email
    msg['To'] = receiver_email
    msg.set_content(body)

    # Sending the email
    try:
        with smtplib.SMTP('smtp.gmail.com', 587) as server:
            server.starttls()  # Secure the connection
            server.login(sender_email, sender_password)
            server.send_message(msg)
        logging.info(f"Welcome email sent successfully to {receiver_email}!")
    except Exception as e:
        logging.error(f"Failed to send email: {e}")

