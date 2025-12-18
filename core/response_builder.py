"""
response_builder.py
- Produces template responses given intent, entities, and context
"""


from typing import Dict
import json


# load a minimal knowledge base
try:
    with open("data/knowledge_base.json", "r", encoding="utf-8") as f:
        KB = json.load(f)
except Exception:
    KB = {
    "pricing": "Our pricing starts at $9.99/month for basic features.",
    "services": "We offer chatbot development, automation, and API integrations.",
    "support": "You can reach support at support@example.com",
    }


def build_response(intent: str, entities: Dict[str, str], context: Dict) -> str:
    """Return a user-visible response string based on intent and entities."""

    # Static knowledge base answers
    if intent in ("pricing", "services", "support"):
        return KB.get(intent, "Sorry, I don't have an answer for that right now.")

    # Greetings
    if intent == "greeting":
        return "Hello! How can I assist you today?"

    if intent == "goodbye":
        return "Goodbye — have a nice day!"

    # Booking appointments
    if intent == "book_appointment":
        slots = context.get("slots", {})
        missing = [k for k, v in slots.items() if not v]
        if missing:
            # ask for the first missing slot
            ask = missing[0]
            if ask == "date":
                return "Sure — which date would you prefer? (e.g. 'tomorrow' or '2025-12-31')"
            if ask == "time":
                return "What time works for you? (e.g. '3pm' or '15:30')"
            if ask == "reason":
                return "What is the appointment about?"
        # All slots filled → confirm
        return f"Appointment confirmed for {slots['date']} at {slots['time']}. Reason: {slots['reason']}"

    # Default fallback for unknown intents
    return "I'm not sure how to answer that. You can ask about pricing, services, book an appointment, or ask for support."

