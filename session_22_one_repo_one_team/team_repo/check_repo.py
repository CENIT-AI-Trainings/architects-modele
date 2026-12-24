# ============================================================
# CENIT AI ARCHITECTS - CHECK MY BRANCH (ready to use)
# Free: no AI call. Run it from the repository of your team: python check_repo.py
# It says what is missing. Then it can make the .zip file to hand in.
# ============================================================

import subprocess
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
KEY = "sk-" + "or-"
FILES = {"product": ["README.md"], "ai": ["docs/ai_contract.md"],
         "code": ["docs/plan.md", "design/spec.md", "design/team_plan.md", "design/screens.png"]}


def git(*words):
    """Run one git command. Return (it works, the text)."""
    result = subprocess.run(["git", *words], cwd=HERE, capture_output=True, text=True, encoding="utf-8", errors="replace")
    return result.returncode == 0, result.stdout.strip()


def look(name):
    """Return the state of one file of my branch."""
    if not git("ls-files", "--error-unmatch", name)[0]:
        return name + ": not in a commit yet"
    if name.endswith(".md"):
        lines = (HERE / name).read_text(encoding="utf-8", errors="replace").split("\n")
        empty = [line for line in lines if line.startswith("- ") and line.strip().endswith(":")]
        if empty:
            return name + ": " + str(len(empty)) + " line(s) still empty"
    return ""


def find_problems(branch, start):
    """Return the list of problems (empty = no problem found)."""
    problems = []
    if branch not in FILES:
        problems.append("the branch is '" + branch + "'. Use your role: product, ai or code")
    problems += [look(name) for name in FILES.get(branch, []) if look(name)]
    if git("status", "--porcelain")[1]:
        problems.append("some changes are not in a commit (look: git status)")
    messages = git("log", "--no-merges", "--format=%s", start + "..HEAD")[1].split("\n")
    if len([message for message in messages if message]) < 2:
        problems.append("fewer than 2 commits on this branch")
    problems += ["message too short: '" + message + "'" for message in messages if message and len(message.split()) < 3]
    if not git("rev-parse", "@{u}")[0]:
        problems.append("the branch is not on GitHub: git push -u origin " + branch)
    elif git("rev-list", "@{u}..HEAD")[1]:
        problems.append("the last commits are not on GitHub: git push")
    if ".env" not in (HERE / ".gitignore").read_text(encoding="utf-8").split("\n"):
        problems.append(".gitignore does not contain .env")
    if git("grep", "-l", "-i", "-e", KEY)[1] or git("log", "--format=%h", "-S" + KEY, start + "..HEAD")[1]:
        problems.append("STOP! There is a key in the repository. Tell your trainer now.")
    emails = git("log", "--format=%ae", start + "..HEAD")[1].split("\n")
    if any(email and not email.endswith("noreply.github.com") for email in emails):
        problems.append("a personal e-mail is visible in your commits. Tell your trainer.")
    return problems


if __name__ == "__main__":   # only when we run THIS file
    branch = git("branch", "--show-current")[1]
    start = "origin/main" if git("rev-parse", "--verify", "-q", "origin/main")[0] else "main"
    problems = find_problems(branch, start)
    report = ["# My branch: " + branch, "", "Commits:", "", "```", git("log", "--oneline", start + "..HEAD")[1], "```", ""]
    report += ["- PROBLEM: " + problem for problem in problems] or ["No problem found."]
    print("\n".join(report))
    (HERE / "repo_report.md").write_text("\n".join(report) + "\n", encoding="utf-8")
    if any(problem.startswith("STOP") for problem in problems):
        print("No .zip: tell your trainer first.")
    elif input("\nz = make the .zip now, other = stop: ").strip().lower() == "z":
        names = ["repo_report.md", "my_tools/commit_helper.py", "my_tools/my_commits.md"] + FILES.get(branch, [])
        with zipfile.ZipFile(HERE / "my_branch.zip", "w") as folder:
            for name in names:
                if (HERE / name).exists():
                    folder.write(HERE / name, name)
        print("Saved: my_branch.zip")
