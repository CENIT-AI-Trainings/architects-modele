# ============================================================
# CENIT AI ARCHITECTS - Session 31 - THE REHEARSAL (ready to use)
# Free: python rehearse.py - One person types, the team speaks. No name, no recording, no video.
# ============================================================

import json
import time
from pathlib import Path

import pitch_plan
from privacy_filter import find_personal

FOLDER = Path(__file__).resolve().parent / "docs" / "rehearsals"   # one small file for each try: git keeps it
HEARD = {"problem": "What is the problem?", "solution": "What does the app do?", "value": "What is different after?"}


def load_tries():
    """All the rehearsals, in order."""
    paths = sorted(FOLDER.glob("try*.json"), key=lambda path: int(path.stem[3:]) if path.stem[3:].isdigit() else 0)
    return [json.loads(path.read_text(encoding="utf-8")) for path in paths]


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


if __name__ == "__main__":   # only when we run THIS file
    plan = pitch_plan
    if not plan.say_time(0) or plan.total(plan.TIMES) == 0:
        print("Not yet: finish pitch_plan.py.")
        raise SystemExit
    who = ask_choice("1 = we are alone, 2 = a person who does not know the project listens, 3 = a classmate or the trainer listens: ", ["1", "2", "3"])
    input("The deck is open on slide 1. Press Enter when you start to speak. ")
    real = {}
    for slide in plan.SLIDES:
        start = time.time()
        input("  " + slide + " (" + plan.SPEAKERS[slide] + "). Press Enter at the END of this slide. ")
        real[slide] = round(time.time() - start)
    slow = plan.find_slow(real, plan.TIMES)
    print("\nThe total:", plan.say_time(plan.total(real)), "of", plan.say_time(plan.MAX_SECONDS))
    for slide in plan.SLIDES:
        print("- " + slide + ":", plan.say_time(real[slide]), "(plan: " + plan.say_time(plan.TIMES[slide]) + ")" + (" <- too long" if slide in slow else ""))
    heard = {}
    if who != "1":
        print("\nClose the deck. Ask the listener. The team says nothing, and does not help.")
        for part, question in HEARD.items():
            words = ask_text("ASK: " + question + "\nTheir words: ")
            heard[part] = {"words": words, "good": ask_choice("Is it what you wanted to say? (y/n) ", ["y", "n"]) == "y"}
    change = ask_text("\nThe ONE thing that you change now: ")
    FOLDER.mkdir(parents=True, exist_ok=True)
    number = 1
    while (FOLDER / ("try" + str(number) + ".json")).exists():
        number += 1
    kind = {"1": "the team alone", "2": "a listener who does not know the project", "3": "a classmate or the trainer"}[who]
    (FOLDER / ("try" + str(number) + ".json")).write_text(
        json.dumps({"listener": kind, "seconds": real, "slow": slow, "heard": heard, "change": change}, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print("\nSaved in docs/rehearsals/try" + str(number) + ".json")
    if heard:
        print("The listener understood", len([1 for item in heard.values() if item["good"]]), "of 3. Not understood? We change our words, not the listener.")
