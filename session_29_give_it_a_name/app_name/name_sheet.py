# ============================================================
# CENIT AI ARCHITECTS - Session 29 - THE NAME SHEET (ready to use)
# python name_sheet.py - Free: no AI call. The facts about your name, then 5 questions with a proof.
# ============================================================

from pathlib import Path

import address_rules
import identity_card
import public_page
from find_old_name import find_left

REPORT = Path(__file__).resolve().parent / "my_tools" / "my_name.md"   # git ignores this folder
QUESTIONS = [("Say it", "One person heard the name one time. Did they write it right?"),
             ("Remember it", "Did somebody remember it after 10 minutes?"),
             ("Look for it", "Did a human look for this name with a search engine?"),
             ("The meaning", "Does it say something true about the product?"),
             ("The people", "Is there no person, no school and no known brand in the name?")]


def ask_choice(question, choices):
    answer = ""
    while answer not in choices:
        answer = input(question).strip().lower()
    return answer


if __name__ == "__main__":   # only when we run THIS file
    name = public_page.NAME
    address = address_rules.make_address(name)
    problems = address_rules.find_problems(address)
    left = find_left()
    facts = ["The name: " + name + " (before: " + identity_card.OLD_NAME + ")", "The slogan: " + identity_card.SLOGAN,
             "The start of the address: " + address + " (" + (", ".join(problems) or "no problem found") + ")",
             "The old name is still visible in: " + (", ".join(sorted({file for file, _ in left})) or "no file"),
             "The contrast of the colours: " + str(identity_card.contrast(identity_card.BACKGROUND, identity_card.WORDS)) + " (4.5 or more)"]
    print("THE FACTS\n" + "\n".join("- " + fact for fact in facts))
    report = ["# The identity of our product", "", "## The facts", ""] + ["- " + fact for fact in facts] + ["", "## Our answers", ""]
    print("\nYOUR ANSWERS: y = yes, n = no. A proof = what did you see or hear?")
    weak = (["the address"] if problems else []) + (["the old name"] if left else [])
    for title, question in QUESTIONS:
        answer = {"y": "yes", "n": "no"}[ask_choice("\n" + title + ". " + question + " (y/n) ", ["y", "n"])]
        proof = input("The proof: ").strip() or "no proof"
        report.append("- **" + title + ":** " + answer + ". Proof: " + proof)
        if answer == "no" or proof == "no proof":
            weak.append(title)
    print("\nLook at this first:", ", ".join(weak) or "nothing. Show this sheet to your trainer")
    report += ["", "- To look at first: " + (", ".join(weak) or "nothing"),
               "- Why not the two other finalists: " + input("Why not the two other finalists? ").strip(),
               "- The new address: " + (input("The new public address (press Enter if it is not online yet): ").strip() or "not online yet"), "", ""]
    REPORT.parent.mkdir(exist_ok=True)
    with open(REPORT, "a", encoding="utf-8") as file:
        file.write("\n".join(report))
    print("Saved in my_tools/my_name.md. We looked, but only a specialist can say that a name is really free.")
