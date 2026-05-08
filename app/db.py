import psycopg2
from app.config import (
    POSTGRES_HOST, POSTGRES_PORT, POSTGRES_DB,
    POSTGRES_USER, POSTGRES_PASSWORD
)

def get_connection():
    return psycopg2.connect(
        host=POSTGRES_HOST,
        port=POSTGRES_PORT,
        dbname=POSTGRES_DB,
        user=POSTGRES_USER,
        password=POSTGRES_PASSWORD
    )

def create_leads_table():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS leads (
            id SERIAL PRIMARY KEY,
            name VARCHAR(255),
            email VARCHAR(255) UNIQUE,
            company VARCHAR(255),
            requirement TEXT,
            budget VARCHAR(100),
            timeline VARCHAR(100),
            raw_email TEXT,
            replied BOOLEAN DEFAULT FALSE,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()
    cur.close()
    conn.close()
    print(" Leads table ready")

def insert_lead(lead: dict):
    conn = get_connection()
    cur = conn.cursor()
    try:
        cur.execute("""
            INSERT INTO leads (name, email, company, requirement, budget, timeline, raw_email, replied)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
            ON CONFLICT (email) DO NOTHING
        """, (
            lead.get("name"),
            lead.get("email"),
            lead.get("company"),
            lead.get("requirement"),
            lead.get("budget"),
            lead.get("timeline"),
            lead.get("raw_email"),
            False
        ))
        conn.commit()
        print(f" Lead inserted: {lead.get('email')}")
    except Exception as e:
        print(f" DB insert error: {e}")
    finally:
        cur.close()
        conn.close()

def mark_lead_replied(email: str):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("UPDATE leads SET replied = TRUE WHERE email = %s", (email,))
    conn.commit()
    cur.close()
    conn.close()

def lead_exists_by_email_and_requirement(email: str, requirement: str) -> bool:
    """Allow same sender to submit multiple different leads."""
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "SELECT id FROM leads WHERE email = %s AND requirement = %s",
        (email, requirement)
    )
    result = cur.fetchone()
    cur.close()
    conn.close()
    return result is not None