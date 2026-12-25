# ============================================================
# CENIT AI ARCHITECTS - Session 25 - THE CONNECTION
# Written by the role CODE, on the branch connection.
# Only this file touches the key. The key stays behind the counter.
# ============================================================

import os

import requests

from app_tools import API_URL, LOG, MAX_CALLS, MODEL, calls_used

# STEP 1 - TODO: read the key in the secrets of the codespace. NEVER write it here.
#   help: os.environ.get("AI_API_KEY", "").strip()
API_KEY = ""


def has_key():
    """Ready to use. True if there is a key. We never show it."""
    return API_KEY != ""


def can_call():
    """True if we can still call the AI (each call costs money)."""
    # STEP 2 - TODO: compare calls_used() and MAX_CALLS
    return True


def count_call():
    """Ready to use. One line in calls.txt for each call."""
    with open(LOG, "a", encoding="utf-8") as file:
        file.write("call\n")


def ask_ai(messages):
    """Send the messages. Return the reply, or None if there is a problem."""
    data = {"model": MODEL, "max_tokens": 200, "messages": messages}
    headers = {"Authorization": "Bearer " + API_KEY}
    # STEP 3 - TODO: this line works only when everything is fine. Protect it:
    #   try: ...   except requests.exceptions.RequestException: print("AI: no answer"), then return None
    response = requests.post(API_URL, headers=headers, json=data, timeout=60)

    # STEP 4 - TODO: if response.status_code is not 200:
    #   print("AI: code", response.status_code)   (in the terminal, for us, never on the page)
    #   then return None

    count_call()
    return response.json()["choices"][0]["message"]["content"]
