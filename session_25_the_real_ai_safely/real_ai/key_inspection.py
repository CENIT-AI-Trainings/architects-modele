# ============================================================
# CENIT AI ARCHITECTS - Session 25 - THE KEY INSPECTION (ready to use)
# Free: no AI call. It looks for a key in the files and in ALL the history: python key_inspection.py
# It never prints a key. It cannot read pictures: for that, use your eyes.
# ============================================================

import os
import re
from pathlib import Path

from check_repo import git

HERE = Path(__file__).resolve().parent
SECRET = os.environ.get("AI_API_KEY", "").strip()
PATTERNS = [r"sk-or-v\d+-\w{4,}", r"sk-or-cenit-[\w-]{10,}", r"Bearer [\w-]{20,}", r"(?i)(api_?key|token|password)\s*=\s*[\"'][\w-]{16,}[\"']"]
PICTURES = (".png", ".jpg", ".jpeg", ".gif", ".webp")
SKIP = {".git", ".venv", "__pycache__"}


def has_secret(text):
    """True if the text contains a key."""
    return (len(SECRET) > 8 and SECRET in text) or any(re.search(pattern, text) for pattern in PATTERNS)


def inspect_files():
    """Return the files of this folder that contain a key, and the pictures."""
    found, pictures = [], []
    for path in HERE.rglob("*"):
        if not path.is_file() or SKIP & set(path.relative_to(HERE).parts):
            continue
        name = path.relative_to(HERE).as_posix()
        if name.lower().endswith(PICTURES):
            pictures.append(name)
        elif has_secret(path.read_text(encoding="utf-8", errors="ignore")):
            found.append(name)
    return found, pictures


def inspect_history():
    """Return the commits of all the branches that add or remove a key."""
    history = git("log", "--all", "-p", "--format=@@COMMIT %h")[1]
    return [part.split()[0] for part in re.split(r"(?m)^@@COMMIT ", history)[1:] if has_secret(part)]


def find_leaks():
    """Return the list of problems, without any key."""
    files, pictures = inspect_files()
    problems = ["a key is in the file " + name for name in files]
    problems += ["a key is in the history, commit " + commit for commit in inspect_history()]
    return problems, pictures


if __name__ == "__main__":   # only when we run THIS file
    problems, pictures = find_leaks()
    ignore = (HERE / ".gitignore").read_text(encoding="utf-8").split("\n")
    print("Files and history:", "STOP!" if problems else "no key found")
    for problem in problems:
        print("   -", problem)
    if problems:
        print("Do not push. Tell your trainer now. Deleting the line is not enough: the key must be replaced.")
    print(".env is ignored by git:", "yes" if ".env" in ignore else "NO: add a line .env in .gitignore")
    print("Pictures to look at with your eyes:", ", ".join(pictures) or "none")
    print("A program can miss a key that is written in another form. Look too!")
