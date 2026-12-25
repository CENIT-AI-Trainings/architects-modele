# ============================================================
# CENIT AI ARCHITECTS - Session 31 - CHECK THE PITCH (ready to use, new version)
# Free: it never calls the AI. Run it from the repository of your team: python check_app.py
# Tests A, B, C = one test for each role. Test D = the complete deck, on main.
# ============================================================

import contextlib
import io
import zipfile
from pathlib import Path

import hard_jury
import make_deck
import pitch_plan
import pitch_story
from check_repo import git
from key_inspection import find_leaks
from old_tests import find_broken
from privacy_filter import find_personal
from rehearse import load_tries

HERE = Path(__file__).resolve().parent
PIECES = ["pitch_story.py", "hard_jury.py", "pitch_plan.py", "README.md"]
REPLY = "Here are my questions:\n1. Who is it for?\n- Why you?\nThank you.\n\n3. What is next?"


def test_story():
    """Role product: pitch_story.py."""
    story = pitch_story
    texts = [story.MOMENT, story.PROBLEM, story.SOLUTION, story.VALUE, story.LIMIT, story.NEXT]
    proofs = [item[key] for item in story.PROOFS for key in ["we_say", "proof"]]
    if any("TODO" in text or not text.strip() for text in texts + proofs + list(story.POSITION.values())) or find_personal(" ".join(texts + proofs)):
        return False
    if len(story.MOMENT.split()) < 6 or any(len(text.split()) < 4 for text in texts) or len({item["we_say"] for item in story.PROOFS}) != 2:
        return False
    if len(story.PROOFS) != 2 or any(len(item["proof"].split()) < 4 for item in story.PROOFS):
        return False
    if len(set(story.EMPTY)) < 5 or any(word != word.lower() or len(word.split()) != 1 for word in story.EMPTY):
        return False
    word = story.EMPTY[-1]
    if story.find_empty("A " + word.upper() + ", app!") != [word] or story.find_empty("A small app.") != [] or story.find_empty(" ".join(texts)) != []:
        return False
    parts = {"who": "a cook", "need": "has no time", "kind": "a list", "result": "gives 1 idea", "other": "a book", "different": "it is short"}
    return story.make_position("Zed", parts) == "For a cook who has no time, Zed is a list that gives 1 idea. Unlike a book, it is short."


def test_jury():
    """Role AI: hard_jury.py."""
    jury = hard_jury
    if "TODO" in jury.RULES or len(jury.RULES.split()) < 20 or "?" not in jury.RULES:
        return False
    if jury.make_messages("Go.") != [{"role": "system", "content": jury.RULES}, {"role": "user", "content": "Our pitch:\nGo."}]:
        return False
    if jury.read_questions(REPLY) != ["Who is it for?", "Why you?", "What is next?"] or jury.read_questions("") != []:
        return False
    if jury.find_new_numbers("87% of 4 users, 87 times in 2 weeks", "4 users") != ["87", "2"] or jury.find_new_numbers("no number", "4") != []:
        return False
    if len(jury.ANSWERS) != 3 or len({item["question"] for item in jury.ANSWERS}) != 3:
        return False
    return all("TODO" not in " ".join(item.values()) and item["question"].strip().endswith("?") and len(item["answer"].split()) >= 4
               and len(item["proof"].split()) >= 4 and not find_personal(" ".join(item.values())) for item in jury.ANSWERS)


def test_plan():
    """Role code: pitch_plan.py."""
    plan = pitch_plan
    if list(plan.TIMES) != plan.SLIDES or list(plan.SPEAKERS) != plan.SLIDES or any(seconds < 10 for seconds in plan.TIMES.values()):
        return False
    if sum(plan.TIMES.values()) > plan.MAX_SECONDS or set(plan.SPEAKERS.values()) != {"product", "ai", "code"}:
        return False
    if len(set(plan.DEMO_STEPS)) != 3 or any("TODO" in step or not 1 <= len(step.split()) <= 6 for step in plan.DEMO_STEPS):
        return False
    if "TODO" in plan.PLAN_B or len(plan.PLAN_B.split()) < 6:
        return False
    if plan.total({"a": 10, "b": 25}) != 35 or [plan.say_time(number) for number in [0, 65, 75, 240]] != ["0:00", "1:05", "1:15", "4:00"]:
        return False
    return plan.find_slow({"a": 21, "b": 20, "c": 5}, {"a": 10, "b": 10, "c": 10}) == ["a"] and plan.find_slow({}, {}) == []


def safe(test):
    """A test that crashes says 'not yet'."""
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            return "OK" if test() else "not yet"
    except Exception:
        return "not yet"


if __name__ == "__main__":   # only when we run THIS file
    pieces = [safe(test_story), safe(test_jury), safe(test_plan)]
    ready = pieces == ["OK"] * 3
    deck = make_deck.find_problems() if ready else []
    lines = ["Test A (the story, product):         " + pieces[0], "Test B (the hard jury, ai):          " + pieces[1],
             "Test C (the plan, code):             " + pieces[2], "Test D (the complete deck):          " + ("OK" if ready and not deck else "not yet")]
    print("\n".join(lines))
    tries = load_tries()
    listeners = [item for item in tries if item["heard"]]
    branch = git("branch", "--show-current")[1]
    problems = ["STOP! " + problem for problem in find_leaks()[0]]
    if git("log", "--all", "--oneline", "--", "history*.json")[1]:
        problems.append("STOP! the history of the app is in a commit. It must stay on your machine")
    if git("status", "--porcelain")[1]:
        problems.append("some changes are not in a commit (look: git status)")
    problems += ["test D: " + problem for problem in deck] + ["the app is broken: " + problem for problem in find_broken()]
    if ready and not listeners:
        problems.append("no " + ("listener" if tries else "rehearsal") + " yet: python rehearse.py")
    print("\nBranch:", branch, "\nRehearsals:", len(tries), "- with a listener:", len(listeners))
    print("\n".join("- " + problem for problem in problems) or "No problem found.")
    if any(problem.startswith("STOP") for problem in problems):
        print("No .zip: tell your trainer first.")
    elif input("\nz = make the .zip now, other = stop: ").strip().lower() == "z":
        if ready:
            make_deck.save()   # the deck of the .zip is always the last version
        role = input("Your role (product, ai or code): ").strip().lower()
        report = ["# Our pitch", "", "- My role: " + (role if role in ["product", "ai", "code"] else "?"), "- Branch: " + branch,
                  "- Rehearsals: " + str(len(tries)) + ", with a listener: " + str(len(listeners)), "", "```"] + lines
        report += ["", git("log", "--graph", "--oneline", "-20")[1], "```", ""] + (["- " + problem for problem in problems] or ["No problem found."])
        report += ["", "The listener: " + input("What did the listener NOT understand, or say differently? "),
                   "My words: " + input("One sentence of the pitch that you changed: before, and after: "),
                   "The question I fear: " + input("The hardest question for you, and your answer: ")]
        (HERE / "repo_report.md").write_text("\n".join(report) + "\n", encoding="utf-8")
        kept = ["docs/rehearsals/" + path.name for path in sorted((HERE / "docs" / "rehearsals").glob("try*.json"))]
        with zipfile.ZipFile(HERE / "my_pitch.zip", "w") as folder:
            for name in ["repo_report.md", "my_tools/my_deck.html", "my_tools/my_talk.md", "my_tools/my_jury.md"] + PIECES + kept:
                if (HERE / name).exists():
                    folder.write(HERE / name, name)
        print("Saved: my_pitch.zip")
