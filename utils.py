# utils.py
import logging
import smtplib
import os
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime
from sqlalchemy.orm import Session

# ✅ Import AlertCreate at the top (safe to import here)
from schemas import AlertCreate
from dotenv import load_dotenv
load_dotenv()
# --- Logging Setup ---
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [ALERT] %(message)s',
    handlers=[
        logging.FileHandler("low_stock_alerts.log"),
        logging.StreamHandler()  # Prints to console
    ]
)

# --- Email Config (UPDATE THESE VALUES) ---
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587
EMAIL_ADDRESS = os.getenv("EMAIL_ADDRESS")
EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD")
ALERT_RECIPIENT = os.getenv("ALERT_RECIPIENT")

if not all([EMAIL_ADDRESS, EMAIL_PASSWORD, ALERT_RECIPIENT]):
    logging.error("❌ Missing email configuration in .env file!")

def send_email_alert(subject: str, body: str):
    """
    Sends an email alert using SMTP (Gmail recommended).
    """
    try:
        msg = MIMEMultipart()
        msg['From'] = EMAIL_ADDRESS
        msg['To'] = ALERT_RECIPIENT
        msg['Subject'] = subject

        msg.attach(MIMEText(body, 'plain'))

        server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
        server.starttls()
        server.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
        text = msg.as_string()
        server.sendmail(EMAIL_ADDRESS, ALERT_RECIPIENT, text)
        server.quit()

        logging.info(f"✅ Email alert sent to {ALERT_RECIPIENT}")
    except Exception as e:
        logging.error(f"❌ Failed to send email alert: {e}")


def trigger_low_stock_alert(
    db: Session,
    book_id: int,
    title: str,
    author: str,
    current_copies: int,
    threshold: int = 1
):
    """
    Triggers a low-stock alert:
    - Logs to console and file
    - Saves alert to database
    - Sends email notification
    """
    message = (
        f"Low stock alert! "
        f"Book ID: {book_id}, '{title}' by {author} "
        f"has only {current_copies} copy(s) left (threshold: {threshold})."
    )

    # 1. Log the alert
    logging.warning(message)

    # 2. Save to database
    # ✅ Move import inside function to avoid circular import
    from alert_store import create_alert

    alert_data = {"message": message, "book_id": book_id}
    try:
        create_alert(db, AlertCreate(**alert_data))
    except Exception as e:
        logging.error(f"❌ Failed to save alert to database: {e}")

    # 3. Send email
    send_email_alert(
        subject=f"📚 Low Stock Alert: '{title}'",
        body=message + "\n\nPlease consider adding more copies to avoid stockout."
    )