"""
state.py
- Defines dialog states and helper dataclass-like structure (simple dict used here)
"""


# Dialogue states
STATE_NEW = "NEW"
STATE_ASK_EMAIL = "ASK_EMAIL"
STATE_ASK_PHONE = "ASK_PHONE"
STATE_NORMAL = "NORMAL"




# Example structure for context
# {
# 'active_intent': None,
# 'slots': {},
# 'state': STATE_NEW,
# 'memory': {}
# }