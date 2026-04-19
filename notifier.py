import smtplib
import os
from email.mime.text import MIMEText

EMAIL = os.getenv("EMAIL")
PASSWORD = os.getenv("EMAIL_PASSWORD")


def send_email(jobs):
    if not jobs:
        return

    content = "\n\n".join(
        [f"{job['title']} at {job['company']} ({job['location']})" for job in jobs]
    )

    msg = MIMEText(content)
    msg["Subject"] = "New Job Alerts"
    msg["From"] = EMAIL
    msg["To"] = EMAIL

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login(EMAIL, PASSWORD)
        server.send_message(msg)
