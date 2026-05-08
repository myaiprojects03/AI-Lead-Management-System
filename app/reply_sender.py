from app.gmail_monitor import send_email

def send_lead_reply(lead: dict):
    name     = lead.get("name") or "there"
    to_email = lead.get("email")

    if not to_email:
        print(" No email found, skipping reply")
        return

    subject = "Thank you for reaching out!"
    body = f"""Hi {name},

Thank you for getting in touch with us. We have received your inquiry and our team will review your requirements shortly.

Here is a summary of what we received:
- Company     : {lead.get('company') or 'N/A'}
- Requirement : {lead.get('requirement') or 'N/A'}
- Budget      : {lead.get('budget') or 'N/A'}
- Timeline    : {lead.get('timeline') or 'N/A'}

We will get back to you within 24 hours with next steps.

Best regards,
The Sales Team
"""
    send_email(to=to_email, subject=subject, body=body)