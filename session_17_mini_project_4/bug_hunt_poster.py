# CENIT AI ARCHITECTS - Session 17 - BUG HUNT (optional): the poster nobody wanted
# The human said no, but the poster is saved. And the first poster is gone!
# The 3 tests must say OK. Find the 3 bugs, one per test.
# Free: no AI call, no key needed.


def human_says_yes(answer):
    """True only if the human accepts the picture."""
    return answer != ""


def missing_things(must_see, seen):
    """Return the things that we do NOT see in the picture."""
    missing = []
    for thing in must_see:
        if thing in seen:
            missing.append(thing)
    return missing


def file_name(title):
    """Robot Race -> robot_race.png"""
    return "poster.png"


def check(condition):
    return "OK" if condition else "PROBLEM"


print("The human answers: n     -> saved?", human_says_yes("n"))
print("We must see: cat, moon. We see: cat -> missing:", missing_things(["cat", "moon"], ["cat"]))
print("Two posters:", file_name("Robot Race"), "and", file_name("Book Fair"))
print("-----")
print("Test A (the human decides) :", check(human_says_yes("y") and not human_says_yes("n")))
print("Test B (what is missing?)  :", check(missing_things(["cat", "moon"], ["cat"]) == ["moon"]))
print("Test C (one file each)     :", check(
    file_name("Robot Race") == "robot_race.png" and file_name("Book Fair") == "book_fair.png"))
