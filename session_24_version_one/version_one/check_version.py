# ============================================================
# CENIT AI ARCHITECTS - Session 24 - CHECK VERSION 1 (ready to use)
# Free: no AI call. Run it on main, from the repository of your team: python check_version.py
# ============================================================

import zipfile
from pathlib import Path

import ai_part
from check_app import safe, test_ai, test_all, test_page, test_path
from check_readme import all_problems
from check_repo import KEY, git

HERE = Path(__file__).resolve().parent
TAG = "v1.0"
FILES = ["README.md", "docs/screen.png", "start_page.py", "ai_part.py", "app.py"]


def find_problems():
    """Return the list of problems (empty = version 1 is ready)."""
    problems = []
    branch = git("branch", "--show-current")[1]
    if branch != "main":
        problems.append("you are on '" + branch + "': git switch main, then git pull")
    if git("status", "--porcelain")[1]:
        problems.append("some changes are not in a commit (look: git status)")
    git("fetch", "-q", "--tags")
    if git("rev-list", "HEAD..origin/main")[1]:
        problems.append("main is newer on GitHub: git pull")
    if [safe(test) for test in (test_page, test_ai, test_path, test_all)] != ["OK"] * 4:
        problems.append("the app: python check_app.py must say OK 4 times")
    if any(all_problems().values()):
        problems.append("the README: python check_readme.py must say OK 4 times")
    if ai_part.REAL_AI:
        problems.append("REAL_AI is True: put False")
    tagged = git("rev-parse", "-q", "--verify", TAG + "^{commit}")
    if not tagged[0]:
        problems.append("no version yet: git tag -a v1.0 -m \"Version 1\", then git push origin v1.0")
    elif not git("ls-remote", "--tags", "origin", TAG)[1]:
        problems.append("the version is only on your machine: git push origin v1.0")
    elif git("rev-list", TAG + "..HEAD")[1]:
        problems.append("INFO: main changed after v1.0. It is normal after the test: it will be in v1.1")
    if git("grep", "-l", "-i", "-e", KEY + "v")[1] or git("log", "--format=%h", "-S" + KEY + "v")[1]:
        problems.append("STOP! There is a key in the repository. Tell your trainer now.")
    if not (HERE / "my_tools" / "my_review.md").exists():
        problems.append("no review yet: python review_helper.py on the branch of a teammate")
    return problems


if __name__ == "__main__":   # only when we run THIS file
    problems = find_problems()
    text = "\n".join("- " + ("" if problem.startswith("INFO") else "PROBLEM: ") + problem for problem in problems)
    serious = [problem for problem in problems if not problem.startswith("INFO")]
    text += ("\n" if text else "") + ("" if serious else "Version 1 is ready.")
    print(text)
    if any(problem.startswith("STOP") for problem in problems):
        print("No .zip: tell your trainer first.")
    elif input("\nz = make the .zip now, other = stop: ").strip().lower() == "z":
        role = input("Your role (product, ai or code): ").strip().lower()
        report = ["# Version 1", "", "- My role: " + (role if role in ["product", "ai", "code"] else "?"), "",
                  text, "", "```", git("log", "--graph", "--oneline", "--decorate", "-25")[1], "```", "",
                  "Where the reader of the README stopped: " + input("Where did the reader stop first? "),
                  "The sentence we changed: " + input("Which sentence do you change? ")]
        (HERE / "repo_report.md").write_text("\n".join(report) + "\n", encoding="utf-8")
        with zipfile.ZipFile(HERE / "my_version_1.zip", "w") as folder:
            for name in ["repo_report.md", "my_tools/my_review.md"] + FILES:
                if (HERE / name).exists():
                    folder.write(HERE / name, name)
        print("Saved: my_version_1.zip")
