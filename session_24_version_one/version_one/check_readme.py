# ============================================================
# CENIT AI ARCHITECTS - Session 24 - CHECK THE README (ready to use)
# Free: no AI call. Run it from the repository of your team: python check_readme.py
# It sees what is missing. It cannot see if a person understands: for that, ask a person!
# ============================================================

import re
from pathlib import Path

from check_repo import KEY, git

HERE = Path(__file__).resolve().parent
NEEDED = {"install": "pip install -r requirements.txt", "start": "streamlit run app.py", "test": "check_app.py",
          "the name of the key": "AI_API_KEY", "the real AI": "REAL_AI"}


def read():
    return (HERE / "README.md").read_text(encoding="utf-8", errors="replace")


def section(text, title):
    """Return the part of the README under one title."""
    found = re.search(r"^## " + title + r"\s*$(.*?)(?=^## |\Z)", text, re.M | re.S)
    return found.group(1) if found else ""


def answers(part, minimum):
    """Return the lines that are empty or too short."""
    lines = [line[2:] for line in part.split("\n") if line.startswith("- ")]
    problems = [] if lines else ["the lines are missing"]
    for line in lines:
        question, _, answer = line.partition(":")
        if len(answer.split()) < minimum:
            problems.append("'" + question + "': write " + ("an answer" if minimum == 1 else str(minimum) + " words or more"))
    return problems


def product_problems(text):
    """Role product."""
    top = text.split("## ")[0]
    problems = ["a TODO is still at the top"] if "TODO" in top or not top.startswith("# ") else []
    problems += answers(section(text, "The product"), 3)
    if "docs/screen.png" not in text:
        problems.append("the line of the picture docs/screen.png is missing")
    elif not (HERE / "docs" / "screen.png").exists():
        problems.append("the picture docs/screen.png is missing")
    return problems


def ai_problems(text):
    """Role AI."""
    return answers(section(text, "The AI"), 4)


def code_problems(text):
    """Role code."""
    part = section(text, "Start the app")
    problems = answers(part, 1)
    return problems + [name + ": " + words + " is missing" for name, words in NEEDED.items() if words not in part]


def safety_problems(text):
    """For everybody."""
    problems = []
    if KEY in text.lower():
        problems.append("STOP! There is a key in the README. Tell your trainer now")
    if re.search(r"[\w.+-]+@[\w-]+\.\w+", text):
        problems.append("there is an e-mail address: remove it")
    return problems


def all_problems():
    text = read()
    return {"Test A (the product, product)": product_problems(text), "Test B (the AI, ai)": ai_problems(text),
            "Test C (start the app, code)": code_problems(text), "Test D (safety, everybody)": safety_problems(text)}


if __name__ == "__main__":   # only when we run THIS file
    for name, problems in all_problems().items():
        print(name + ":", "not yet" if problems else "OK")
        for problem in problems:
            print("   -", problem)
    print("\nBranch:", git("branch", "--show-current")[1])
    print("4 OK? Good. Now a person must read it: this program does not understand your sentences.")
