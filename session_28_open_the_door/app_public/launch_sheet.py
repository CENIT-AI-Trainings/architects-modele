# ============================================================
# CENIT AI ARCHITECTS - Session 28 - THE LAUNCH SHEET (ready to use)
# python launch_sheet.py - Free: no AI call. First the facts, then 6 questions with a proof, then GO or NOT YET.
# ============================================================

from pathlib import Path

import public_files
from make_public import find_problems

REPORT = Path(__file__).resolve().parent / "my_tools" / "my_launch.md"   # git ignores this folder
QUESTIONS = [("The promise", "Can a stranger say what the app does, after 10 seconds?"),
             ("The truth", "Does the page say that it is a demo, with saved replies?"),
             ("The replies", "Did a human read each reply with its text?"),
             ("The people", "Is there no name, no photo and no school in the public files?"),
             ("The key", "Does the key stay inside?"),
             ("The adults", "Did the trainer say yes, and do we know who can close the door?")]


def ask_choice(question, choices):
    answer = ""
    while answer not in choices:
        answer = input(question).strip().lower()
    return answer


if __name__ == "__main__":   # only when we run THIS file
    print("One moment: we visit the app in an empty folder...")
    problems = find_problems()
    facts = ["What goes out: " + (", ".join(public_files.FILES) or "nothing yet"),
             "Libraries: " + (", ".join(public_files.LIBRARIES) or "nothing yet"),
             "In an empty folder, without a key: " + ("PROBLEM" if problems else "it works")] + problems
    print("\nTHE FACTS\n" + "\n".join("- " + fact for fact in facts))
    report = ["# The launch sheet", "", "## The facts", ""] + ["- " + fact for fact in facts] + ["", "## Our answers", ""]
    print("\nYOUR ANSWERS: y = yes, n = no. A proof = where do you see it?")
    weak = ["the facts"] if problems else []
    for name, question in QUESTIONS:
        answer = {"y": "yes", "n": "no"}[ask_choice("\n" + name + ". " + question + " (y/n) ", ["y", "n"])]
        proof = input("The proof: ").strip() or "no proof"
        report.append("- **" + name + ":** " + answer + ". Proof: " + proof)
        if answer == "no" or proof == "no proof":
            weak.append(name)
    decision = "NOT YET. Look at: " + ", ".join(weak) if weak else "GO. Show this sheet to your trainer: they open the door"
    print("\n" + decision)
    report += ["", "- **Our decision:** " + decision]
    address = input("The public address (press Enter if it is not online yet): ").strip()
    report += ["- The address: " + (address or "not online yet"), "", ""]
    REPORT.parent.mkdir(exist_ok=True)
    with open(REPORT, "a", encoding="utf-8") as file:
        file.write("\n".join(report))
    print("Saved in my_tools/my_launch.md. \"Not yet\" is a good decision when it is true.")
