"""
validators.py
- Small helpers for email, phone, simple date keywords
"""


import re
from datetime import datetime, timedelta


EMAIL_RE = re.compile(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}")
PHONE_RE = re.compile(r"(\+?\d{7,15}|\d{3}-\d{6,8})")




def is_email(text: str) -> bool:
    return bool(EMAIL_RE.search(text or ""))




def is_phone(text: str) -> bool:
    return bool(PHONE_RE.search(text or ""))




def parse_day_keyword(text: str):
    """Detect 'today', 'tomorrow', or a date in YYYY-MM-DD. Return a date or None."""
    t = (text or "").lower()
    if "today" in t:
        return datetime.now().date()
    if "tomorrow" in t:
        return (datetime.now() + timedelta(days=1)).date()
    # simple YYYY-MM-DD detection
    m = re.search(r"(\d{4}-\d{2}-\d{2})", t)
    if m:
        try:
            return datetime.strptime(m.group(1), "%Y-%m-%d").date()
        except ValueError:
            return None
    return None

