# ============================================================
# CENIT AI ARCHITECTS - Session 30 - THE TEST REPORT (ready to use)
# Free: python test_report.py - Before the fix: what do we repair? After the second try: is it better?
# ============================================================

from pathlib import Path

import results
from watch_user import collect, load_visits

REPORT = Path(__file__).resolve().parent / "my_tools" / "my_test_report.md"   # git ignores this folder


def show_try(number, visits):
    """The facts of one try."""
    lines = ["## Try " + str(number) + ": " + str(len(visits)) + " user(s), " + str(results.count_alone(visits)) + " did it alone", ""]
    lines += ["- " + visit["user"] + " (" + visit["who"] + "): " + results.ENDS[visit["end"]] + ", " + str(visit["seconds"]) + " seconds"
              for visit in visits]
    return lines


def show_problem(problem):
    return (problem["place"] + " (level " + str(problem["level"]) + " x " + str(problem["users"]) + " user(s) = "
            + str(results.score(problem)) + ")")


if __name__ == "__main__":   # only when we run THIS file
    first, second = load_visits(1), load_visits(2)
    if not first or results.LIMIT == 0:
        print("Not yet: " + ("finish results.py." if first else "no visit. Run python watch_user.py with a user."))
        raise SystemExit
    now, later = results.choose(collect(first))
    lines = ["# Our crash test", ""] + show_try(1, first) + ["", "We fix now:"] + ["- " + show_problem(item) for item in now]
    lines += ["", "Later:"] + (["- " + show_problem(item) for item in later] or ["- nothing"])
    print("\n".join(lines))
    for item in now:
        lines += ["", "**" + item["place"] + "**, what we changed: " + (input("\n" + item["place"] + ": what " + ("did" if second else "do") + " you change? ").strip() or "nothing yet")]
    if second:
        block = [""] + show_try(2, second) + [""]
        places = {item["place"]: item for item in collect(second)}
        block += ["- " + item["place"] + ": " + ("SEEN AGAIN" if item["place"] in places else "not seen again") for item in now]
        block += ["- NEW: " + show_problem(item) for place, item in places.items() if place not in [old["place"] for old in now + later]]
        print("\n".join(block))
        decision = ""
        while decision not in ["y", "n"]:
            decision = input("\nIs it ready for the jury? (y/n) ").strip().lower()
        lines += block + ["", "**" + ("READY" if decision == "y" else "NOT YET") + "**, because: " + (input("The proof: ").strip() or "no proof")]
    lines += ["", str(len(first) + len(second)) + " visit(s) show some problems. They do not prove that everything works.", ""]
    REPORT.parent.mkdir(exist_ok=True)
    REPORT.write_text("\n".join(lines), encoding="utf-8")
    print("\nSaved in my_tools/my_test_report.md" + ("" if second else ". Fix, then watch a NEW user: try 2."))
