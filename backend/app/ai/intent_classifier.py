import re

INTENT_SEARCH = 'PRODUCT_SEARCH'
INTENT_COMPARE = 'COMPARE'
INTENT_FOLLOWUP = 'FOLLOWUP_REFINE'
INTENT_GREETING = 'GREETING'
INTENT_CLEAR = 'CLEAR'

def classify_intent(query, has_previous_context=False):
    """
    Classifies the user's chat message into an intent code.
    """
    q = query.strip().lower()

    # Clear intent
    if re.search(r'\b(reset|clear|start over|restart)\b', q):
        return INTENT_CLEAR

    # Greeting intent
    if re.search(r'^(hi|hello|hey|greetings|good morning|good evening|help|what can you do)\b', q) and len(q.split()) <= 4:
        return INTENT_GREETING

    # Compare intent
    if re.search(r'\b(compare|comparison|versus|vs|difference between)\b', q):
        return INTENT_COMPARE

    # If user provides concise refinements when previous context exists e.g. "Only Samsung", "Under 20k", "Which has better camera"
    if has_previous_context and (
        re.match(r'^(only|just|with|having|show|under|below|above|more)\b', q) or
        len(q.split()) <= 4
    ):
        return INTENT_FOLLOWUP

    # Default to product search
    return INTENT_SEARCH
