# ============================================================
# CENIT AI ARCHITECTS - Session 22 - THE COMMIT HELPER
# It refuses a vague message, it stops a secret, and it asks: why?
# Tests A to C are free: they never call the AI.
# ============================================================

import os
import subprocess
from pathlib import Path

from team_tools import add_to_file, ask_ai, human_ai

HERE = Path(__file__).resolve().parent
SECRETS = ["sk-or-", "password =", "api_key ="]   # a line with one of these must never go in a commit
MAX_LETTERS = 72                                  # one line of the history
SAVED = "Change the text of the page"             # a saved example, in the style of an AI

# STEP 1 - TODO: at least 5 words that say nothing in a message, in small letters
VAGUE = ["update"]


def message_problems(message, vague):
    """Check the message of a commit. Return a list of problems (empty = no problem)."""
    problems = []
    words = message.lower().split()
    # STEP 2 - TODO:
    #   fewer than 3 words                       -> add "too short"
    #   more letters than MAX_LETTERS            -> add "too long"
    #   ALL the words are in the list vague      -> add "vague"     (help: all(word in vague for word in words))

    return problems


def find_secrets(text):
    """Return the NUMBERS of the lines that contain a secret. The first line is number 1."""
    numbers = []
    # STEP 3 - TODO: for number, line in enumerate(text.split("\n"), start=1):
    #   for each secret in SECRETS:
    #       if the secret is in line.lower() and number is not already in numbers -> add the number
    #   Return the number, never the line: we do not print a secret!

    return numbers


def full_message(what, why):
    """Return the complete message: what we changed, one empty line, then the reason."""
    # STEP 4 - TODO: return what + an empty line + "Why: " + why
    #   help: "\n" starts a new line. If why is empty, return only what.
    return ""


def git(repo, *words, text=None):
    """Ready to use. Run one git command. Return (it works, the text)."""
    result = subprocess.run(["git", *words], cwd=repo, input=text, capture_output=True, text=True, encoding="utf-8",
                            errors="replace")
    return result.returncode == 0, (result.stdout or result.stderr).strip()


def find_repo():
    """Ready to use. In the session folder: the training repository. In my_tools: the repository of the team."""
    if HERE.name == "my_tools":
        return HERE.parent
    training = [folder for folder in [Path.home() / "git_training"]
                + [Path.home() / ("git_training_" + str(number)) for number in range(2, 30)] if folder.exists()]
    return training[-1] if training else None


def ready_to_commit(repo):
    """Ready to use. Return the staged changes, or None if we must stop."""
    if repo is None or not (repo / ".git").exists():
        print("No repository. Run git_training.py first.")
        return None
    print("\nRepository:", repo.name, "| branch:", git(repo, "branch", "--show-current")[1])
    if git(repo, "remote")[1] and git(repo, "branch", "--show-current")[1] in ["main", "master"]:
        print("STOP: you are on main. Create your branch first: git switch -c your-role")
        return None
    if git(repo, "remote")[1] and not git(repo, "config", "user.email")[1].endswith("noreply.github.com"):
        print("STOP: your personal e-mail would be visible in the history. Ask your trainer for the noreply address.")
        return None
    changes = git(repo, "diff", "--staged")[1]
    if not changes:
        print("Nothing is ready. Change a file, then: git add name_of_the_file")
        return None
    added = "\n".join(line[1:] for line in changes.split("\n") if line.startswith("+") and not line.startswith("+++"))
    if find_secrets(added):
        print("STOP: a secret in the added line(s) number", find_secrets(added))
        print("Remove it from the file, then git add again. Nothing was sent to the AI.")
        return None
    return changes


def check(condition):
    return "OK" if condition else "not yet"


if __name__ == "__main__":   # only when we run THIS file
    vague = ["update", "stuff"]
    fake = "title\nkey = SK-OR-FAKE\nhello\npassword = 1234 sk-or-FAKE"
    print("Test A (the message)   :", check(
        message_problems("Add the warning on the result page", vague) == []
        and message_problems("Update stuff", vague) == ["too short", "vague"]
        and message_problems("Update the title", vague) == [] and message_problems("Fix it", vague) == ["too short"]
        and message_problems("Explain " + "very " * 20, vague) == ["too long"]))
    print("Test B (the secrets)   :", check(find_secrets(fake) == [2, 4] and find_secrets("a key to success") == []))
    print("Test C (what and why)  :", check(
        full_message("Add a warning", "users trust the AI too much") == "Add a warning\n\nWhy: users trust the AI too much"
        and full_message("Add a warning", "") == "Add a warning"))

    ready = len(VAGUE) >= 5 and find_secrets(fake) == [2, 4] and full_message("a", "b") == "a\n\nWhy: b"
    if not ready:
        print("My helper              : not yet. Finish the 4 steps.")
    else:
        os.chdir(HERE)   # calls.txt and my_commits.md stay next to this program
        repo = find_repo()
        changes = ready_to_commit(repo)
        if changes:
            print("\n" + changes[:1500] + "\n")
            choice = input("1 = the AI proposes a message (1 call), h = a classmate, s = a saved example, "
                           "Enter = I write it: ").strip().lower()
            question = ("Here are the changes in a project:\n" + changes[:3000]
                        + "\nWrite the message of the commit: one line, 72 letters maximum, no quotes. Start with a verb.")
            proposal = {"1": ask_ai, "h": human_ai}.get(choice, lambda text: SAVED if choice == "s" else "")(question)
            proposal = (proposal or "").strip().split("\n")[0].strip("\"'` ")
            if proposal:
                print("Proposal:", proposal)
            what = input("What did you change? (Enter = keep the proposal) ").strip() or proposal
            why = input("Why? (the AI does not know it, you do) ").strip()
            problems = message_problems(what, VAGUE) + ([] if why else ["no reason"])
            if problems:
                print("No commit:", ", ".join(problems) + ". Run again.")
            elif input("\n" + full_message(what, why) + "\n\nc = commit now, other = stop: ").strip().lower() == "c":
                done, answer = git(repo, "commit", "-F", "-", text=full_message(what, why))
                print(answer)
                if done:
                    add_to_file("my_commits.md", ["## " + what, "", "- Proposal: " + (proposal or "none"), "- Why: " + why])
