# ============================================================
# CENIT AI ARCHITECTS - Session 31 - THE PLAN OF THE PITCH
# Written by the role CODE, on the branch pitch-plan.
# 6 slides, 1 demo, not much time. And if the internet stops, we continue.
# ============================================================

# Ready to use: the 6 slides, always in this order
SLIDES = ["title", "problem", "solution", "demo", "value", "next"]
MAX_SECONDS = 240   # 4 minutes. Ask your trainer: the jury can choose another time

# STEP 1 - TODO: how many seconds for each slide? 10 or more for each. The total: MAX_SECONDS or less
TIMES = {"title": 0, "problem": 0, "solution": 0, "demo": 0, "value": 0, "next": 0}

# STEP 2 - TODO: who speaks? Write a role (product, ai or code), not a name. Each role speaks one time or more
SPEAKERS = {"title": "TODO", "problem": "TODO", "solution": "TODO", "demo": "TODO", "value": "TODO", "next": "TODO"}

# STEP 3 - TODO: the 3 things that we do in the demo, 6 words maximum for each
DEMO_STEPS = ["TODO", "TODO", "TODO"]

# STEP 4 - TODO: the internet stops. What do you say, and what do you do? (6 words or more. The deck has a slide "plan B")
PLAN_B = "TODO"


def total(times):
    """The seconds of all the slides. times is like {"title": 15, "problem": 45}"""
    # STEP 5 - TODO: help: sum(times.values())
    return 0


def say_time(seconds):
    """75 seconds gives "1:15", and 65 seconds gives "1:05"."""
    # STEP 6 - TODO: minutes = seconds // 60, rest = seconds % 60
    #   help: str(rest).zfill(2) gives always 2 signs
    return ""


def find_slow(real, planned):
    """The slides that took more than 10 seconds too much. real and planned are like TIMES."""
    slow = []
    # STEP 7 - TODO: for each slide of real: if real[slide] - planned[slide] > 10, add the slide to slow
    return slow


if __name__ == "__main__":   # only when we run THIS file
    print("The total:", say_time(total(TIMES)) or "?", "of", say_time(MAX_SECONDS) or "?")
    print("Slow slides of the example:", find_slow({"title": 20, "demo": 95}, {"title": 15, "demo": 60}), "<- we must see demo only")
