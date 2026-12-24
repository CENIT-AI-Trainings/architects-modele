# ============================================================
# CENIT AI ARCHITECTS - Session 24 - THE REVIEW HELPER (ready to use)
# Run it on the branch of a TEAMMATE: python review_helper.py
# 1. You answer 4 questions. 2. The AI makes 3 remarks. 3. You decide: true, false or not important.
# ============================================================

import re
from pathlib import Path

from app_tools import ask_ai, human_ai
from check_repo import KEY, git

HERE = Path(__file__).resolve().parent
REVIEW = HERE / "my_tools" / "my_review.md"   # git ignores this folder: the review stays on your machine
QUESTIONS = ["Did you open the app (or the README), and does it work?",
             "Did you try an empty text and a long text (or each command of the README)?",
             "Do you understand all the names and all the messages?",
             "Are you sure: no key, no name, no personal data?"]
WORDS = {"t": "true", "f": "false", "n": "not important"}
SAVED_CODE = '''def text_problem(text):
    if len(text.split()) > 150:
        return "Your text is too long."
    return ""'''
SAVED = """1. An empty text is accepted.
2. A text of exactly 150 words is refused.
3. The word "text" could be a longer name."""


def find_remarks(reply):
    """Cut the reply of the AI into 3 remarks maximum, without the numbers."""
    lines = [re.sub(r"^\s*(\d+[.)]|[-*])\s*", "", line).strip() for line in (reply or "").split("\n")]
    return [line for line in lines if line][:3]


def make_prompt(changes):
    return ("You review a change in a small Python and Streamlit app made by students. Give exactly 3 short remarks, "
            "numbered 1 to 3, one line each, about real problems for the user or for the code. "
            "Simple English. Do not write code.\n\nThe change:\n" + changes[:4000])


def ask_choice(question, choices):
    """Ask again until the answer is one of the choices."""
    answer = ""
    while answer not in choices:
        answer = input(question).strip().lower()
    return answer


def ask_text(question):
    """Ask again until there is an answer."""
    answer = ""
    while not answer:
        answer = input(question).strip()
    return answer


if __name__ == "__main__":   # only when we run THIS file
    branch = git("branch", "--show-current")[1]
    changes = git("diff", "origin/main...HEAD")[1]
    print("Branch:", branch)
    if branch in ["main", "master", ""] or not changes:
        print("Nothing to review here. First: git fetch, then git switch name-of-the-branch")
    elif KEY + "v" in changes.lower():
        print("STOP! There is a key in this branch. Nothing was sent to the AI. Tell your trainer now.")
    else:
        print(git("diff", "--stat", "origin/main...HEAD")[1])
        report = ["# My review of the branch " + branch, "", "## My 4 questions", ""]
        print("\nPART 1 - You first. The AI comes after.")
        for question in QUESTIONS:
            answer = ask_choice(question + " (y/n) ", ["y", "n"])
            report.append("- " + question + " " + {"y": "yes", "n": "no"}[answer])
        report += ["", "My question to my teammate: " + ask_text("Your question to your teammate: "), ""]

        print("\nPART 2 - The remarks. They can be true, false or not important.")
        choice = ask_choice("1 = the AI (1 call), h = a classmate, s = a saved example: ", ["1", "h", "s"])
        if choice == "s":
            print("\nThis is an example written by CENIT, not a reply of an AI. The code:\n" + SAVED_CODE)
        reply = SAVED if choice == "s" else {"1": ask_ai, "h": human_ai}[choice](make_prompt(changes))
        remarks = find_remarks(reply)
        if not remarks:
            print("No remark this time. Run again, or choose h or s.")
        else:
            report += ["## The remarks (" + {"1": "real AI", "h": "a classmate", "s": "saved example"}[choice] + ")", ""]
            for remark in remarks:
                print("\n->", remark)
                answer = ask_choice("t = true, f = false, n = not important: ", list(WORDS))
                report += ["- " + remark, "  - My decision: " + WORDS[answer],
                           "  - How I know: " + ask_text("How do you know? (what you opened, read or tried) ")]
            report += ["", "To change before the merge: " + ask_text("\nWhat must change before the merge? (or: nothing) ")]
            REVIEW.parent.mkdir(exist_ok=True)
            with open(REVIEW, "a", encoding="utf-8") as file:
                file.write("\n".join(report) + "\n\n")
            print("\nSaved in my_tools/my_review.md. Copy the useful part into the merge request on GitHub.")
