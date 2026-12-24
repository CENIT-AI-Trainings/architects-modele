# CENIT AI ARCHITECTS - Session 10 - BUG HUNT (optional): the check that says yes
# Only test A should be OK. Here, the 4 tests say OK. Find the 3 bugs.
# Free: no AI call, no key needed.
import json

KEYS = ["home", "away", "home_score", "away_score"]


def check_format(reply):
    try:
        data = json.loads(reply)
    except json.JSONDecodeError:
        data = {}
    for key in KEYS:
        if key not in KEYS:
            return "missing key: " + key
    if type(data.get("home_score")) == "str":
        return "score is not a number"
    return "OK"


GOOD = '{"home": "Atlas Stars", "away": "Blue Lions", "home_score": 3, "away_score": 1}'
print("Test A (good)       :", check_format(GOOD))
print("Test B (chatter)    :", check_format("Sure! " + GOOD))
print("Test C (missing key):", check_format('{"home": "Atlas Stars", "away": "Blue Lions"}'))
print("Test D (text score) :", check_format(GOOD.replace("3", '"three"')))
