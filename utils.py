# utils.py
from datetime import datetime

def validate_date(date_str: str) -> bool:
    try:
        datetime.strptime(date_str.strip(), "%d/%m/%Y")
        return True
    except ValueError:
        return False

def sanitize_participants(raw: str):
    return [p.strip() for p in raw.split(",") if p.strip()]
