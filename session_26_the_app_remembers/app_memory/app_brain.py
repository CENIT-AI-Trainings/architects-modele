# ============================================================
# CENIT AI ARCHITECTS - Session 26 - THE BRAIN OF THE APP (ready to use, new version)
# The path of a text, now with a memory: we send the last results, and we keep the new one.
# ============================================================

import ai_part
import ai_rules
import connection
import history_store
import memory_rules
import messages

USE_MEMORY = True   # False = the AI does not receive the old results


def add_memory(two):
    """Put the last results between the rules and the text of the user."""
    items = [item for item in history_store.load_history() if messages.EXAMPLE not in item["reply"]]
    memory = memory_rules.make_message(items)
    if not USE_MEMORY or memory is None:
        return two
    return two[:1] + [memory] + two[1:]


def remember(text, words):
    """Keep the useful part. A problem with the disk must not stop the app."""
    item = memory_rules.make_item(text, words)
    if not item:   # memory_rules.py is not ready yet
        return
    try:
        history_store.save_item(item)
    except OSError:
        print("Memory: not saved")


def get_answer(text):
    """Return (True, the reply) or (False, a message for the user)."""
    if not ai_part.REAL_AI or not connection.has_key():
        words = messages.EXAMPLE + "\n\n" + ai_part.FAKE_REPLY   # free, and we say it is an example
        remember(text, words)
        return True, words
    if not connection.can_call():
        return False, messages.LIMIT
    reply = connection.ask_ai(add_memory(ai_rules.make_messages(text)))
    if not reply:
        return False, messages.NO_ANSWER
    if not ai_rules.is_good(reply):
        return False, messages.NOT_POSSIBLE   # a refused reply is never kept
    remember(text, reply)
    return True, reply
