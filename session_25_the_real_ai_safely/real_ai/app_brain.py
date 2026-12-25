# ============================================================
# CENIT AI ARCHITECTS - Session 25 - THE BRAIN OF THE APP (ready to use)
# It puts the 3 pieces together. Read it: it is the path of a text.
# ============================================================

import ai_part
import ai_rules
import connection
import messages


def get_answer(text):
    """Return (True, the reply) or (False, a message for the user)."""
    if not ai_part.REAL_AI or not connection.has_key():
        return True, messages.EXAMPLE + "\n\n" + ai_part.FAKE_REPLY   # free, and we say it is an example
    if not connection.can_call():
        return False, messages.LIMIT
    reply = connection.ask_ai(ai_rules.make_messages(text))
    if not reply:
        return False, messages.NO_ANSWER
    if not ai_rules.is_good(reply):
        return False, messages.NOT_POSSIBLE
    return True, reply
