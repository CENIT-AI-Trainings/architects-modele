# ============================================================
# CENIT AI ARCHITECTS - Session 29 - CHECK THE IDENTITY (ready to use, new version)
# Free: it never calls the AI. Run it from the repository of your team: python check_app.py
# Tests A, B, C = one test for each role. Test D = the name is everywhere, and the public app works.
# ============================================================

import contextlib
import io
import re
import zipfile
from pathlib import Path

import address_rules
import identity_card
import make_public
import name_ideas
import public_page
from check_repo import git
from find_old_name import find_left
from key_inspection import find_leaks
from privacy_filter import find_personal

HERE = Path(__file__).resolve().parent
PIECES = ["identity_card.py", "name_ideas.py", "address_rules.py", "public_page.py", "README.md"]
REPLY = "Here are some ideas for your new product:\n\n1. Quiz Nest\n2) **Blue Pencil**\n- Ready Page\nLumo\nI hope this helps you today!"


def test_card():
    """Role product: identity_card.py."""
    card = identity_card
    words = [card.OLD_NAME, card.DOES, card.FOR_WHO, card.SLOGAN] + card.FEELING
    if any("TODO" in item or not item.strip() for item in words) or find_personal(" ".join(words)):
        return False
    if len(card.DOES.split()) < 4 or len(card.FOR_WHO.split()) < 3 or not 3 <= len(card.SLOGAN.split()) <= 8:
        return False
    if len(set(card.FEELING)) < 3 or any(len(item.split()) > 2 for item in card.FEELING):
        return False
    if not all(re.fullmatch(r"#[0-9A-Fa-f]{6}", colour) for colour in [card.BACKGROUND, card.WORDS, card.MAIN]):
        return False
    theme = {"primaryColor": card.MAIN, "backgroundColor": card.BACKGROUND, "textColor": card.WORDS}
    return card.make_theme() == theme and card.contrast(card.BACKGROUND, card.WORDS) >= 4.5


def test_ideas():
    """Role AI: name_ideas.py."""
    ideas = name_ideas
    if "TODO" in ideas.RULES or len(ideas.RULES.split()) < 20:
        return False
    if ideas.make_messages("A card.") != [{"role": "system", "content": ideas.RULES}, {"role": "user", "content": "A card."}]:
        return False
    if ideas.read_names(REPLY) != ["Quiz Nest", "Blue Pencil", "Ready Page", "Lumo"] or ideas.read_names("") != []:
        return False
    names = [item["name"].strip().lower() for item in ideas.FINALISTS]
    if len(names) != 3 or len(set(names)) != 3 or any(not 1 <= len(name.split()) <= 3 for name in names):
        return False
    texts = [item[part] for item in ideas.FINALISTS for part in ["why", "doubt"]]
    return "TODO" not in " ".join(texts + [item["name"] for item in ideas.FINALISTS]) and all(len(text.split()) >= 4 for text in texts)


def test_address():
    """Role code: address_rules.py."""
    rules = address_rules
    if [rules.MINIMUM, rules.MAXIMUM] != [6, 63] or len(set(rules.FORBIDDEN)) < 4 or "cenit" not in rules.FORBIDDEN:
        return False
    if any(word != rules.make_address(word) or "-" in word for word in rules.FORBIDDEN):
        return False
    examples = {"Quiz Nest": "quiz-nest", "Été Facile !": "ete-facile", "  Blue -- Pencil ": "blue-pencil", "Page 3": "page-3"}
    if any(rules.make_address(name) != address for name, address in examples.items()):
        return False
    good = ["quiz-nest", "abcdef", "a" * 63, "schoolbag-page"]
    bad = ["nest", "a" * 64, "Quiz Nest", "quiz--nest", "-quiz-nest", "quiz-nest!", "quiz-" + rules.FORBIDDEN[-1], "cenit-quiz"]
    return all(rules.find_problems(item) == [] for item in good) and all(rules.find_problems(item) for item in bad)


def find_name_problems():
    """The name in all the pieces."""
    name = public_page.NAME
    problems = ["the address of " + name + ": " + problem for problem in address_rules.find_problems(address_rules.make_address(name))]
    if name not in [item["name"] for item in name_ideas.FINALISTS] + [identity_card.OLD_NAME]:
        problems.append(name + " is not one of your 3 finalists")
    problems += ["the old name is in " + file + ", line " + str(number) for file, number in find_left()]
    return problems + make_public.find_problems()


def safe(test):
    """A test that crashes says 'not yet'."""
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            return "OK" if test() else "not yet"
    except Exception:
        return "not yet"


if __name__ == "__main__":   # only when we run THIS file
    card, ideas, address = safe(test_card), safe(test_ideas), safe(test_address)
    details = find_name_problems() if [card, ideas, address] == ["OK"] * 3 else ["the 3 pieces in main"]
    lines = ["Test A (the identity card, product):  " + card, "Test B (the ideas, ai):               " + ideas,
             "Test C (the address, code):           " + address, "Test D (the name everywhere):         " + ("not yet" if details else "OK")]
    print("\n".join(lines))
    branch = git("branch", "--show-current")[1]
    problems = ["STOP! " + problem for problem in find_leaks()[0]]
    if git("log", "--all", "--oneline", "--", "history*.json")[1]:
        problems.append("STOP! the history of the app is in a commit. It must stay on your machine")
    if git("status", "--porcelain")[1]:
        problems.append("some changes are not in a commit (look: git status)")
    problems += ["test D: " + detail for detail in details]
    print("\nBranch:", branch)
    print("The name today:", public_page.NAME + ("" if public_page.NAME != identity_card.OLD_NAME else " (you did not change it: it is possible, say why)"))
    print("\n".join("- " + problem for problem in problems) or "No problem found.")
    if any(problem.startswith("STOP") for problem in problems):
        print("No .zip: tell your trainer first.")
    elif input("\nz = make the .zip now, other = stop: ").strip().lower() == "z":
        role = input("Your role (product, ai or code): ").strip().lower()
        report = ["# Our product has a name", "", "- My role: " + (role if role in ["product", "ai", "code"] else "?"),
                  "- Branch: " + branch, "", "```"] + lines + ["", git("log", "--graph", "--oneline", "-20")[1], "```", ""]
        report += ["- " + problem for problem in problems] or ["No problem found."]
        report += ["", "What the person wrote: " + input("The person heard the name one time. What did they write? "),
                   "How they found the app: " + input("Did they find the app? How? "),
                   "What we change first: " + input("The ONE thing you change first: ")]
        (HERE / "repo_report.md").write_text("\n".join(report) + "\n", encoding="utf-8")
        with zipfile.ZipFile(HERE / "my_identity.zip", "w") as folder:
            for name in ["repo_report.md", "my_tools/my_name.md", "my_tools/my_names.md"] + PIECES:
                if (HERE / name).exists():
                    folder.write(HERE / name, name)
        print("Saved: my_identity.zip")
