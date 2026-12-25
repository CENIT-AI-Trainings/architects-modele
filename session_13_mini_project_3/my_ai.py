# ============================================================
# CENIT AI ARCHITECTS - Session 13 - Your AI, in one place
# Same ask_ai() as in session 12: it receives a LIST of messages.
# ============================================================

import os
import requests

API_KEY = os.environ.get("AI_API_KEY", "").strip()   # never written here!
API_URL = "https://passerelle-architects.cenit-ia.workers.dev/api/v1/chat/completions"
MODEL = "openai/gpt-4o-mini"


def ask_ai(messages):
    """Send a list of messages to the AI and return its answer."""
    # TODO: paste the body of your ask_ai() from session 12 here, no change.
    # Keep "max_tokens": 200.
    return "..."
