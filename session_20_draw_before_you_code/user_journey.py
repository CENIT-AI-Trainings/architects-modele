# ============================================================
# CENIT AI ARCHITECTS - Session 20 - THE JOURNEY OF THE USER
# Screens and buttons, before any design. Our code finds the holes.
# Everything here is free: this file never calls the AI.
# ============================================================

from team_tools import add_to_file

START = "home"
GOAL = "result"

# STEP 1 - TODO: 4 screens, and where each button goes.
#   "Name of the button": "next screen"
#   A name in (parentheses) is not a button: it happens alone, for example "(the AI answers)": "result"
#   On "waiting", write 2 lines: the AI answers, and the AI does not answer.
SCREENS = {
    "home": {},       # the user writes something, then clicks
    "waiting": {},    # the AI is working
    "result": {},     # the reply of the AI
    "problem": {},    # the AI is too slow, or it cannot answer
}


def dead_ends(screens):
    """Return the names of the screens with no exit: the user is blocked there."""
    blocked = []
    # STEP 2 - TODO: for name in screens:
    #   if screens[name] has 0 button -> add the name   (help: len(...))

    return blocked


def broken_buttons(screens):
    """Return the names of the buttons that go to a screen that does not exist."""
    broken = []
    # STEP 3 - TODO: two loops, one inside the other
    #   for name in screens:
    #       for button in screens[name]:
    #           next_screen = screens[name][button]
    #           if next_screen is not in screens -> add the button

    return broken


def reachable(screens, start):
    """Follow all the buttons from the start. Return the list of screens that we can see."""
    seen = [start]
    for name in seen:   # the list grows during the loop: that is the trick!
        # STEP 4 - TODO: for each next screen in screens[name].values():
        #   if it is in screens AND not already in seen -> add it to seen
        pass   # delete this line when you write your code

    return seen


def shortest_path(screens, start, goal):
    """Ready to use. Return the names of the buttons from start to goal, or None."""
    paths = [(start, [])]
    seen = [start]
    for name, buttons in paths:
        if name == goal:
            return buttons
        for button, next_screen in screens.get(name, {}).items():
            if next_screen not in seen:
                seen.append(next_screen)
                paths.append((next_screen, buttons + [button]))
    return None


def is_click(button):
    """(it happens alone) is not a click."""
    return not button.startswith("(")


def play(screens, start):
    """Play your journey in the terminal, like the paper app."""
    name = start
    while name in screens and screens[name]:
        print("\n[ Screen:", name, "]")
        buttons = list(screens[name])
        for number, button in enumerate(buttons, start=1):
            print("  ", number, "=", button)
        answer = input("Your choice (Enter = stop): ").strip()
        if answer not in [str(number) for number in range(1, len(buttons) + 1)]:
            return
        name = screens[name][buttons[int(answer) - 1]]
    print("\n[ Screen:", name, "]  No exit! The user is blocked.")


def check(condition):
    return "OK" if condition else "not yet"


if __name__ == "__main__":   # only when we run THIS file
    test = {"a": {"go": "b", "bad": "moon"}, "b": {"back": "a"}, "c": {"home": "a"}, "d": {}}
    long = {"a": {"1": "b"}, "b": {"2": "c"}, "c": {"3": "d", "0": "a"}, "d": {}}
    print("Test A (the dead ends)     :", check(dead_ends(test) == ["d"]))
    print("Test B (the broken buttons):", check(broken_buttons(test) == ["bad"]))
    print("Test C (what we can see)   :", check(
        reachable(test, "a") == ["a", "b"] and reachable(long, "a") == ["a", "b", "c", "d"]))

    if not any(SCREENS.values()):
        print("My journey                 : not yet. Write STEP 1.")
    else:
        hidden = [name for name in SCREENS if name not in reachable(SCREENS, START)]
        path = shortest_path(SCREENS, START, GOAL)
        clicks = "no path!" if path is None else str(len([button for button in path if is_click(button)]))
        report = [
            "- Screens with no exit: " + (", ".join(dead_ends(SCREENS)) or "none"),
            "- Buttons that go nowhere: " + (", ".join(broken_buttons(SCREENS)) or "none"),
            "- Screens that we never see: " + (", ".join(hidden) or "none"),
            "- Clicks from " + START + " to " + GOAL + ": " + clicks]
        print("\nMy journey:\n" + "\n".join(report))
        choice = input("p = play my journey, r = write my report, other = stop: ").strip().lower()
        if choice == "p":
            play(SCREENS, START)
        elif choice == "r":
            add_to_file("my_journey.md", ["## My journey", ""]
                        + ["- " + name + " -> " + button + " -> " + SCREENS[name][button]
                           for name in SCREENS for button in SCREENS[name]] + [""] + report)
