# CENIT AI ARCHITECTS - Session 29 - BUG HUNT (optional): the lost name
# A team changed the name of its app. Visitors do not find it any more!
# The 3 tests must say OK. Find the 3 bugs, one per test.
# Free: no AI call, no internet.

PAGE = "Welcome to Old Owl. Old Owl helps you. Tell your friends about Old Owl!"


def make_address(name):
    """'Quiz Nest' must become 'quiz-nest'."""
    return name.replace(" ", "-")


def is_long_enough(address):
    """The hosting website wants 6 characters or more."""
    return len(address) > 6


def change_name(text, old, new):
    """Put the new name everywhere in the text."""
    return text.replace(old, new, 1)


def check(condition):
    return "OK" if condition else "PROBLEM"


print("The address:", make_address("Quiz Nest"))
print("Is 'planet' long enough?", is_long_enough("planet"))
print("The page:", change_name(PAGE, "Old Owl", "Quiz Nest"))
print("-----")
print("Test A (the address) :", check(make_address("Quiz Nest") == "quiz-nest"))
print("Test B (the length)  :", check([is_long_enough("planet"), is_long_enough("nest")] == [True, False]))
print("Test C (the page)    :", check("Old Owl" not in change_name(PAGE, "Old Owl", "Quiz Nest")))
