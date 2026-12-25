# CENIT AI ARCHITECTS - Session 30 - BUG HUNT (optional): the wrong ranking
# A team repaired a small problem, and the big one is still there. Their program gave a bad ranking!
# The 3 tests must say OK. Find the 3 bugs, one per test.
# Free: no AI call, no internet. The users are invented.

VISITS = ["alone", "help", "no", "alone", "help"]
PROBLEMS = [{"place": "a colour", "level": 1, "users": 4},
            {"place": "the way back", "level": 3, "users": 3},
            {"place": "a long text", "level": 2, "users": 2}]


def count_alone(visits):
    """How many users did it alone?"""
    return len([end for end in visits if end != "no"])


def score(problem):
    """The level multiplied by the number of users."""
    return problem["level"] + problem["users"]


def rank(problems):
    """The most important problem first."""
    return sorted(problems, key=lambda problem: problem["level"] * problem["users"])


def check(condition):
    return "OK" if condition else "PROBLEM"


print("Alone:", count_alone(VISITS), "of", len(VISITS))
print("The scores:", [score(problem) for problem in PROBLEMS])
print("Repair first:", rank(PROBLEMS)[0]["place"])
print("-----")
print("Test A (alone)       :", check(count_alone(VISITS) == 2))
print("Test B (the score)   :", check([score(problem) for problem in PROBLEMS] == [4, 9, 4]))
print("Test C (the ranking) :", check(rank(PROBLEMS)[0]["place"] == "the way back"))
