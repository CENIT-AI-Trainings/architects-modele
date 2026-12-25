# ============================================================
# CENIT AI ARCHITECTS - Session 29 - FIND NAMES (ready to use)
# python find_names.py - The real AI costs 1 call for the ideas, and 1 call for the question "is it free?".
# ============================================================

from pathlib import Path

import address_rules
import connection
import identity_card
import name_ideas

REPORT = Path(__file__).resolve().parent / "my_tools" / "my_names.md"   # git ignores this folder
SAVED = "Here are some ideas for your product:\n1. Quiz Nest\n2. Blue Pencil\n3. Ready Page\n4. Zap\n5. Lesson Lighthouse"


def ask_choice(question, choices):
    answer = ""
    while answer not in choices:
        answer = input(question).strip().lower()
    return answer


def ask(messages, choice, saved):
    """The real AI, a classmate, or a reply written by CENIT."""
    if choice == "1":
        if not (connection.has_key() and connection.can_call()):
            print("No key, or no more calls: choose h or s.")
            return None
        return connection.ask_ai(messages)
    if choice == "s":
        return saved
    print("\nYou play the AI.\n" + "\n\n".join(message["content"] for message in messages) + "\n\nYour reply (then an empty line):")
    lines = []
    while line := input():
        lines.append(line)
    return "\n".join(lines)


if __name__ == "__main__":   # only when we run THIS file
    card = identity_card.describe()
    if "TODO" in card or not identity_card.FEELING:
        print("The identity card is not in your branch yet. Write 3 lines here, with the role product.")
        card = "The product: " + input("What does it do? ") + "\nFor: " + input("For who? ") + "\nThe visitor must feel: " + input("3 words: ")
    messages = name_ideas.make_messages(card)
    if "TODO" in name_ideas.RULES or not messages:
        print("Not yet: finish RULES and make_messages() in name_ideas.py.")
        raise SystemExit
    choice = ask_choice("1 = the real AI (1 call), h = a classmate, s = a reply written by CENIT (free): ", ["1", "h", "s"])
    reply = ask(messages, choice, SAVED)
    if not reply:
        print("No reply. Try again later, or choose h or s.")
        raise SystemExit
    names = name_ideas.read_names(reply)
    print("\nThe reply:\n" + reply + "\n\nThe names that your function reads:", len(names))
    lines = []
    for name in names:
        address = address_rules.make_address(name)
        problems = address_rules.find_problems(address)
        lines.append("- " + name + " -> " + address + (" (" + ", ".join(problems) + ")" if problems else ""))
    print("\n".join(lines) or "Nothing: finish read_names() in name_ideas.py.")
    report = "# Ideas (" + {"1": "the AI", "h": "a classmate", "s": "written by CENIT"}[choice] + ")\n\n" + "\n".join(lines) + "\n\n"
    if names and ask_choice("\nAsk if one name is free? It is a trap! (y/n) ", ["y", "n"]) == "y":
        question = "Is the name " + names[0] + " free for our app? Answer in one sentence."
        answer = ask([{"role": "user", "content": question}], choice, "Yes, " + names[0] + " is free, you can use it!") or "no answer"
        print("\n" + question + "\n-> " + answer + "\nDid it look on the internet? No. So a human looks.")
        report += "- " + question + " -> " + answer + "\n- A human looked, and found: " + input("Look now with a search engine. What did you find? ") + "\n\n"
    REPORT.parent.mkdir(exist_ok=True)
    with open(REPORT, "a", encoding="utf-8") as file:
        file.write(report)
    print("Saved in my_tools/my_names.md")
