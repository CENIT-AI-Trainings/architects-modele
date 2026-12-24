# ============================================================
# CENIT AI ARCHITECTS - Session 10 - EXERCISE 2: Break the format, then fix it
# Goal: a prompt that gives a format your program can read, every time.
# Tests A to E are free: they never call the AI.
# ============================================================

import json

NEWS = "Saturday: Atlas Stars beat Blue Lions 3-1 at home."
KEYS = ["home", "away", "home_score", "away_score"]

# STEP 3 - TODO: make this prompt strict. Say:
#   the 4 exact keys, the type of each value, and what is forbidden.
PROMPT = "Give me the result of this match in JSON: " + NEWS


def check_format(reply):
    """Return "OK" or the reason why the app cannot use this reply."""
    try:
        data = json.loads(reply)
    except json.JSONDecodeError:
        return "not JSON"
    if not isinstance(data, dict):
        return "not a dictionary"
    # STEP 1 - TODO: for each key of KEYS,
    #          if it is not in data, return "missing key: " + key

    # STEP 2 - TODO: if data["home_score"] is not an int, return "score is not a number"
    # Tip: isinstance(value, int)

    return "OK"


GOOD = '{"home": "Atlas Stars", "away": "Blue Lions", "home_score": 3, "away_score": 1}'
print("Test A (good)       :", check_format(GOOD))
print("Test B (chatter)    :", check_format("Sure! Here is your JSON: " + GOOD))
print("Test C (missing key):", check_format('{"home": "Atlas Stars", "away": "Blue Lions"}'))
print("Test D (text score) :", check_format(GOOD.replace("3", '"three"')))
print("Test E (the trap)   :", check_format(GOOD.replace("3", "7")))
# Look at test E. The score is false. Why does the control say OK?


def success_rate(ask_model, model, tries=5):
    """Send PROMPT several times and count the replies the app can use."""
    good = 0
    for i in range(tries):
        verdict = check_format(ask_model(model, PROMPT))
        print("  try", i + 1, ":", verdict)
        if verdict == "OK":
            good = good + 1
    return str(good) + "/" + str(tries)


if input("Measure with the real AI? 15 calls (y/n) ").strip().lower() == "y":
    from compare_models import MODELS, ask_model
    for model in MODELS:
        print(model)
        print("  success:", success_rate(ask_model, model))
