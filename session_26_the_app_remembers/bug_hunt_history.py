# CENIT AI ARCHITECTS - Session 26 - BUG HUNT (optional): the memory that forgets
# This program is the memory of an app. It runs, but it remembers badly!
# The 3 tests must say OK. Find the 3 bugs, one per test.
# Free: no AI call, and no file on the disk.

MAX_ITEMS = 3


def add(items, item):
    """Return the old items, then the new one."""
    return [item]


def keep_last(items):
    """Return only the last MAX_ITEMS items."""
    return items[:MAX_ITEMS]


def make_item(text, reply):
    """Keep a short subject (3 words) and the reply. Never the complete text."""
    return {"subject": text, "reply": reply}


def check(condition):
    return "OK" if condition else "PROBLEM"


history = add(add([], "Monday"), "Tuesday")
last = keep_last(["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"])
item = make_item("Water boils at 100 degrees. I hate my Monday class.", "3 questions")
print("After two days:", history)
print("The last 3 days:", last)
print("We keep:", item)
print("-----")
print("Test A (add)       :", check(history == ["Monday", "Tuesday"]))
print("Test B (the limit) :", check(last == ["Wednesday", "Thursday", "Friday"]))
print("Test C (the item)  :", check(item == {"subject": "Water boils at", "reply": "3 questions"}))
