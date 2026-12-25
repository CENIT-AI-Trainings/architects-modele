# ============================================================
# CENIT AI ARCHITECTS - Session 29 - WHERE IS THE OLD NAME? (ready to use)
# Free: python find_old_name.py - It looks for OLD_NAME (identity_card.py) in the files of your repository.
# ============================================================

import re
from pathlib import Path

import identity_card
import public_page
from check_repo import git

HERE = Path(__file__).resolve().parent
VISIBLE = ["public_page.py", "public_examples.py", "start_page.py", "history_page.py", "consent_page.py",
           "messages.py", "ai_rules.py", "memory_rules.py", "README.md"]   # a user can see these words
SKIP = ["identity_card.py", "name_ideas.py"]   # here, the old name is normal


def find_places(old):
    """Return the places where the old name is: (file, number of the line)."""
    words = [re.escape(word) for word in old.split()]
    pattern = re.compile(r"[\s_-]*".join(words), re.IGNORECASE)   # Quiz Nest, quiz-nest, QuizNest...
    places = []
    for name in git("ls-files", "*.py", "*.md", "*.txt")[1].split("\n"):
        if name and name not in SKIP and (HERE / name).exists():
            for number, line in enumerate((HERE / name).read_text(encoding="utf-8", errors="ignore").split("\n"), 1):
                if pattern.search(line):
                    places.append((name, number))
    return places


def find_left():
    """The places that a user can see. Empty if the name did not change."""
    if public_page.NAME == identity_card.OLD_NAME:
        return []
    return [place for place in find_places(identity_card.OLD_NAME) if place[0] in VISIBLE]


if __name__ == "__main__":   # only when we run THIS file
    old = identity_card.OLD_NAME
    if "TODO" in old:
        print("Not yet: write OLD_NAME in identity_card.py.")
        raise SystemExit
    print("The old name:", old, "\nThe name on the public page:", public_page.NAME)
    places = find_places(old)
    visible = [place for place in places if place[0] in VISIBLE]
    print("\nA user can see it here. Change it:" if visible else "\nA user does not see the old name.")
    print("\n".join("- " + name + ", line " + str(number) for name, number in visible))
    others = sorted({name for name, _ in places} - set(VISIBLE))
    print("In your older documents (you can keep it: it is your history):", ", ".join(others) or "nothing")
    print("A picture can also show the old name: look at docs/ and design/ with your eyes.")
