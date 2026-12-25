# ============================================================
# CENIT AI ARCHITECTS - Session 20 - TEAM TOOLS (ready to use)
# ask_ai() sends one message to the text AI and counts your calls.
# You do not need to change this file.
# ============================================================

import os
import requests

API_KEY = os.environ.get("AI_API_KEY", "").strip()   # never written here!
API_URL = "https://passerelle-architects.cenit-ia.workers.dev/api/v1/chat/completions"
MODEL = "openai/gpt-4o-mini"
LOG = "calls.txt"   # one line for each call you paid for
MAX_CALLS = 20

PROBLEMS = {
    401: "The key is missing or wrong. Tell your trainer.",
    402: "There is no credit left on the key. Tell your trainer.",
    403: "Refused: this key cannot use this model. Tell your trainer.",
    404: "This model is not available for this key. Tell your trainer.",
    429: "Too many requests. Wait one minute.",
}


def calls_used():
    """Count the calls already made."""
    if not os.path.exists(LOG):
        return 0
    with open(LOG, encoding="utf-8") as file:
        return len(file.readlines())


def ask_ai(prompt):
    """Send one message. Return the reply, or None if there is a problem."""
    if calls_used() >= MAX_CALLS:
        print("You have used your", MAX_CALLS, "calls. Work with the results you saved!")
        return None
    data = {"model": MODEL, "max_tokens": 200, "messages": [{"role": "user", "content": prompt}]}
    try:
        response = requests.post(API_URL, headers={"Authorization": "Bearer " + API_KEY}, json=data, timeout=60)
    except requests.exceptions.RequestException:
        print("No answer. Check the internet connection.")
        return None
    if response.status_code != 200:
        print(PROBLEMS.get(response.status_code, "The AI is not available right now."),
              "(code " + str(response.status_code) + ")")
        return None
    with open(LOG, "a", encoding="utf-8") as file:
        file.write("call\n")
    return response.json()["choices"][0]["message"]["content"]


def human_ai(prompt):
    """No key? A classmate plays the AI."""
    print("\n--- A classmate reads this and writes the answer ---\n" + prompt)
    return input("Answer of the human AI: ")


def ask_judge(question):
    """The judge is a human. Return True for yes."""
    answer = ""
    while answer not in ["y", "n"]:
        answer = input(question + " (y/n) ").strip().lower()
    return answer == "y"


def add_to_file(name, lines):
    """Add some lines at the end of a file."""
    with open(name, "a", encoding="utf-8") as file:
        file.write("\n".join(lines) + "\n\n")
    print("Written in", name)


if __name__ == "__main__":   # only when we run THIS file
    print("Key found." if API_KEY else "No key: everything works, except the real AI.")
    print("Calls used:", str(calls_used()) + "/" + str(MAX_CALLS))
