# ============================================================
# CENIT AI ARCHITECTS - Session 32 - READY FOR THE ROOM (ready to use)
# Free: python day_check.py - The program checks the files. YOU check the room.
# ============================================================

from pathlib import Path

import make_deck
import make_public
import pitch_plan
from check_repo import git
from rehearse import load_tries

REPORT = Path(__file__).resolve().parent / "my_tools" / "my_day.md"   # git ignores this folder
ROOM = ["The deck opens on the computer of the room, not only on mine",
        "The words are easy to read from the last chair",
        "The public demo opens (or the copy, in the codespace)",
        "We pressed B: the plan B is there, and the left arrow comes back",
        "The PDF of the deck is on another machine, or on a USB key",
        "Everybody knows who speaks first, and who types"]


def check_files():
    """What a program can see. Return a list like [("the deck", "OK")]"""
    deck, app = make_deck.find_problems(), make_public.find_problems()
    with_listener = [item for item in load_tries() if item["heard"]]
    return [("the 6 slides", "; ".join(deck) or "OK"),
            ("the public app, in an empty folder", "; ".join(app) or "OK"),
            ("we are on main", "OK" if git("branch", "--show-current")[1] == "main" else "no: git switch main"),
            ("everything is in a commit", "no: look at git status" if git("status", "--porcelain")[1] else "OK"),
            ("the version of today has a tag", "OK" if git("tag", "--list", "demo-day")[1] else "not yet: git tag demo-day"),
            ("a listener heard the pitch", "OK" if with_listener else "no: python rehearse.py")]


if __name__ == "__main__":   # only when we run THIS file
    print("The program looks at the files. It takes some seconds...")
    results = check_files()
    print("\n".join("- " + name + ": " + result for name, result in results))
    print("\nNow YOU look at the room. y = I saw it, n = not yet.")
    room = []
    for item in ROOM:
        answer = ""
        while answer not in ["y", "n"]:
            answer = input("- " + item + " (y/n) ").strip().lower()
        room.append((item, "OK" if answer == "y" else "not yet"))
    missing = [name for name, result in results + room if result != "OK"]
    make_deck.save()
    lines = ["# Ready for the room", ""] + ["- " + name + ": " + result for name, result in results + room]
    lines += ["", "If the internet stops: " + pitch_plan.PLAN_B, "", ""]
    REPORT.write_text("\n".join(lines), encoding="utf-8")
    print("\nLook at this first:\n" + "\n".join("- " + name for name in missing) if missing else "\nReady. Now close the code, and look at the people.")
    print("\nSaved: my_tools/my_day.md, and a new my_tools/my_deck.html")
