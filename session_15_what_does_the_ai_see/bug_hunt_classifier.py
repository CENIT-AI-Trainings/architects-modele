# CENIT AI ARCHITECTS - Session 15 - BUG HUNT (optional): the classifier that is always right
# This report says 100%. The AI is not perfect: the REPORT is wrong.
# The 3 tests must say OK. Find the 3 bugs, one per test.
# Free: no AI call, no key needed.

ROWS = [   # file, truth, answer of the AI
    ("photo_a", "lamp", "lamp"),
    ("photo_b", "teapot", "lamp"),
    ("photo_c", "teapot", "lamp"),
    ("photo_d", "rug", "invalid"),
    ("photo_e", "bowl", "bowl"),
]


def count_good(rows):
    good = 0
    for name, truth, answer in rows:
        if answer == answer:
            good = good + 1
    return good


def count_images(rows):
    total = 0
    for name, truth, answer in rows:
        if answer != "invalid":
            total = total + 1
    return total


def find_mistakes(rows):
    mistakes = {}
    for name, truth, answer in rows:
        if answer != truth:
            mistakes[(truth, answer)] = 1
    return mistakes


def check(condition):
    return "OK" if condition else "PROBLEM"


print("Good answers:", count_good(ROWS), "- images:", count_images(ROWS))
print("Mistakes    :", find_mistakes(ROWS))
print("-----")
print("Test A (2 good answers)        :", check(count_good(ROWS) == 2))
print("Test B (5 images in the test)  :", check(count_images(ROWS) == 5))
print("Test C (teapot -> lamp, twice) :", check(find_mistakes(ROWS).get(("teapot", "lamp")) == 2))
