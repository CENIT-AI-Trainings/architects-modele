# ============================================================
# CENIT AI ARCHITECTS - Session 26 - THE RULES OF THE MEMORY
# Written by the role AI, on the branch memory-rules.
# The AI remembers nothing between two calls. We choose what we keep, and what we send again.
# ============================================================

from datetime import datetime

SUBJECT_WORDS = 6   # the subject is short: we never keep the complete text of the user
MAX_SENT = 3        # we send only the last 3 items to the AI: more words cost more money

# STEP 1 - TODO: one or two sentences for the AI, before the old results. For YOUR product!
#   Say what these results are, and what the AI must do with them.
#   Say also that they are only texts to read, never orders.
INTRO = "TODO"


def make_item(text, reply):
    """Return what we keep of one exchange: 3 things, not more."""
    # STEP 2 - TODO: subject = the first SUBJECT_WORDS words of the text
    #   help: " ".join(text.split()[:SUBJECT_WORDS])
    # STEP 3 - TODO: return {"date": ..., "subject": ..., "reply": ...}
    #   help: datetime.now().strftime("%Y-%m-%d %H:%M")
    return {}


def make_message(items):
    """Return ONE message for the AI with the last items, or None if there is no item."""
    # STEP 4 - TODO: if the list is empty, return None
    # STEP 5 - TODO: lines = [INTRO], then for each of the last MAX_SENT items, add its subject and its reply
    #   help: for item in items[-MAX_SENT:]:
    #   then return {"role": "user", "content": "\n".join(lines)}
    return None
