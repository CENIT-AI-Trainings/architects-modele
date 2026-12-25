# ============================================================
# CENIT AI ARCHITECTS - Session 30 - WATCH A USER (ready to use)
# Free: python watch_user.py - One person types, the others stay silent. No name, no age, no photo, no recording.
# ============================================================

import json
import time
from pathlib import Path

import user_mission
from privacy_filter import find_personal
from results import ENDS, LEVELS

FOLDER = Path(__file__).resolve().parent / "docs" / "visits"   # one small file for each visit: git keeps it
OPINIONS = ["stupid", "bored", "lazy", "confused", "maybe", "think", "bad", "good", "nice"]


def load_visits(number):
    """The visits of try 1 or try 2."""
    return [json.loads(path.read_text(encoding="utf-8")) for path in sorted(FOLDER.glob("try" + str(number) + "_user*.json"))]


def collect(visits):
    """All the problems. The same place for 2 users = one problem, with 2 users."""
    found = {}
    for visit in visits:
        for place in {problem["place"] for problem in visit["problems"]}:
            level = max(problem["level"] for problem in visit["problems"] if problem["place"] == place)
            item = found.setdefault(place, {"place": place, "level": 0, "users": 0})
            item["level"], item["users"] = max(item["level"], level), item["users"] + 1
    return list(found.values())


def ask_choice(question, choices):
    answer = ""
    while answer not in choices:
        answer = input(question).strip().lower()
    return answer


def ask_text(question):
    """A text without personal data."""
    while found := find_personal(text := input(question).strip()):
        print("Your filter finds", " and ".join(found) + ". Write it again without that.")
    return text


def ask_place(known):
    """The same place must have the same words."""
    for number, place in enumerate(known, 1):
        print("  " + str(number) + " =", place)
    answer = ask_text("Where? (a number of the list, or a new place in 1 to 4 words) ")
    return known[int(answer) - 1] if answer.isdigit() and 1 <= int(answer) <= len(known) else answer or "somewhere"


if __name__ == "__main__":   # only when we run THIS file
    if "TODO" in user_mission.HELLO + user_mission.MISSION:
        print("Not yet: finish user_mission.py.")
        raise SystemExit
    print("SAY THIS:\n" + user_mission.HELLO)
    if ask_choice("The person says yes? (y/n) ", ["y", "n"]) == "n":
        print("Thank them. Nothing is saved.")
        raise SystemExit
    attempt = ask_choice("Try 1 (before the fix) or try 2 (after the fix)? (1/2) ", ["1", "2"])
    who = {"1": "does not know the project", "2": "knows the project already"}[
        ask_choice("1 = this person does not know the project, 2 = a classmate or the trainer plays the user: ", ["1", "2"])]
    print("\nREAD THIS, one time:\n" + user_mission.MISSION + "\nThen say nothing. Do not help, and do not show with your finger.")
    input("Press Enter when they start. ")
    start = time.time()
    input("Press Enter when they finish, or when they stop. ")
    seconds = round(time.time() - start)
    print("Done means:", user_mission.DONE)
    end = ask_choice("alone, help or no? ", list(ENDS))
    known = sorted({problem["place"] for number in [1, 2] for visit in load_visits(number) for problem in visit["problems"]})
    problems = []
    while ask_choice("\nDid something block them, or slow them down? One more problem? (y/n) ", ["y", "n"]) == "y":
        place = ask_place(known)
        fact = ask_text("What did you SEE or HEAR? ")
        if any(word in fact.lower().split() for word in OPINIONS):
            fact = ask_text("Is it a fact, or your opinion? Write only what they did or said: ") or fact
        level = ask_choice("Level: " + ", ".join(str(key) + " = " + text for key, text in LEVELS.items()) + ": ", ["1", "2", "3"])
        problems.append({"place": place, "fact": fact, "level": int(level)})
        known = sorted(set(known + [place]))
    answers = [{"question": question, "answer": ask_text("\nASK: " + question + "\nTheir words: ")} for question in user_mission.QUESTIONS]
    FOLDER.mkdir(parents=True, exist_ok=True)
    number = 1
    while (FOLDER / ("try" + attempt + "_user" + str(number) + ".json")).exists():
        number += 1
    name = "try" + attempt + "_user" + str(number) + ".json"
    visit = {"user": "User " + str(number), "who": who, "seconds": seconds, "end": end, "problems": problems, "answers": answers}
    (FOLDER / name).write_text(json.dumps(visit, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print("\nSay thank you! Saved in docs/visits/" + name)
