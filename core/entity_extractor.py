"""
entity_extractor.py
- Extracts email, phone, natural-language dates (“tomorrow”, “next friday”),
  and normalized times (“10pm”, “10:30 pm”, “22:00”)
"""

import re
from typing import Dict, Any
from utils.validators import is_email, is_phone, parse_day_keyword

# -------------------------------------------------------------------------
# UPDATED TIME PATTERN — Accurately detects real time expressions:
#  - 10pm / 10 pm
#  - 10:30pm / 10:30 pm
#  - 22:00
# -------------------------------------------------------------------------
TIME_RE = re.compile(
    r"\b("
    r"\d{1,2}\s*(am|pm)"              # 3pm or 3 pm
    r"|"
    r"\d{1,2}:\d{2}\s*(am|pm)?"       # 3:00 or 3:00pm
    r"|"
    r"\d{1,2}(:\d{2})?"               # 3 or 03:30 (no am/pm)
    r")\b",
    re.IGNORECASE
)



def normalize_time(raw: str) -> str:
    """
    Converts extracted time into standardized HH:MM format.
    Examples:
        "10pm" → "22:00"
        "10:30pm" → "22:30"
        "9:00" → "09:00"
    """
    t = raw.strip().lower()

    # Case 1 — Has AM/PM
    if "am" in t or "pm" in t:
        t = t.replace(" ", "")
        match = re.match(r"(\d{1,2})(:(\d{2}))?(am|pm)", t)
        if not match:
            return raw

        hour = int(match.group(1))
        minute = int(match.group(3)) if match.group(3) else 0
        meridiem = match.group(4)

        # Convert to 24h format
        if meridiem == "pm" and hour != 12:
            hour += 12
        if meridiem == "am" and hour == 12:
            hour = 0

        return f"{hour:02d}:{minute:02d}"

    # Case 2 — 24h format like 22:00
    if ":" in t:
        h, m = t.split(":")
        return f"{int(h):02d}:{int(m):02d}"

    # Should never occur now, but fallback:
    return raw


# ----------------------------------------------------------------------------
# MAIN EXTRACTOR
# ----------------------------------------------------------------------------

def extract_entities(text: str) -> Dict[str, Any]:
    text_lower = text.lower()

    result = {
        "email": None,
        "phone": None,
        "date": None,
        "time": None,
        "raw": text
    }

    # --------------------------------------------
    # 1. EMAIL
    # --------------------------------------------
    if is_email(text):
        m = re.search(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}", text)
        result["email"] = m.group(0)

    # --------------------------------------------
    # 2. PHONE
    # --------------------------------------------
    if is_phone(text):
        m = re.search(r"(\+?\d{7,15}|\d{3}-\d{6,8})", text)
        result["phone"] = m.group(0)

    # --------------------------------------------
    # 3. NATURAL LANGUAGE DATES
    # parse_day_keyword() handles:
    #  - today
    #  - tomorrow
    #  - next Monday
    #  - Friday
    # --------------------------------------------
    day = parse_day_keyword(text_lower)
    if day:
        result["date"] = str(day)

    # --------------------------------------------
    # 4. TIME EXTRACTION (fixed)
    # --------------------------------------------
    tm = TIME_RE.search(text_lower)
    if tm:
        raw_time = tm.group(0)
        result["time"] = normalize_time(raw_time)

    return result
