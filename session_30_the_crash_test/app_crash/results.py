# ============================================================
# CENIT AI ARCHITECTS - Session 30 - THE RESULTS
# Written by the role CODE, on the branch results.
# Many small problems, little time: which ones do we fix today?
# ============================================================

# Ready to use: the 3 levels of a problem, and the 3 ends of a mission
LEVELS = {1: "small: the user continues", 2: "slow: the user waits, or goes the wrong way", 3: "stop: the user cannot finish alone"}
ENDS = {"alone": "did it alone", "help": "did it with help", "no": "did not do it"}

# STEP 1 - TODO: how many problems do we fix today? 2 is the maximum
LIMIT = 0


def count_alone(visits):
    """How many users did the mission alone? A visit is like {"end": "alone", ...}"""
    # STEP 2 - TODO: count the visits where visit["end"] is "alone". With help is NOT alone!
    return 0


def score(problem):
    """How important is it? A problem is like {"place": "First page", "level": 3, "users": 2}"""
    # STEP 3 - TODO: the level multiplied by the number of users
    return 0


def rank(problems):
    """Return the problems, the most important one first."""
    # STEP 4 - TODO: help: sorted(problems, key=score, reverse=True)
    return problems


def choose(problems):
    """Return 2 lists: what we fix now, and what we keep for later."""
    # STEP 5 - TODO: put rank(problems) in a list. Now = the first LIMIT problems. Later = the others
    #   help: ordered[:LIMIT] and ordered[LIMIT:]
    return [], []
