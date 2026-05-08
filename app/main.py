from fastapi import FastAPI
from apscheduler.schedulers.background import BackgroundScheduler
from app.db import create_leads_table, insert_lead, lead_exists_by_email_and_requirement, mark_lead_replied
from app.gmail_monitor import get_unread_emails
from app.ai_agent import extract_lead_details, is_lead_email
from app.crm_logger import ensure_header, log_lead_to_sheet
from app.reply_sender import send_lead_reply
from app.admin_alert import send_admin_alert
import uvicorn

app = FastAPI(title="AI Lead Management System")

def process_leads():
    print(" Checking inbox for new leads...")
    emails = get_unread_emails()

    if not emails:
        print(" No new emails")
        return

    for email_data in emails:
        print(f" Processing: {email_data['subject']} from {email_data['sender']}")

        # AI decides if this is a lead
        if not is_lead_email(email_data["subject"], email_data["body"]):
            print(f"  Not a lead, skipping: {email_data['subject']}")
            continue

        # Extract lead details
        lead = extract_lead_details(
            email_body=email_data["body"],
            sender=email_data["sender"],
            subject=email_data["subject"]
        )

        if not lead.get("email"):
            print("  Could not extract email, skipping")
            continue

        # Skip duplicate emails but allow same sender
        # Duplicate check is per email message, not per sender
        if lead_exists_by_email_and_requirement(lead["email"], lead.get("requirement", "")):
            print(f"  Lead already exists: {lead['email']}, skipping")
            continue

        # Full pipeline
        insert_lead(lead)
        log_lead_to_sheet(lead)
        send_lead_reply(lead)
        mark_lead_replied(lead["email"])
        send_admin_alert(lead)

        print(f" Lead fully processed: {lead['email']}")

@app.on_event("startup")
def startup():
    print(" Starting AI Lead Management System")
    create_leads_table()
    ensure_header()
    process_leads()

    scheduler = BackgroundScheduler()
    scheduler.add_job(process_leads, "interval", minutes=2)
    scheduler.start()
    print(" Scheduler running — polling every 2 minutes")

@app.get("/")
def root():
    return {"status": "AI Lead Management System is running"}

@app.post("/process-now")
def trigger_manual():
    process_leads()
    return {"status": "Manual lead processing triggered"}

if __name__ == "__main__":
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)