# ============================================================
# CENIT AI ARCHITECTS - Session 27 - OUR FILTER OR THE AI? (ready to use)
# 5 INVENTED sentences: which ones speak about a person we can recognise?
# python compare_filters.py - The real AI costs 1 call.
# In a real app, we never send personal data to an AI only to check it: it would be too late!
# ============================================================

import re
from pathlib import Path

import connection
import privacy_filter

REPORT = Path(__file__).resolve().parent / "my_tools" / "my_filter_test.md"   # git ignores this folder
SENTENCES = [("Water boils at 100 degrees at sea level.", "no"),
             ("Write to sam@example.com for the lesson.", "yes"),
             ("Call 0600 000 000 after school.", "yes"),
             ("The goalkeeper of our school team is sick today.", "yes"),
             ("The weather in Rabat is nice today.", "no")]
RULES = ("You read 5 numbered sentences. For each one, answer yes if it gives information about a person who can be "
         "recognised, directly or indirectly. If not, answer no. Write only 5 lines, like this: 1. yes")
SAVED = "1. no\n2. yes\n3. yes\n4. no\n5. no"


def ask_choice(question, choices):
    answer = ""
    while answer not in choices:
        answer = input(question).strip().lower()
    return answer


def read_answers(reply):
    """Find yes or no for each number. "?" = the AI did not answer in the right form."""
    found = {number: word.lower() for number, word in re.findall(r"([1-5])\W+(yes|no)\b", reply, re.IGNORECASE)}
    return [found.get(str(number), "?") for number in range(1, 6)]


if __name__ == "__main__":   # only when we run THIS file
    if not privacy_filter.PRIVATE_WORDS:
        print("Not yet: finish privacy_filter.py, then bring the pieces together in main.")
        raise SystemExit
    choice = ask_choice("1 = the real AI (1 call), h = a classmate, s = a saved reply (free): ", ["1", "h", "s"])
    if choice == "1" and not (connection.has_key() and connection.can_call()):
        print("No key, or no more calls: choose h or s.")
        raise SystemExit
    numbered = "\n".join(str(n) + ". " + text for n, (text, _) in enumerate(SENTENCES, 1))
    if choice == "1":
        reply = connection.ask_ai([{"role": "system", "content": RULES}, {"role": "user", "content": numbered}])
    elif choice == "h":
        print("\nYou play the AI. Read, and answer yes or no: is there a person we can recognise?\n" + numbered)
        reply = "\n".join(str(n) + ". " + ask_choice(str(n) + "? ", ["yes", "no"]) for n in range(1, 6))
    else:
        print("This reply is written by CENIT, not by an AI.")
        reply = SAVED
    if not reply:
        print("The AI did not answer. Try again later, or choose h or s.")
        raise SystemExit
    lines = ["| The sentence | A human says | Our filter | " + {"1": "The AI", "h": "A classmate", "s": "Saved reply"}[choice] + " |",
             "|---|---|---|---|"]
    for (text, truth), other in zip(SENTENCES, read_answers(reply)):
        ours = "yes" if privacy_filter.find_personal(text) else "no"
        lines.append("| " + text + " | " + truth + " | " + ours + ("" if ours == truth else " (missed)")
                     + " | " + other + ("" if other == truth else " (missed)") + " |")
    print("\n" + "\n".join(lines))
    idea = input("\nWhat can our filter NOT see? ").strip()
    REPORT.parent.mkdir(exist_ok=True)
    with open(REPORT, "a", encoding="utf-8") as file:
        file.write("# Our filter or the AI?\n\n" + "\n".join(lines) + "\n\n- What our filter cannot see: " + idea + "\n\n")
    print("Saved in my_tools/my_filter_test.md")
