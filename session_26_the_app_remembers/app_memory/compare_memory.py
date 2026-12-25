# ============================================================
# CENIT AI ARCHITECTS - Session 26 - WITH AND WITHOUT MEMORY (ready to use)
# The same text, 3 times: python compare_memory.py
# 1. the first reply   2. a second reply without memory   3. a second reply with memory
# The real AI costs 3 calls. Your history file is not changed.
# ============================================================

from pathlib import Path

import ai_rules
import connection
import memory_rules
import test_texts
from app_tools import MAX_CALLS, calls_used

REPORT = Path(__file__).resolve().parent / "my_tools" / "my_memory_test.md"   # git ignores this folder
SAVED = ["1. At what temperature does water boil?\n2. Where does it boil at 100 degrees?\n3. What changes on a mountain?",
         "1. At what temperature does water boil at sea level?\n2. What changes on a mountain?\n3. Where is it 100 degrees?",
         "1. Why is cooking slower on a mountain?\n2. Is 95 degrees enough at sea level?\n3. Where does water boil first?"]


def ask_choice(question, choices):
    answer = ""
    while answer not in choices:
        answer = input(question).strip().lower()
    return answer


def human(messages):
    """No key? A classmate plays the AI."""
    print("\n--- A classmate reads ONLY this, and plays the AI ---")
    for message in messages:
        print("[" + message["role"] + "]", message["content"])
    return input("Answer of the classmate: ")


if __name__ == "__main__":   # only when we run THIS file
    text = test_texts.NORMAL
    if memory_rules.make_message([memory_rules.make_item(text, "A reply")]) is None:
        print("Not yet: finish memory_rules.py, then bring the pieces together in main.")
        raise SystemExit
    print("Calls used:", str(calls_used()) + "/" + str(MAX_CALLS))
    choice = ask_choice("1 = the real AI (3 calls), h = a classmate, s = saved replies (free): ", ["1", "h", "s"])
    if choice == "1" and not connection.has_key():
        print("No key here: choose h or s.")
        raise SystemExit
    if choice == "1" and calls_used() + 3 > MAX_CALLS:
        print("Not enough calls for this test: choose h or s.")
        raise SystemExit
    if choice == "s":
        print("These replies are about Revision Coach. They are written by CENIT, not by an AI.")
    saved = iter(SAVED)
    ask = {"1": connection.ask_ai, "h": human, "s": lambda messages: next(saved)}[choice]
    two = ai_rules.make_messages(text)
    names = ["1. THE FIRST REPLY", "2. AGAIN, WITHOUT MEMORY", "3. AGAIN, WITH MEMORY"]
    replies = []
    for name in names:
        sent = two
        if name == names[2]:
            memory = memory_rules.make_message([memory_rules.make_item(text, replies[0])])
            sent = two[:1] + [memory] + two[1:]
            print("\nThe message of the memory:\n" + memory["content"])
        reply = ask(sent)
        if not reply:
            print("The AI did not answer. Try again later, or choose h or s.")
            raise SystemExit
        replies.append(reply)
        print("\n== " + name + "\n" + reply)
    better = ask_choice("\nIs number 3 more useful than number 2? (y/n) ", ["y", "n"])
    why = input("Why? What repeats, what is new? ").strip()
    kind = {"1": "real AI", "h": "a classmate", "s": "saved replies"}[choice]
    lines = ["# With and without memory (" + kind + ")", ""]
    for name, reply in zip(names, replies):
        lines += ["## " + name, "", reply, ""]
    lines += ["- Memory is more useful: " + {"y": "yes", "n": "no"}[better], "- Why: " + why, ""]
    REPORT.parent.mkdir(exist_ok=True)
    with open(REPORT, "a", encoding="utf-8") as file:
        file.write("\n".join(lines) + "\n")
    print("\nSaved in my_tools/my_memory_test.md. One test is not a proof: another test can be different.")
