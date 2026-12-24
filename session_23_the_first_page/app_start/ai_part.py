# ============================================================
# CENIT AI ARCHITECTS - Session 23 - THE AI PART
# Written by the role AI, on the branch ai-part.
# This file does not know the pages. It receives a text and it returns a text.
# ============================================================

from app_tools import ask_ai

REAL_AI = False   # False = the fake reply, free. True = the real AI, 1 call for each click

# STEP 1 - TODO: a fake reply, in the form that your contract promises (docs/ai_contract.md)
FAKE_REPLY = "TODO"


def make_prompt(text):
    """Return the complete message for the AI: the rules of the contract, then the text of the user."""
    # STEP 2 - TODO: write the rules of YOUR contract, then add the text
    #   3 rules or more: what it returns, how many words, what it says if it does not know
    #   help: return "Rule 1. Rule 2. Rule 3.\n\nText of the user:\n" + text
    return ""


def get_reply(text):
    """Return the reply for the user, or None if the AI does not answer."""
    # STEP 3 - TODO:
    #   if REAL_AI is True -> return ask_ai(make_prompt(text))
    #   if not             -> return FAKE_REPLY
    return None
