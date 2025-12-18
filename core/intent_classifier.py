"""
intent_classifier.py
- Rule-based scoring classifier
- Returns top intent and a confidence-like score
"""


from typing import Dict, Tuple
from collections import Counter


# A minimal intent definition. In production you'd load this from JSON.
INTENT_KEYWORDS = {
"greeting": ["hello", "hi", "hey", "good morning", "good evening"],
"pricing": ["price", "pricing", "cost", "fee", "charges"],
"services": ["service", "services", "offer", "features"],
"support": ["support", "help", "issue", "problem"],
"book_appointment": ["book", "appointment", "schedule", "reserve", "meeting"],
"goodbye": ["bye", "goodbye", "see you", "exit", "quit"],
}




def score_intents(tokens: list) -> Dict[str, int]:
    """Count keyword matches to produce raw scores for intents."""
    counts = Counter()
    for token in tokens:
        for intent, keys in INTENT_KEYWORDS.items():
            if token in keys:
                counts[intent] += 1
    return counts




def classify_intent(tokens: list) -> Tuple[str, float]:
    """Return (intent, confidence). Confidence is normalized score (0..1).


    For rule-based approach we use token count / max_possible.
    """
    scores = score_intents(tokens)
    if not scores:
        return ("unknown", 0.0)
    intent, raw = scores.most_common(1)[0]
    # crude confidence: raw matches / total tokens (bounded)
    conf = raw / max(1, len(tokens))
    return intent, float(conf)