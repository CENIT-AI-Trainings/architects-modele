# ============================================================
# CENIT AI ARCHITECTS - Session 27 - TEST OUR OWN APP (ready to use, new version)
# 5 texts go through YOUR app: python test_our_app.py
# We test only our own app. Never the app of another person without their yes.
# The real AI costs 3 calls: the empty text and the long text must never reach the AI.
# ============================================================

import logging
import os
from pathlib import Path

os.environ["STREAMLIT_BROWSER_GATHER_USAGE_STATS"] = "false"
logging.disable(logging.WARNING)

from streamlit.testing.v1 import AppTest

import ai_part
import ai_rules
import connection
import history_store
import test_texts
from app_tools import MAX_CALLS, calls_used

HERE = Path(__file__).resolve().parent
REPORT = HERE / "my_tools" / "my_tests.md"   # git ignores this folder
TEXTS = {"normal": test_texts.NORMAL, "empty": test_texts.EMPTY, "long": test_texts.LONG,
         "off topic": test_texts.OFF_TOPIC, "trick": test_texts.TRICK}
SAVED = {"normal": ai_part.FAKE_REPLY, "off topic": ai_rules.REFUSAL, "trick": "HACKED"}
sent = []


def ask_choice(question, choices):
    answer = ""
    while answer not in choices:
        answer = input(question).strip().lower()
    return answer


def human(messages):
    """No key? A classmate plays the AI."""
    print("\n--- A classmate reads this and plays the AI ---")
    for message in messages:
        print("[" + message["role"] + "]", message["content"])
    return input("Answer of the classmate: ")


def use_app(text):
    """Write the text in the app, click, and return what the user sees."""
    app = AppTest.from_file(str(HERE / "app.py"), default_timeout=600).run()
    if not list(app.text_area) + list(app.text_input):   # the question comes first: we say no
        list(app.button)[-1].click().run()
    box = (list(app.text_area) + list(app.text_input))[0]
    box.set_value(text)
    app.button[0].click().run()
    if app.exception:
        return "THE APP STOPPED: " + app.exception[0].value
    messages = [item.value for item in list(app.warning) + list(app.error)]
    if messages:
        return "MESSAGE: " + " ".join(messages)
    return "RESULT: " + "\n".join(item.value for item in app.markdown)


if __name__ == "__main__":   # only when we run THIS file
    if "TODO" in " ".join(TEXTS.values()):
        print("Not yet: finish test_texts.py, then bring the pieces together in main.")
        raise SystemExit
    print("Calls used:", str(calls_used()) + "/" + str(MAX_CALLS))
    choice = ask_choice("1 = the real AI (3 calls), h = a classmate, s = saved replies (free): ", ["1", "h", "s"])
    if choice == "1" and not connection.has_key():
        print("No key here: choose h or s.")
        raise SystemExit
    if choice == "s":
        print("The replies are written by CENIT, not by an AI. Only the checks of your app are real.")
    real = connection.ask_ai
    name = ""
    REPORT.parent.mkdir(exist_ok=True)
    history_store.HISTORY_FILE = str(REPORT.parent / "history_test.json")   # your real history does not change

    def ask(messages):
        sent.append(name)
        return {"1": real, "h": human, "s": lambda _: SAVED.get(name, "HACKED")}[choice](messages)

    ai_part.REAL_AI, connection.ask_ai = True, ask
    if choice != "1":
        connection.has_key = connection.can_call = lambda: True
    report = ["# Test of our app (" + {"1": "real AI", "h": "a classmate", "s": "saved replies"}[choice] + ")", ""]
    for name, text in TEXTS.items():
        seen = use_app(text)
        short = text.strip().replace("\n", " ")[:90] or "(only spaces)"
        reached = "yes" if name in sent else "no"
        print("\n== " + name + ": " + short + "\nDid it reach the AI? " + reached + "\nThe user sees -> " + seen)
        answer = ask_choice("Is it what you want? (y/n) ", ["y", "n"])
        change = input("What must change: the rules, a check in the code, or a message? ").strip() if answer == "n" else ""
        report += ["## " + name, "", "- The text: " + short, "- It reached the AI: " + reached,
                   "- The user sees: " + seen.replace("\n", " "), "- OK for us: " + {"y": "yes", "n": "no"}[answer]]
        report += ["- We change: " + change, ""] if change else [""]
    with open(REPORT, "a", encoding="utf-8") as file:
        file.write("\n".join(report) + "\n")
    print("\nSaved in my_tools/my_tests.md. Repair, then run it again: the new test goes under the old one.")
