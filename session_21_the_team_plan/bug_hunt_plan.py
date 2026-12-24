# CENIT AI ARCHITECTS - Session 21 - BUG HUNT (optional): the plan that cannot work
# This program must check the plan of a team. Its answers are wrong!
# The 3 tests must say OK. Find the 3 bugs, one per test.
# Free: no AI call, no key needed.

TASKS = {
    "repository": {"who": "code", "minutes": 20, "needs": []},
    "prompt": {"who": "AI", "minutes": 30, "needs": []},
    "page": {"who": "code", "minutes": 40, "needs": ["repository"]},
    "connect the AI": {"who": "code", "minutes": 40, "needs": ["page", "prompt"]},
}


def load(tasks, person):
    """Return the minutes of work of one person."""
    total = 0
    for name in tasks:
        if tasks[name]["who"] == person:
            total = tasks[name]["minutes"]
    return total


def can_start(tasks, done):
    """Return the tasks that can start now: ALL their needs are done."""
    ready = []
    for name in tasks:
        needs = tasks[name]["needs"]
        if name not in done and (needs == [] or any(need in done for need in needs)):
            ready.append(name)
    return ready


def shortest_time(loads):
    """The people work at the same time. Return the minimum time for the team, if nobody waits."""
    return sum(loads)


def check(condition):
    return "OK" if condition else "PROBLEM"


print("Work of the role code:", load(TASKS, "code"), "minutes")
print("The page is ready, not the prompt. We can start:", can_start(TASKS, ["repository", "page"]))
print("One person has 100 minutes, the other has 30. Minimum time:", shortest_time([100, 30]))
print("-----")
print("Test A (the work of one person)   :", check(load(TASKS, "code") == 100))
print("Test B (the task that must wait)  :", check(can_start(TASKS, ["repository", "page"]) == ["prompt"]))
print("Test C (work at the same time)    :", check(shortest_time([100, 30]) == 100))
