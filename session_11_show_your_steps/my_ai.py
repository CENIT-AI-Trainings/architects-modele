# ============================================================
# CENIT AI ARCHITECTS - Session 11 - Your AI, in one place
# The two exercises import ask_ai() from this file.
# ============================================================

import os
import requests

API_KEY = os.environ.get("AI_API_KEY", "").strip()   # never written here!
API_URL = "https://passerelle-architects.cenit-ia.workers.dev/api/v1/chat/completions"
MODEL = "openai/gpt-4o-mini"


def ask_ai(question):
    """Send one question to the AI and return its answer."""
    # TODO: paste the body of ask_model() from session 10 here, with 1 change:
    #   - "model": MODEL
    # Keep "max_tokens": 200.
    return "..."
