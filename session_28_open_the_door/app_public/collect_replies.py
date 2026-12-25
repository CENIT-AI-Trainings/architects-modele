# ============================================================
# CENIT AI ARCHITECTS - Session 28 - COLLECT THE REPLIES (ready to use)
# It sends the texts of public_examples.py to the AI: 1 call for each example.
# python collect_replies.py - Then the role AI reads, checks and copies the replies.
# ============================================================

from pathlib import Path

import ai_rules
import connection
from privacy_filter import find_personal
from public_examples import EXAMPLES

REPORT = Path(__file__).resolve().parent / "my_tools" / "my_replies.md"   # git ignores this folder


def ask_choice(question, choices):
    answer = ""
    while answer not in choices:
        answer = input(question).strip().lower()
    return answer


def ask_classmate(text):
    """A classmate plays the AI. They write some lines, then an empty line."""
    print("\nYou play the AI. Your rules:\n" + ai_rules.RULES + "\n\nThe text:\n" + text + "\n\nYour reply (then an empty line):")
    lines = []
    while line := input():
        lines.append(line)
    return "\n".join(lines)


if __name__ == "__main__":   # only when we run THIS file
    ready = [number for number, item in enumerate(EXAMPLES, 1) if "TODO" not in item["title"] + item["text"]]
    if not ready:
        print("Not yet: write the titles and the texts in public_examples.py first.")
        raise SystemExit
    pick = ask_choice("Which example? " + ", ".join(map(str, ready)) + ", or a = all: ", [str(n) for n in ready] + ["a"])
    who = ask_choice("1 = the real AI (1 call for each example), h = a classmate (free): ", ["1", "h"])
    saved = 0
    for number in ready if pick == "a" else [int(pick)]:
        item = EXAMPLES[number - 1]
        if find_personal(item["title"] + " " + item["text"]):
            print("\nExample", number, ": your filter finds personal data. Change the text first.")
            continue
        if who == "1" and not (connection.has_key() and connection.can_call()):
            print("\nNo key, or no more calls: choose h.")
            break
        reply = connection.ask_ai(ai_rules.make_messages(item["text"])) if who == "1" else ask_classmate(item["text"])
        if not reply:
            print("\nExample", number, ": no reply. Try again later, or choose h.")
            continue
        source = "ai" if who == "1" else "classmate"
        form = "good form" if ai_rules.is_good(reply) else "NOT the form of your contract"
        block = "## " + item["title"] + "\n\nsource: " + source + " (" + form + ")\n\n" + reply + "\n"
        print("\n" + block)
        REPORT.parent.mkdir(exist_ok=True)
        with open(REPORT, "a", encoding="utf-8") as file:
            file.write(block + "\n")
        saved += 1
    if saved:
        print("Saved in my_tools/my_replies.md. A good form is not always a true reply: read it with the text!")
