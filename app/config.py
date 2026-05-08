from dotenv import load_dotenv
import os

load_dotenv()

GROQ_API_KEY             = os.getenv("GROQ_API_KEY")
GMAIL_CREDENTIALS_PATH   = os.getenv("GMAIL_CREDENTIALS_PATH")
SHEETS_CREDENTIALS_PATH  = os.getenv("SHEETS_CREDENTIALS_PATH")
SPREADSHEET_ID           = os.getenv("SPREADSHEET_ID")
POSTGRES_HOST            = os.getenv("POSTGRES_HOST")
POSTGRES_PORT            = os.getenv("POSTGRES_PORT")
POSTGRES_DB              = os.getenv("POSTGRES_DB")
POSTGRES_USER            = os.getenv("POSTGRES_USER")
POSTGRES_PASSWORD        = os.getenv("POSTGRES_PASSWORD")
ADMIN_EMAIL              = os.getenv("ADMIN_EMAIL")
SMTP_EMAIL               = os.getenv("SMTP_EMAIL")
SMTP_PASSWORD            = os.getenv("SMTP_PASSWORD")