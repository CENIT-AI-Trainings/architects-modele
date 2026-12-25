# ============================================================
# CENIT AI ARCHITECTS - Session 30 - CHECK THE CRASH TEST (ready to use, new version)
# Free: it never calls the AI. Run it from the repository of your team: python check_app.py
# Tests A, B, C = one test for each role. Test D = everything still works, after your fixes.
# ============================================================

import contextlib
import io
import zipfile
from pathlib import Path

import fake_user
import results
import user_mission
from check_repo import git
from key_inspection import find_leaks
from old_tests import find_broken
from privacy_filter import find_personal
from watch_user import load_visits

HERE = Path(__file__).resolve().parent
PIECES = ["user_mission.py", "fake_user.py", "results.py", "README.md"]
REPLY = "Here are 3 problems:\n1. The first page | I do not know what to do.\n- The reply | It is long.\n| no place\nThe end |\nBye"


def test_mission():
    """Role product: user_mission.py."""
    mission = user_mission
    texts = [mission.HELLO, mission.MISSION, mission.DONE] + mission.QUESTIONS
    if any("TODO" in text or not text.strip() for text in texts) or find_personal(" ".join(texts)):
        return False
    if "stop" not in mission.HELLO.lower() or len(mission.HELLO.split()) < 8 or len(mission.DONE.split()) < 4:
        return False
    if len(mission.MISSION.split()) < 8 or any(word in mission.MISSION.lower() for word in ["click", "button", "menu", "press"]):
        return False
    if len(set(mission.PRAISE)) < 5 or any(word != word.lower() or len(word.split()) != 1 for word in mission.PRAISE):
        return False
    word = mission.PRAISE[-1]
    if (mission.find_traps("Did it work?") != ["yes or no question"] or mission.find_traps("What was " + word + "?") != ["it pushes the user"]
            or len(mission.find_traps("Was it " + word + "?")) != 2 or mission.find_traps("What did you do first?") != []):
        return False
    return len(set(mission.QUESTIONS)) == 3 and all(text.strip().endswith("?") and mission.find_traps(text) == [] for text in mission.QUESTIONS)


def test_fake_user():
    """Role AI: fake_user.py."""
    fake = fake_user
    if "TODO" in fake.RULES or len(fake.RULES.split()) < 20 or "|" not in fake.RULES:
        return False
    wanted = [{"role": "system", "content": fake.RULES}, {"role": "user", "content": "Mission: Go.\nThe page:\nHello"}]
    if fake.make_messages("Go.", "Hello") != wanted or fake.read_problems("") != []:
        return False
    if fake.read_problems(REPLY) != [{"place": "The first page", "problem": "I do not know what to do."}, {"place": "The reply", "problem": "It is long."}]:
        return False
    if len(fake.SORTED) != 3 or len({item["idea"] for item in fake.SORTED}) != 3:
        return False
    return all(item["in_app"] in ["yes", "no"] and "TODO" not in item["idea"] + item["proof"] and len(item["idea"].split()) >= 3
               and len(item["proof"].split()) >= 4 for item in fake.SORTED)


def test_results():
    """Role code: results.py."""
    code = results
    small, slow, stop = {"place": "a", "level": 1, "users": 3}, {"place": "b", "level": 2, "users": 2}, {"place": "c", "level": 3, "users": 2}
    problems = [small, slow, stop]
    if code.LIMIT not in [1, 2] or [code.score(item) for item in problems] != [3, 4, 6]:
        return False
    if code.count_alone([{"end": "alone"}, {"end": "help"}, {"end": "no"}, {"end": "alone"}]) != 2 or code.count_alone([]) != 0:
        return False
    ordered = [stop, slow, small]
    now, later = code.choose(problems)
    return (code.rank(problems) == ordered and problems == [small, slow, stop]
            and [list(now), list(later)] == [ordered[:code.LIMIT], ordered[code.LIMIT:]] and [list(part) for part in code.choose([])] == [[], []])


def safe(test):
    """A test that crashes says 'not yet'."""
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            return "OK" if test() else "not yet"
    except Exception:
        return "not yet"


if __name__ == "__main__":   # only when we run THIS file
    mission, fake, code = safe(test_mission), safe(test_fake_user), safe(test_results)
    broken = find_broken()
    lines = ["Test A (the mission, product):       " + mission, "Test B (the fake user, ai):          " + fake,
             "Test C (the results, code):          " + code, "Test D (everything still works):     " + ("not yet" if broken else "OK")]
    print("\n".join(lines))
    first, second = load_visits(1), load_visits(2)
    branch = git("branch", "--show-current")[1]
    problems = ["STOP! " + problem for problem in find_leaks()[0]]
    if git("log", "--all", "--oneline", "--", "history*.json")[1]:
        problems.append("STOP! the history of the app is in a commit. It must stay on your machine")
    if git("status", "--porcelain")[1]:
        problems.append("some changes are not in a commit (look: git status)")
    problems += ["test D: " + problem for problem in broken]
    if [mission, fake, code] == ["OK"] * 3 and not (first and second):
        problems.append("no " + ("second try" if first else "user") + " yet: python watch_user.py")
    print("\nBranch:", branch, "\nVisits: try 1 =", len(first), ", try 2 =", len(second))
    print("\n".join("- " + problem for problem in problems) or "No problem found.")
    if any(problem.startswith("STOP") for problem in problems):
        print("No .zip: tell your trainer first.")
    elif input("\nz = make the .zip now, other = stop: ").strip().lower() == "z":
        role = input("Your role (product, ai or code): ").strip().lower()
        report = ["# Our crash test", "", "- My role: " + (role if role in ["product", "ai", "code"] else "?"), "- Branch: " + branch,
                  "- Visits: try 1 = " + str(len(first)) + ", try 2 = " + str(len(second)), "", "```"] + lines
        report += ["", git("log", "--graph", "--oneline", "-20")[1], "```", ""] + (["- " + problem for problem in problems] or ["No problem found."])
        report += ["", "What surprised me: " + input("One thing a user did, and that surprised you: "),
                   "Said and did: " + input("Did a user say one thing and do another? What? "),
                   "Later: " + input("One problem you did NOT fix, and why: ")]
        (HERE / "repo_report.md").write_text("\n".join(report) + "\n", encoding="utf-8")
        visits = ["docs/visits/" + path.name for path in sorted((HERE / "docs" / "visits").glob("try*_user*.json"))]
        with zipfile.ZipFile(HERE / "my_crash_test.zip", "w") as folder:
            for name in ["repo_report.md", "my_tools/my_test_report.md", "my_tools/my_fake_user.md"] + PIECES + visits:
                if (HERE / name).exists():
                    folder.write(HERE / name, name)
        print("Saved: my_crash_test.zip")
