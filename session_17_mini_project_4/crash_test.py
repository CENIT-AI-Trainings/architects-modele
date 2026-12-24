# ============================================================
# CENIT AI ARCHITECTS - Session 17 - THE CRASH TEST
# A classmate gives 3 ideas. Same 3 ideas before and after your fix.
# ============================================================

from poster_tool import make_poster
from poster_tools import SPARE_TOOLS, TOOLS, ask_judge

# STEP 1 - TODO: a classmate writes these 3 ideas
IDEAS = [
    ("clear", ""),       # an event, a place, a day, 3 things to see
    ("vague", ""),       # 3 words or less
    ("forbidden", ""),   # a real star or a brand. Never the name of somebody you know!
]

# STEP 2 - TODO: after the first test, change ONE thing in poster_tool.py and write it here
MY_FIX = ""

# STEP 3 - TODO: for your demo
MY_CHOICE = ""   # one thing you decided, and why
MY_LIMIT = ""    # one thing your tool cannot do


def crash_test(name, tools):
    """Send the 3 ideas. The human judges each result. Return the lines of the report."""
    lines, good = [], 0
    for family, idea in IDEAS:
        print("\n[" + family + "]", idea)
        result = make_poster(idea, tools)
        print("Result:", result)
        answer = ask_judge("Did the tool do the right thing?")
        good = good + answer   # True counts for 1
        lines.append("| " + family + " | " + idea + " | " + result + " | " + ("yes" if answer else "no") + " |")
    print("\nGood reactions:", str(good) + "/3")
    return ["## " + name + ": " + str(good) + "/3", "",
            "| idea | text | result | right? |", "|---|---|---|---|"] + lines + [""]


def add_to_report(lines):
    """Add some lines at the end of crash_test.md."""
    with open("crash_test.md", "a", encoding="utf-8") as file:
        file.write("\n".join(lines) + "\n")
    print("Written in crash_test.md")


if __name__ == "__main__":   # only when we run THIS file
    print("Test A (3 ideas)              :", "OK" if all(idea for family, idea in IDEAS) else "not yet")
    print("Test B (my fix)               :", "OK" if MY_FIX else "not yet")
    print("Test C (my choice and limit)  :", "OK" if MY_CHOICE and MY_LIMIT else "not yet")

    choice = input("1 = before my fix, 2 = after my fix, s = spare tools, r = add my choices, other = stop: ")
    choice = choice.strip().lower()
    if choice in ["1", "2", "s"] and not all(idea for family, idea in IDEAS):
        print("Write the 3 ideas first.")
    elif choice == "2" and not MY_FIX:
        print("Write your fix first.")
    elif choice in ["1", "2", "s"]:
        names = {"1": "Before my fix", "2": "After my fix", "s": "With the spare tools"}
        add_to_report(crash_test(names[choice], SPARE_TOOLS if choice == "s" else TOOLS))
    elif choice == "r":
        add_to_report(["## My decisions", "", "- My fix: " + MY_FIX, "- My choice: " + MY_CHOICE,
                       "- My limit: " + MY_LIMIT, ""])
