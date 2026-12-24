# CENIT AI ARCHITECTS - Session 20 - BUG HUNT (optional): the button that goes nowhere
# This program must find the holes of a journey. It says that everything is fine. It is not!
# The 3 tests must say OK. Find the 3 bugs, one per test.
# Free: no AI call, no key needed.

SCREENS = {
    "home": {"Ask me": "waiting", "Help": "help"},
    "waiting": {"(the AI answers)": "result", "(no answer)": "problem"},
    "result": {"New lesson": "home"},
    "problem": {},
}


def broken_buttons(screens):
    """Return the buttons that go to a screen that does not exist."""
    broken = []
    for name in screens:
        for button in screens[name]:
            if name not in screens:
                broken.append(button)
    return broken


def dead_ends(screens):
    """Return the screens with no exit."""
    blocked = []
    for name in screens:
        if screens[name] == 0:
            blocked.append(name)
    return blocked


def count_clicks(buttons):
    """Count the real clicks. A name in (parentheses) happens alone: it is not a click."""
    clicks = 0
    for button in buttons:
        if button.startswith("("):
            clicks = clicks + 1
    return clicks


def check(condition):
    return "OK" if condition else "PROBLEM"


path = ["Ask me", "(the AI answers)", "New lesson"]
print("Buttons that go nowhere:", broken_buttons(SCREENS))
print("Screens with no exit:", dead_ends(SCREENS))
print("Clicks in", path, ":", count_clicks(path))
print("-----")
print("Test A (the button that goes nowhere):", check(broken_buttons(SCREENS) == ["Help"]))
print("Test B (the screen with no exit)     :", check(dead_ends(SCREENS) == ["problem"]))
print("Test C (only the real clicks)        :", check(count_clicks(path) == 2))
