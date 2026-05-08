from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from app.config import GROQ_API_KEY
import json
import re

llm = ChatGroq(
    api_key=GROQ_API_KEY,
    model_name="llama-3.1-8b-instant"
)

# First check if email is a lead
detect_prompt = PromptTemplate(
    input_variables=["subject", "email_body"],
    template="""
You are an email classifier. Decide if the email below is a genuine business lead or client inquiry.

A LEAD email typically:
- Asks about services, pricing, or availability
- Introduces a person or company looking for help
- Mentions a project, budget, or timeline
- Is a human reaching out for business purposes

NOT a lead:
- Automated bot reports or status updates
- Notifications, alerts, or system emails
- Newsletters or marketing emails
- Spam or unrelated emails

Subject: {subject}
Email Body:
{email_body}

Reply with ONLY one word: YES or NO
"""
)

# Extract lead details
extract_prompt = PromptTemplate(
    input_variables=["email_body", "sender"],
    template="""
You are a lead extraction assistant. Extract the following fields from the email below.
Return ONLY a valid JSON object with these exact keys:
- name
- company
- requirement
- budget
- timeline

Do NOT include email in the JSON. If a field is not found, use null.

Sender: {sender}
Email Body:
{email_body}

Return only JSON, no explanation, no markdown.
"""
)

detect_chain  = detect_prompt | llm
extract_chain = extract_prompt | llm

def extract_sender_email(sender: str) -> str:
    """Always extract email directly from Gmail header."""
    match = re.search(r'[\w\.-]+@[\w\.-]+', sender)
    return match.group(0) if match else None

def is_lead_email(subject: str, email_body: str) -> bool:
    """Use AI to detect if email is a genuine lead."""
    try:
        response = detect_chain.invoke({
            "subject": subject,
            "email_body": email_body
        })
        answer = response.content.strip().upper()
        print(f" Lead detection: {answer}")
        return answer == "YES"
    except Exception as e:
        print(f" Lead detection error: {e}")
        return False  # if unsure, skip it

def extract_lead_details(email_body: str, sender: str, subject: str = "") -> dict:
    # Always extract email from header directly
    sender_email = extract_sender_email(sender)

    try:
        response = extract_chain.invoke({
            "email_body": email_body,
            "sender": sender
        })
        text = response.content.strip()
        text = re.sub(r"```json|```", "", text).strip()
        lead = json.loads(text)

        # Force email from header, never from AI
        lead["email"]     = sender_email
        lead["raw_email"] = email_body
        return lead

    except Exception as e:
        print(f" AI extraction error: {e}")
        return {
            "name":        None,
            "email":       sender_email,
            "company":     None,
            "requirement": None,
            "budget":      None,
            "timeline":    None,
            "raw_email":   email_body
        }