# ============================================================
# CENIT AI ARCHITECTS - Session 32 - CHECK THE LAST DAY (ready to use, new version)
# Free: it never calls the AI. Run it from the repository of your team: python check_app.py
# Tests A, B, C = one portfolio for each role. Test D = the deck and the app still work.
# ============================================================

import make_deck
import make_portfolio
from check_repo import git
from key_inspection import find_leaks
from old_tests import find_broken


def read_portfolio(role):
    """The problems of this page. A page that crashes is not finished."""
    try:
        return make_portfolio.find_problems(make_portfolio.load_page(role))
    except Exception as error:
        return ["the file does not work: " + type(error).__name__]


if __name__ == "__main__":   # only when we run THIS file
    pages = {role: read_portfolio(role) for role in make_portfolio.ROLES}
    old = make_deck.find_problems() + ["the app is broken: " + problem for problem in find_broken()]
    for letter, (role, found) in zip("ABC", pages.items()):
        print(("Test " + letter + " (the portfolio, " + role + "):").ljust(37) + ("not yet" if found else "OK"))
    print("Test D (the deck and the app):".ljust(37) + ("not yet" if old else "OK"))
    problems = ["STOP! " + problem for problem in find_leaks()[0]]
    if git("log", "--all", "--oneline", "--", "history*.json")[1]:
        problems.append("STOP! the history of the app is in a commit. It must stay on your machine")
    if git("status", "--porcelain")[1]:
        problems.append("some changes are not in a commit (look: git status)")
    problems += ["test D: " + problem for problem in old]
    print("\nBranch:", git("branch", "--show-current")[1])
    print("\n".join("- " + problem for problem in problems) or "No problem found.")
    print("\nOnly YOUR test counts for you. What is missing? python make_portfolio.py says it.")
