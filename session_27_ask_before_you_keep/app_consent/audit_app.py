# ============================================================
# CENIT AI ARCHITECTS - Session 27 - THE AUDIT OF OUR APP (ready to use)
# python audit_app.py - Free: no AI call. First the facts, then 7 questions, with a proof for each one.
# It is an exercise. It does not say that your app respects the law: only a specialist can say it.
# ============================================================

from pathlib import Path

import history_store
from check_repo import git
from key_inspection import find_leaks
from privacy_filter import find_personal

REPORT = Path(__file__).resolve().parent / "my_tools" / "my_audit.md"   # git ignores this folder
QUESTIONS = [("The reason", "Do we know why we keep each thing?"),
             ("The minimum", "Do we keep only what is useful?"),
             ("The time", "Does the user know how long we keep it?"),
             ("The question", "Do we ask BEFORE we keep, in clear words?"),
             ("The no", "Does the app still work when the user says no?"),
             ("The control", "Can the user see everything, and delete it?"),
             ("The AI", "Does the user know that the text goes to an AI?")]


def find_facts():
    """What the program can see alone."""
    items = history_store.load_history()
    private = sum(1 for item in items if find_personal(" ".join(str(value) for value in item.values())))
    in_git = git("log", "--all", "--oneline", "--", "history*.json")[1]
    return ["Results in the history now: " + str(len(items)) + " (maximum " + str(history_store.MAX_ITEMS) + ")",
            "What we keep for each one: " + (", ".join(items[0]) if items else "nothing yet"),
            "Results where our filter finds personal data: " + str(private),
            "The history is in git: " + ("YES, tell your trainer" if in_git else "no"),
            "A key is in the files or in the history: " + ("YES, tell your trainer" if find_leaks()[0] else "no")]


def ask_choice(question, choices):
    answer = ""
    while answer not in choices:
        answer = input(question).strip().lower()
    return answer


if __name__ == "__main__":   # only when we run THIS file
    facts = find_facts()
    print("THE FACTS\n" + "\n".join("- " + fact for fact in facts))
    report = ["# The audit of our app", "", "## The facts", ""] + ["- " + fact for fact in facts] + ["", "## Our answers", ""]
    print("\nYOUR ANSWERS: y = yes, n = no, p = partly. A proof = where do you see it? (a page, a sentence, a file)")
    weak = []
    for name, question in QUESTIONS:
        answer = {"y": "yes", "n": "no", "p": "partly"}[ask_choice("\n" + name + ". " + question + " (y/n/p) ", ["y", "n", "p"])]
        proof = input("The proof: ").strip() or "no proof"
        report.append("- **" + name + ":** " + answer + ". Proof: " + proof)
        if answer != "yes" or proof == "no proof":
            weak.append(name)
    print("\nLook at this first:", ", ".join(weak) or "everything has a proof. Ask another team to check!")
    report += ["", "- To look at first: " + (", ".join(weak) or "nothing"),
               "- The ONE thing we repair now: " + input("The ONE thing you repair now: ").strip(), ""]
    REPORT.parent.mkdir(exist_ok=True)
    with open(REPORT, "a", encoding="utf-8") as file:
        file.write("\n".join(report) + "\n")
    print("Saved in my_tools/my_audit.md. Repair, then run it again: the new audit goes under the old one.")
