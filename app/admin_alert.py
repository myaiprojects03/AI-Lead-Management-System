import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from app.config import SMTP_EMAIL, SMTP_PASSWORD, ADMIN_EMAIL
from datetime import datetime

def send_admin_alert(lead: dict):
    subject = f"New Lead: {lead.get('name') or 'Unknown'} — {lead.get('company') or 'Unknown Company'}"
    body = f"""New lead received at {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}

Name        : {lead.get('name') or 'N/A'}
Email       : {lead.get('email') or 'N/A'}
Company     : {lead.get('company') or 'N/A'}
Requirement : {lead.get('requirement') or 'N/A'}
Budget      : {lead.get('budget') or 'N/A'}
Timeline    : {lead.get('timeline') or 'N/A'}

Lead has been logged to Google Sheets and PostgreSQL.
Auto-reply has been sent to the lead.
"""
    try:
        msg = MIMEMultipart()
        msg["From"]    = SMTP_EMAIL
        msg["To"]      = ADMIN_EMAIL
        msg["Subject"] = subject
        msg.attach(MIMEText(body, "plain"))

        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
            server.login(SMTP_EMAIL, SMTP_PASSWORD)
            server.sendmail(SMTP_EMAIL, ADMIN_EMAIL, msg.as_string())
        print(f" Admin alert sent to {ADMIN_EMAIL}")
    except Exception as e:
        print(f" Admin alert error: {e}")