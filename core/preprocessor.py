"""
preprocessor.py
- Normalizes and tokenizes user input
- Provides simple utilities for cleaning text used by the intent engine
"""



import re
from typing import List


# Basic normalization utilities
def normalize_text(text: str) -> str:
    """Lowercase, trim, and collapse whitespace."""
    if text is None:
        return ""
    text = text.strip().lower()
    text = re.sub(r"\s+", " ", text)
    return text




def remove_punctuation(text: str) -> str:
    """Remove punctuation except characters important for entities (like + in phone numbers)."""
    # keep + for country codes, keep @ for emails
    return re.sub(r"[^0-9a-zA-Z\s@+.-]", "", text)




def tokenize(text: str) -> List[str]:
    """A simple whitespace tokenizer after cleaning."""
    cleaned = remove_punctuation(normalize_text(text))
    if not cleaned:
        return []
    return cleaned.split()