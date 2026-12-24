# ============================================================
# CENIT AI ARCHITECTS - Session 21 - THE PLAN OF THE TEAM
# Who does what, in which order, and who waits for whom? Our code checks the plan.
# Tests A to C are free: they never call the AI.
# ============================================================

from saved_replies import AI_PLAN
from team_tools import add_to_file, ask_ai, human_ai

TEAM = ["product", "AI", "code"]   # roles, never names. Two in the team? ["product", "code"]
SESSION = 70                       # minutes of real work in one session
MINUTES = 3 * SESSION              # sessions 22, 23 and 24, for each person

# STEP 1 - TODO: 6 to 8 tasks to build version 1 of YOUR project
#   "name of the task": {"who": a role, "minutes": 10 to 60, "needs": [names of the tasks to finish before]},
TASKS = {

}


def load(tasks, person):
    """Return the number of minutes of work for one person."""
    total = 0
    # STEP 2 - TODO: for name in tasks:
    #   if the "who" of this task is the person -> add its "minutes" to total

    return total


def can_start(tasks, done):
    """Return the names of the tasks that can start now. done = the list of finished tasks."""
    ready = []
    for name in tasks:
        # STEP 3 - TODO: the task is ready if
        #   it is not already in done   AND   ALL its needs are in done
        #   help: all(need in done for need in tasks[name]["needs"])
        pass   # delete this line when you write your code

    return ready


def make_order(tasks):
    """Return the tasks in a possible order. A blocked task is not in the list."""
    order = []
    # STEP 4 - TODO:
    #   ready = can_start(tasks, order)
    #   while ready is not empty:
    #       add the first task of ready to order
    #       ready = can_start(tasks, order)      (one more task is done: look again!)

    return order


def timetable(tasks):
    """Ready to use. Return {task: (start, end)} in minutes. A person does one task at a time."""
    free, times = {}, {}
    for name in make_order(tasks):
        task = tasks[name]
        start = max([free.get(task["who"], 0)] + [times[need][1] for need in task["needs"]])
        times[name] = (start, start + task["minutes"])
        free[task["who"]] = start + task["minutes"]
    return times


def find_problems(tasks):
    """Ready to use, with your functions. Return a list of problems (empty = no problem found)."""
    problems = []
    order = make_order(tasks)
    for name in tasks:
        if tasks[name]["who"] not in TEAM:
            problems.append(name + ": nobody has the role '" + tasks[name]["who"] + "'")
        for need in tasks[name]["needs"]:
            if need not in tasks:
                problems.append(name + ": needs '" + need + "', but this task does not exist")
        if name not in order:
            problems.append(name + ": blocked, it can never start")
    for person in TEAM:
        minutes = load(tasks, person)
        if minutes > MINUTES:
            problems.append(person + ": " + str(minutes) + " minutes of work, but we have " + str(MINUTES))
        if minutes == 0:
            problems.append(person + ": nothing to do")
    end = max([times[1] for times in timetable(tasks).values()] + [0])
    if end > MINUTES:
        problems.append("the plan ends after " + str(end) + " minutes, but we have " + str(MINUTES))
    if not any("test" in name.lower() for name in tasks):
        problems.append("no task with the word 'test'")
    return problems


def clean(name):
    """An AI sometimes writes '1. ' or '- ' before a name: we remove it."""
    return name.strip().lstrip("0123456789.-*) ").strip("*() ")


def read_plan(text):
    """Ready to use. Change the lines 'name ; who ; minutes ; needs' of an AI into tasks."""
    tasks = {}
    for line in text.split("\n"):
        parts = [part.strip() for part in line.split(";")]
        if len(parts) == 4 and parts[2].split(" ")[0].isdigit():
            needs = [clean(need) for need in parts[3].split(",")]
            who = [role for role in TEAM if role.lower() == parts[1].lower()] or [parts[1]]
            tasks[clean(parts[0])] = {"who": who[0], "minutes": int(parts[2].split(" ")[0]),
                                      "needs": [need for need in needs if need and need.lower() != "none"]}
        elif line.strip():
            print("(line not used: " + line.strip() + ")")
    return tasks


def show(tasks):
    """Ready to use. Print the plan and return its lines."""
    times = timetable(tasks)
    lines = []
    for name in sorted(times, key=lambda task: times[task][0]):
        start, end = times[name]
        lines.append("- Session " + str(22 + start // SESSION) + " | minute " + str(start) + " to " + str(end)
                     + " | " + tasks[name]["who"] + " | " + name)
    lines = lines + [""] + ["- Work of " + person + ": " + str(load(tasks, person)) + "/" + str(MINUTES)
                            + " minutes" for person in TEAM]
    lines = lines + [""] + ["- PROBLEM: " + problem for problem in find_problems(tasks)]
    print("\n".join(lines))
    return lines


def check(condition):
    return "OK" if condition else "not yet"


if __name__ == "__main__":   # only when we run THIS file
    test = {"app": {"who": "code", "minutes": 40, "needs": ["page", "prompt"]},
            "page": {"who": "code", "minutes": 30, "needs": []},
            "prompt": {"who": "AI", "minutes": 20, "needs": []}}
    circle = {"a": {"who": "AI", "minutes": 10, "needs": ["b"]}, "b": {"who": "AI", "minutes": 10, "needs": ["a"]},
              "c": {"who": "AI", "minutes": 10, "needs": []}}
    print("Test A (work of one person) :", check(load(test, "code") == 70 and load(test, "AI") == 20))
    print("Test B (what can start now) :", check(
        can_start(test, []) == ["page", "prompt"] and can_start(test, ["page"]) == ["prompt"]
        and can_start(test, ["page", "prompt"]) == ["app"]))
    print("Test C (the order)          :", check(
        make_order(test) == ["page", "prompt", "app"] and make_order(circle) == ["c"]))

    if not TASKS:
        print("My plan                     : not yet. Write STEP 1.")
    else:
        print("\nOur plan:")
        plan = show(TASKS)
        choice = input("\nr = write our plan, s = check a saved plan, 1 = the AI makes a plan (1 call), "
                       "h = a classmate makes it, other = stop: ").strip().lower()
        if choice == "r":
            with open("team_plan.md", "w", encoding="utf-8") as file:   # "w": the new plan replaces the old one
                file.write("\n".join(["# The plan of our team", ""] + plan) + "\n")
            print("Written in team_plan.md")
        elif choice in ["s", "1", "h"]:
            product = "" if choice == "s" else input("Your product, in one sentence: ")
            question = ("We build a small app in Python: " + product + "\nThe roles in our team: " + ", ".join(TEAM)
                        + ". Each person has " + str(MINUTES) + " minutes.\nMake a plan with 7 tasks. "
                        "One line per task, nothing else, in this format:\n"
                        "name of the task ; role ; minutes ; names of the tasks to finish before (or none)")
            text = AI_PLAN if choice == "s" else (ask_ai if choice == "1" else human_ai)(question)
            if text:
                print("\n" + text + "\n\nOur code checks this plan:")
                other = read_plan(text)
                if other:
                    add_to_file("ai_plan.md", ["## Another plan ("
                                               + {"s": "saved example", "1": "AI", "h": "classmate"}[choice] + ")", "",
                                               text, "", "What our code says:", ""] + show(other))
