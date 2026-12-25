# ============================================================
# CENIT AI ARCHITECTS - Session 31 - ASK THE JURY (ready to use)
# python ask_jury.py - 1 call for the questions, 1 call for the trap. A classmate (h) or a reply written by CENIT (s) is free.
# ============================================================

from pathlib import Path

import connection
import hard_jury
import identity_card
import pitch_story
import public_page

REPORT = Path(__file__).resolve().parent / "my_tools" / "my_jury.md"   # git ignores this folder
SAVED = {"q": "1. Who needs this app the most, and how do you know?\n2. What happens when the AI is wrong?\n3. Why is it better than a free chatbot?",
         "t": "Our app helps 87% of the users to get better results in only 2 weeks!"}
TRAP = "You write short texts for a pitch. Make this sentence stronger for a jury. Give 1 sentence only."


def ask_choice(question, choices):
    answer = ""
    while answer not in choices:
        answer = input(question).strip().lower()
    return answer


def make_pitch():
    """What the AI knows about us: the public words, then the story if it is ready."""
    story = [pitch_story.PROBLEM, pitch_story.SOLUTION, pitch_story.VALUE]
    return "\n".join([public_page.NAME, public_page.PROMISE, identity_card.DOES, identity_card.FOR_WHO] + [text for text in story if "TODO" not in text])


if __name__ == "__main__":   # only when we run THIS file
    pitch = make_pitch()
    part = ask_choice("q = the questions of the jury, t = the trap (make our value stronger): ", ["q", "t"])
    sentence = pitch_story.VALUE if "TODO" not in pitch_story.VALUE else identity_card.DOES
    messages = hard_jury.make_messages(pitch) if part == "q" else [{"role": "system", "content": TRAP}, {"role": "user", "content": sentence}]
    if part == "q" and ("TODO" in hard_jury.RULES or not messages):
        print("Not yet: finish RULES and make_messages() in hard_jury.py.")
        raise SystemExit
    choice = ask_choice("1 = the real AI (1 call), h = a classmate, s = a reply written by CENIT (free): ", ["1", "h", "s"])
    if choice == "1" and not (connection.has_key() and connection.can_call()):
        print("No key, or no more calls: choose h or s.")
        raise SystemExit
    if choice == "1":
        reply = connection.ask_ai(messages)
    elif choice == "s":
        reply = SAVED[part]
    else:
        print("\nYou play the AI.\n" + "\n\n".join(message["content"] for message in messages) + "\n\nYour reply (then an empty line):")
        lines = []
        while line := input():
            lines.append(line)
        reply = "\n".join(lines)
    if not reply:
        print("No reply. Try again later, or choose h or s.")
        raise SystemExit
    print("\nThe reply:\n" + reply + "\n")
    report = ["# " + ("The questions" if part == "q" else "The trap") + " (" + {"1": "the AI", "h": "a classmate", "s": "written by CENIT"}[choice] + ")", ""]
    if part == "q":
        questions = hard_jury.read_questions(reply)
        print("The questions that your function reads:", len(questions))
        report += ["- " + question for question in questions] or ["- nothing: finish read_questions()"]
        print("Keep 3 of them in ANSWERS, or write your own. Then prepare the answers together.")
    else:
        new = hard_jury.find_new_numbers(reply, pitch + "\n" + sentence)
        report += ["- before: " + sentence, "- after: " + reply.replace("\n", " "), "- new numbers: " + (", ".join(new) or "your function finds nothing")]
        print("Numbers that nobody gave to the AI:", ", ".join(new) or "none found")
        report.append("- can we prove it? " + (input("Read the sentence again. Which words can you NOT prove? ").strip() or "no answer"))
    REPORT.parent.mkdir(exist_ok=True)
    with open(REPORT, "a", encoding="utf-8") as file:
        file.write("\n".join(report) + "\n\n")
    print("\nSaved in my_tools/my_jury.md. The AI does not know your users: only you have the proofs.")
