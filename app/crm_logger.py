from google.oauth2.service_account import Credentials
from googleapiclient.discovery import build
from app.config import SHEETS_CREDENTIALS_PATH, SPREADSHEET_ID
from datetime import datetime

SCOPES = ["https://www.googleapis.com/auth/spreadsheets"]

def get_sheets_service():
    creds = Credentials.from_service_account_file(
        SHEETS_CREDENTIALS_PATH, scopes=SCOPES
    )
    return build("sheets", "v4", credentials=creds)

def ensure_header():
    service = get_sheets_service()
    sheet = service.spreadsheets()
    result = sheet.values().get(
        spreadsheetId=SPREADSHEET_ID,
        range="Sheet1!A1:H1"
    ).execute()
    values = result.get("values", [])
    if not values:
        sheet.values().update(
            spreadsheetId=SPREADSHEET_ID,
            range="Sheet1!A1",
            valueInputOption="RAW",
            body={"values": [[
                "Name", "Email", "Company",
                "Requirement", "Budget", "Timeline",
                "Replied", "Created At"
            ]]}
        ).execute()
        print(" Sheet header created")

def log_lead_to_sheet(lead: dict):
    service = get_sheets_service()
    sheet = service.spreadsheets()
    row = [[
        lead.get("name", ""),
        lead.get("email", ""),
        lead.get("company", ""),
        lead.get("requirement", ""),
        lead.get("budget", ""),
        lead.get("timeline", ""),
        "No",
        datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ]]
    sheet.values().append(
        spreadsheetId=SPREADSHEET_ID,
        range="Sheet1!A1",
        valueInputOption="RAW",
        insertDataOption="INSERT_ROWS",
        body={"values": row}
    ).execute()
    print(f" Lead logged to sheet: {lead.get('email')}")