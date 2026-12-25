# ============================================================
# CENIT AI ARCHITECTS - Session 10 - EXERCISE 1: Same prompt, 3 models
# Goal: send ONE prompt to 3 models and compare what comes back.
# ============================================================

import os
import requests

API_KEY = os.environ.get("AI_API_KEY", "").strip()   # never written here!
API_URL = "https://passerelle-architects.cenit-ia.workers.dev/api/v1/chat/completions"

MODELS = [
    "openai/gpt-4o-mini",
    "anthropic/claude-haiku-5.5",
    "mistralai/mistral-small-2603",
]

# Invented match. Keep it invented: no real person in your prompts.
NEWS = "Saturday: Atlas Stars beat Blue Lions 3-1 at home."

PROMPT = "Give me the result of this match in JSON: " + NEWS


def ask_model(model, question):
    """Send a question to ONE model and return its answer."""
    # STEP 1 - TODO: paste your ask_ai() code here, with 2 changes:
    #   - "model": model        (the parameter, not MODEL)
    #   - only a "user" message (no system prompt today: same test for all)
    # Keep "max_tokens": 200.
    return "..."


# This block runs only when you start THIS file (not when Exercise 2 imports it).
if __name__ == "__main__":
    print("Same prompt, 3 models")
    # STEP 2 - TODO: write a for loop that goes through MODELS.
    #          For each model: print its name, then print(repr(answer)).
    #          repr() shows everything, even the invisible line breaks.


# STEP 3 - Write what you see, for each model:
#   - Is there text before or after the JSON?
#   - Do the 3 models choose the same key names?
