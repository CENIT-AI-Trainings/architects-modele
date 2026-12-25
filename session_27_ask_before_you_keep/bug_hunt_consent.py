# CENIT AI ARCHITECTS - Session 27 - BUG HUNT (optional): the app that did not ask
# This program keeps the choice of a user. It runs, but it is not honest!
# The 3 tests must say OK. Find the 3 bugs, one per test.
# Free: no AI call, and no file on the disk.

FIRST_CHOICE = "yes"   # the choice before the user clicks


def can_keep(choice):
    """Can we keep the result? None = the user did not answer yet."""
    return choice != "no"


def change_mind(new_choice, history):
    """The user changes their mind. Return the history after the change."""
    return history


def check(condition):
    return "OK" if condition else "PROBLEM"


after_no = change_mind("no", ["result 1", "result 2"])
print("Before the click, the choice is:", FIRST_CHOICE)
print("No answer yet. We keep the result:", can_keep(None))
print("The user says no. We still have:", after_no)
print("-----")
print("Test A (the start)  :", check(FIRST_CHOICE is None))
print("Test B (the answer) :", check([can_keep("yes"), can_keep("no"), can_keep(None)] == [True, False, False]))
print("Test C (the change) :", check(after_no == [] and change_mind("yes", ["result 1"]) == ["result 1"]))
