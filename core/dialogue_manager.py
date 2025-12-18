"""
dialogue_manager.py
- Controls the conversation flow, manages context and slot filling
"""

from core.intent_classifier import classify_intent
from core.entity_extractor import extract_entities
from core.response_builder import build_response
from core.state import STATE_NEW, STATE_NORMAL
from core.preprocessor import tokenize

# -------------------------------------------------------------------
# Required slots per intent
# -------------------------------------------------------------------
INTENT_SLOTS = {
    "book_appointment": ["date", "time", "reason"],
}

# -------------------------------------------------------------------
# Initialize context
# -------------------------------------------------------------------
def init_context() -> dict:
    return {
        "active_intent": None,
        "slots": {},
        "state": STATE_NEW,
        "memory": {}
    }

# -------------------------------------------------------------------
# Main message handler
# -------------------------------------------------------------------
def handle_message(message: str, context: dict) -> (str, dict):

    tokens = tokenize(message)
    detected_intent, conf = classify_intent(tokens)
    entities = extract_entities(message)

    # ---------------------------------------------------------------
    # Determine current intent
    # ---------------------------------------------------------------
    if context.get("active_intent"):
        intent = context["active_intent"]
    else:
        intent = detected_intent
        if intent == "book_appointment":
            # Activate intent
            context["active_intent"] = intent
            context["slots"] = {slot: None for slot in INTENT_SLOTS[intent]}

    # ---------------------------------------------------------------
    # Slot filling
    # ---------------------------------------------------------------
    if context.get("active_intent") == "book_appointment":
        slots = context.get("slots", {})

        # Fill from entities
        for slot_name in INTENT_SLOTS["book_appointment"]:
            if not slots.get(slot_name) and entities.get(slot_name):
                slots[slot_name] = entities[slot_name]

        # Fallback for reason
        if not slots.get("reason"):
            msg = message.lower()
            if "pricing" in msg:
                slots["reason"] = "pricing"
            elif "service" in msg:
                slots["reason"] = "services"
            else:
                ignore_words = ["hi", "hello", "hey", "book", "appointment", "need", "want"]
                cleaned = " ".join([w for w in msg.split() if w not in ignore_words])
                if cleaned.strip():
                    slots["reason"] = cleaned.strip()

        context["slots"] = slots

        # Check for missing slots
        missing_slots = [s for s, v in slots.items() if not v]
        if missing_slots:
            # Ask for the first missing slot
            reply = f"Please provide {missing_slots[0]} for your appointment."
            context["state"] = STATE_NORMAL
            return reply, context

        # All slots filled → finalize booking
        reply = build_response(intent, entities, context)
        context["active_intent"] = None
        context["slots"] = {}
        context["state"] = STATE_NORMAL
        return reply, context

    # ---------------------------------------------------------------
    # Default response for normal conversation
    # ---------------------------------------------------------------
    reply = build_response(intent, entities, context)
    context["state"] = STATE_NORMAL
    return reply, context
