# ============================================================
# CENIT AI ARCHITECTS - Session 19 - CHOOSE YOUR FIRST VERSION
# You have 10 coins and 3 features maximum. What do you keep?
# Tests A to D are free: they never call the AI.
# ============================================================

from team_tools import add_to_file, ask_ai

COINS = 10
MAX_FEATURES = 3

# STEP 1 - TODO: the main need of your user, then 6 features of your project.
#   value: 1 = nice, 2 = useful, 3 = very useful      cost: 1 = easy ... 5 = very hard
#   needed: True if the product is useless without it     safe: True or False
NEED = ""
FEATURES = [
    {"name": "", "value": 0, "cost": 0, "needed": False, "safe": True},
    {"name": "", "value": 0, "cost": 0, "needed": False, "safe": True},
    {"name": "", "value": 0, "cost": 0, "needed": False, "safe": True},
    {"name": "", "value": 0, "cost": 0, "needed": False, "safe": True},
    {"name": "", "value": 0, "cost": 0, "needed": False, "safe": True},
    {"name": "", "value": 0, "cost": 0, "needed": False, "safe": True},
]


def total_cost(features):
    """Add the cost of all the features of the list."""
    # STEP 2 - TODO

    return 0


def can_add(feature, chosen):
    """Return True if we can add this feature to the chosen list."""
    # STEP 3 - TODO: return False if the feature is not safe,
    #   or if we already have MAX_FEATURES features,
    #   or if the new total is bigger than COINS. Else return True.

    return False


def first_version(features):
    """Return the list of the features of version 1."""
    chosen = []
    # STEP 4 - TODO: two loops.
    #   first loop: the features that are needed, if we can add them
    #   second loop: the other features of by_value(features), if we can add them

    return chosen


def by_value(features):
    """Ready to use: the same features, the biggest value first."""
    return sorted(features, key=lambda feature: feature["value"], reverse=True)


def three_lists(features):
    """Ready to use: the names for NOW, LATER and NEVER."""
    now = first_version(features)
    return {"NOW": [f["name"] for f in now],
            "LATER": [f["name"] for f in features if f not in now and f["safe"]],
            "NEVER": [f["name"] for f in features if not f["safe"]]}


# ---------- the free tests ----------

def fake(name, value, cost, needed=False, safe=True):
    return {"name": name, "value": value, "cost": cost, "needed": needed, "safe": safe}


def check(condition):
    return "OK" if condition else "not yet"


if __name__ == "__main__":   # only when we run THIS file
    paste, ask = fake("paste", 2, 2, needed=True), fake("ask", 3, 3, needed=True)
    logo, voice, score = fake("logo", 1, 1), fake("voice", 3, 6), fake("score", 2, 2)
    spy = fake("spy", 3, 1, safe=False)
    print("Test A (the cost)          :", check(total_cost([paste, ask, logo]) == 6 and total_cost([]) == 0))
    print("Test B (can we add it?)    :", check(
        can_add(score, [paste, ask]) and can_add(fake("x", 1, 5), [paste, ask]) and not can_add(voice, [paste, ask])
        and not can_add(logo, [paste, ask, score]) and not can_add(spy, [])))
    print("Test C (needed first)      :", check(
        [f["name"] for f in first_version([voice, logo, paste, ask])] == ["paste", "ask", "logo"]))
    print("Test D (then the value)    :", check(
        [f["name"] for f in first_version([logo, spy, paste, score, ask])] == ["paste", "ask", "score"]))
    ready = NEED and all(f["name"] and f["value"] and f["cost"] for f in FEATURES)
    print("My 6 features are complete :", check(ready))

    choice = input("r = write my three lists, 1 = the AI proposes 3 more features (1 call), other = stop: ").strip().lower()
    if choice in ["r", "1"] and not ready:
        print("Complete step 1 first.")
    elif choice == "1":
        names = ", ".join(f["name"] for f in FEATURES)
        print("The AI:", ask_ai("A small app. The main need: " + NEED + ". It already has these features: " + names
                                + ". Propose 3 new features, one short line each."))
        print("Now decide: is one of them really NEEDED? If not, write it for LATER.")
    elif choice == "r":
        lists = three_lists(FEATURES)
        chosen = first_version(FEATURES)
        forgotten = [f["name"] for f in FEATURES if f["needed"] and f["safe"] and f not in chosen]
        for name in lists:
            print(name + ":", ", ".join(lists[name]) or "-")
        print("Coins used:", str(total_cost(chosen)) + "/" + str(COINS))
        if forgotten:
            print("WARNING, needed but not chosen:", ", ".join(forgotten), "-> make your project smaller!")
        add_to_file("my_lists.md", ["# My three lists", "", "Main need: " + NEED, ""]
                    + ["- " + name + ": " + (", ".join(lists[name]) or "-") for name in lists]
                    + ["- Coins: " + str(total_cost(chosen)) + "/" + str(COINS)])
