# ============================================================
# CENIT AI ARCHITECTS - Session 30 - ASK THE FAKE USER (ready to use)
# python ask_fake_user.py - 1 call with the real AI. A classmate (h) or a reply written by CENIT (s) is free.
# ============================================================

from pathlib import Path

import connection
import fake_user
import public_page
import user_mission
from public_examples import EXAMPLES

REPORT = Path(__file__).resolve().parent / "my_tools" / "my_fake_user.md"   # git ignores this folder
SAVED = "1. The first page | I do not know which one to choose first.\n2. The Save button | I click on it and nothing happens.\n3. The reply | I do not know if it is right."


def ask_choice(question, choices):
    answer = ""
    while answer not in choices:
        answer = input(question).strip().lower()
    return answer


def make_page():
    """The words of the public app. The AI reads them: it does not see the app."""
    page = public_page
    return "\n".join([page.NAME, page.PROMISE, page.DEMO, page.CHOOSE] + [item["title"] for item in EXAMPLES])


if __name__ == "__main__":   # only when we run THIS file
    mission = user_mission.MISSION
    if "TODO" in mission:
        mission = input("The mission is not in your branch yet. Write it here, with the role product: ").strip()
    messages = fake_user.make_messages(mission, make_page())
    if "TODO" in fake_user.RULES or not messages:
        print("Not yet: finish RULES and make_messages() in fake_user.py.")
        raise SystemExit
    choice = ask_choice("1 = the real AI (1 call), h = a classmate, s = a reply written by CENIT (free): ", ["1", "h", "s"])
    if choice == "1" and not (connection.has_key() and connection.can_call()):
        print("No key, or no more calls: choose h or s.")
        raise SystemExit
    if choice == "1":
        reply = connection.ask_ai(messages)
    elif choice == "s":
        reply = SAVED
    else:
        print("\nYou play the AI.\n" + "\n\n".join(message["content"] for message in messages) + "\n\nYour reply (then an empty line):")
        lines = []
        while line := input():
            lines.append(line)
        reply = "\n".join(lines)
    if not reply:
        print("No reply. Try again later, or choose h or s.")
        raise SystemExit
    problems = fake_user.read_problems(reply)
    print("\nThe reply:\n" + reply + "\n\nThe problems that your function reads:", len(problems))
    report = ["# The fake user (" + {"1": "the AI", "h": "a classmate", "s": "written by CENIT"}[choice] + ")", ""]
    for item in problems:
        there = ask_choice("\n" + item["place"] + ": " + item["problem"] + "\nOpen the app. Is this place really there? (y/n) ", ["y", "n"])
        report.append("- " + item["place"] + ": " + item["problem"] + " -> "
                      + ("an idea: watch it with a real user" if there == "y" else "INVENTED: this place is not in our app"))
    print("\n" + "\n".join(report[2:]) if problems else "Nothing: finish read_problems() in fake_user.py.")
    REPORT.parent.mkdir(exist_ok=True)
    with open(REPORT, "a", encoding="utf-8") as file:
        file.write("\n".join(report) + "\n\n")
    print("\nSaved in my_tools/my_fake_user.md. The AI did not click: these are ideas, not results.")
