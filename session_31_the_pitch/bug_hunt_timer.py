# CENIT AI ARCHITECTS - Session 31 - BUG HUNT (optional): the wrong timer
# A team believed its timer, and the jury stopped them before the end!
# The 3 tests must say OK. Find the 3 bugs, one per test.
# Free: no AI call, no internet. The times are invented.

PLANNED = {"title": 15, "problem": 45, "solution": 30, "demo": 60, "value": 50, "next": 40}
REAL = {"title": 20, "problem": 50, "solution": 28, "demo": 125, "value": 48, "next": 41}


def total(times):
    """The seconds of all the slides."""
    return max(times.values())


def say_time(seconds):
    """65 seconds gives 1:05."""
    return str(seconds // 60) + ":" + str(seconds % 60)


def find_slow(real, planned):
    """The slides that took more than 10 seconds too much."""
    return [slide for slide in real if planned[slide] - real[slide] > 10]


def check(condition):
    return "OK" if condition else "PROBLEM"


print("The total:", total(REAL), "seconds")
print("65 seconds:", say_time(65))
print("Too long:", ", ".join(find_slow(REAL, PLANNED)) or "nothing, bravo!")
print("-----")
print("Test A (the total)    :", check(total(REAL) == 312 and total(PLANNED) == 240))
print("Test B (the time)     :", check(say_time(65) == "1:05" and say_time(312) == "5:12"))
print("Test C (the slow one) :", check(find_slow(REAL, PLANNED) == ["demo"]))
