# ============================================================
# CENIT AI ARCHITECTS - Session 22 - TRAIN WITH GIT (ready to use)
# This program makes a small repository only for you. You cannot break anything important.
# You write the git commands in the terminal. Then you run this program again: it checks your missions.
# Free: no AI call, no internet needed.
# ============================================================

import subprocess
import sys
from pathlib import Path

HOME = Path.home()
PAGE = "coach.md"
BRANCH = "better-title"
WARNING = "The AI can make mistakes."
LINES = ["# Revision Coach", "Paste your lesson here.", WARNING]
MARKS = ("<<<<<<<", "=======", ">>>>>>>")


def git(folder, *words):
    """Run one git command in a folder. Return (it works, the text)."""
    try:
        result = subprocess.run(["git", *words], cwd=folder, capture_output=True, text=True, encoding="utf-8")
    except FileNotFoundError:
        raise SystemExit("Git is not installed on this machine. Tell your trainer.")
    return result.returncode == 0, result.stdout.strip()


def folders():
    """The training folders that exist already: git_training, git_training_2..."""
    names = [HOME / "git_training"] + [HOME / ("git_training_" + str(number)) for number in range(2, 30)]
    return [name for name in names if name.exists()], [name for name in names if not name.exists()][0]


def save(folder, lines, message, author):
    """Write the page and make one commit."""
    (folder / PAGE).write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    git(folder, "add", PAGE)
    git(folder, "-c", "user.name=" + author, "commit", "-q", "-m", message)


def create(folder):
    """A small project with 4 commits. One of them broke something..."""
    folder.mkdir()
    git(folder, "init", "-q")
    git(folder, "symbolic-ref", "HEAD", "refs/heads/main")
    for name, value in [("user.name", "Architect"), ("user.email", "architect@example.com"), ("core.pager", "cat"),
                        ("core.autocrlf", "false"), ("commit.gpgsign", "false"), ("core.editor", "true")]:
        git(folder, "config", name, value)
    save(folder, LINES, "Create the page of the coach", "Teammate")
    save(folder, LINES[:2] + ["You get 3 questions."] + LINES[2:], "Say how many questions the user gets", "Teammate")
    save(folder, LINES[:2] + ["You get 3 questions."], "update", "Teammate")
    save(folder, LINES[:2] + ["You get 3 questions.", "Good luck!"], "Add a friendly last line", "Teammate")
    git(folder, "tag", "start")


def page(folder, place):
    """The page in a branch or a commit."""
    return git(folder, "show", place + ":" + PAGE)[1]


def my_commits(folder, place):
    """The commits made after the start: (id, author, message)."""
    text = git(folder, "log", "--no-merges", "--format=%H|%an|%s", "start.." + place)[1]
    return [line.split("|", 2) for line in text.split("\n") if line]


def mission_1(folder):
    """Find the commit that removed the warning."""
    answer = folder / ".git" / "answer_1"
    good = git(folder, "log", "-1", "--format=%H", "-S" + WARNING, "start")[1]
    if answer.exists():
        return True, ""
    print("\nMission 1: one commit removed the line '" + WARNING + "'. Which one?")
    print("   git log --oneline        (the list of commits)")
    print("   git show <id>            (what one commit changed: a red line with - was removed)")
    text = input("The id of the commit (Enter = later): ").strip().lower()
    if len(text) >= 4 and good.startswith(text):
        answer.write_text(good)
        print("Yes! Its message is only 'update'. It does not help anybody.")
        return True, ""
    return False, "Find the id with git log and git show." if not text else "Not this one. Look for the line with - in git show."


def mission_2(folder):
    """Put the warning back on main, with a clear message."""
    mine = [message for _, author, message in my_commits(folder, "main") if author != "Teammate"]
    if WARNING.lower() not in page(folder, "main").lower():
        return False, ("On main: write the line '" + WARNING + "' again in " + PAGE + ", then:\n"
                       "   git add " + PAGE + '\n   git commit -m "What you changed"')
    if not any(len(message.split()) >= 3 for message in mine):
        return False, 'Your message is too short. Repair the last message: git commit --amend -m "A clear message"'
    return True, ""


def mission_3(folder):
    """A new title, on a branch."""
    if not git(folder, "rev-parse", "--verify", "-q", "refs/heads/" + BRANCH)[0]:
        return False, "Create your branch: git switch -c " + BRANCH
    if page(folder, BRANCH).split("\n")[0].strip() in ["", LINES[0]]:
        return False, ("On the branch " + BRANCH + ": change the title (line 1) of " + PAGE
                       + ", then git add and git commit.")
    if not (folder / ".git" / "teammate").exists():
        if git(folder, "status", "--porcelain")[1]:
            return False, "Some changes are not in a commit. Do git add and git commit first."
        now = git(folder, "branch", "--show-current")[1]
        git(folder, "switch", "-q", "main")
        lines = page(folder, "main").split("\n")
        save(folder, ["# Exam Coach"] + lines[1:], "Change the title to Exam Coach", "Teammate")
        git(folder, "switch", "-q", now or BRANCH)
        (folder / ".git" / "teammate").write_text("done")
        print("\n(Surprise: during this time, a teammate changed the same title on main!)")
    return True, ""


def mission_4(folder):
    """Bring the branch into main, and repair the conflict."""
    text = (folder / PAGE).read_text(encoding="utf-8", errors="replace") if (folder / PAGE).exists() else ""
    if (folder / ".git" / "MERGE_HEAD").exists():
        if any(line.startswith(MARKS) for line in text.split("\n")):
            return False, ("A conflict! Open " + PAGE + ". Git shows the two titles. Keep ONE title, and delete the 3 lines\n"
                           "   that start with <<<<<<<, ======= and >>>>>>>. Save the file.")
        return False, 'The page is clean. Finish: git add ' + PAGE + ', then git commit -m "Choose one title"'
    if not git(folder, "merge-base", "--is-ancestor", BRANCH, "main")[0]:
        return False, "Bring your work into main: git switch main, then git merge " + BRANCH
    if any(line.startswith(MARKS) for line in page(folder, "main").split("\n")):
        return False, "The marks of the conflict are still in the commit. Clean " + PAGE + ", then git add and git commit."
    if WARNING.lower() not in page(folder, "main").lower():
        return False, "You lost the line '" + WARNING + "' in the repair. Put it back, then git add and git commit."
    return True, ""


def report(folder):
    """Write my_training.md in this folder."""
    history = git(folder, "log", "--graph", "--oneline", "main")[1]
    Path("my_training.md").write_text("# My Git training\n\n4 missions out of 4.\n\n```\n" + history + "\n```\n",
                                      encoding="utf-8")
    print("Written in my_training.md:\n\n" + history)


if __name__ == "__main__":   # only when we run THIS file
    existing, next_name = folders()
    if not existing or "new" in sys.argv:
        create(next_name)
        existing.append(next_name)
        print("Your training repository is ready.")
    folder = existing[-1]
    print("Folder:", folder)
    print('Open a second terminal, and write:  cd "' + str(folder) + '"')
    print('To open the page:                   code "' + str(folder / PAGE) + '"')
    missions = [("1 the detective", mission_1), ("2 the clear commit", mission_2),
                ("3 the branch", mission_3), ("4 the conflict", mission_4)]
    for name, mission in missions:
        done, advice = mission(folder)
        print("Mission", name.ljust(19), "OK" if done else "not yet")
        if not done:
            print("\n->", advice, "\n\nThen run this program again.")
            break
    else:
        report(folder)
