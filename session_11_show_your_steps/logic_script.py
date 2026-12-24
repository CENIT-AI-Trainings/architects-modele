# ============================================================
# CENIT AI ARCHITECTS - Session 11 - EXERCISE 2: Make the AI show its steps
# Goal: the AI writes its steps BEFORE its answer, and your program checks.
# Tests A to E are free: they never call the AI.
# ============================================================

import json
import re

PROBLEMS = [
    ("A phone costs 1000 DH. The price goes up 20 %, then down 20 %. Final price in DH?", 960),
    ("25 people go on a trip. A minibus has 8 seats. How many minibuses do they need?", 4),
    ("A match starts at 18:45. It has two halves of 45 minutes and a break of 15 minutes. "
     "How many minutes after 20:00 does it end?", 30),
    ("A bag costs 400 DH. The price goes up 25 %, then down 20 %. Final price in DH?", 400),
    ("3 friends have 2 pizzas of 8 slices. Each friend eats 4 slices. How many slices are left?", 4),
]

PROMPT_SHORT = "Reply with the final number only, nothing else.\n"

# STEP 4 - TODO: make the AI write its steps first. Say:
#   one JSON object only, 2 keys in this order: steps, then answer
#   steps = a list of 2 to 5 short calculations, like "8 * 3 = 24"
#   answer = a number / what is forbidden (remember session 10)
PROMPT_STEPS = "Solve this problem.\n"


def check_logic(reply, expected):
    """Return "OK" or the reason why we refuse this reply."""
    try:
        data = json.loads(reply)
    except json.JSONDecodeError:
        return "not JSON"
    if not isinstance(data, dict):
        return "not a dictionary"
    # STEP 1 - TODO: if "steps" or "answer" is not in data, return "missing key: " + key

    # STEP 2 - TODO: the first key must be "steps". If not, return "answer before the steps"
    # Tip: list(data)[0] is the first key.

    # STEP 3 - TODO: if data["answer"] is not expected, return "wrong answer: " + str(data["answer"])

    return "OK"


GOOD = '{"steps": ["1000 * 1.2 = 1200", "1200 * 0.8 = 960"], "answer": 960}'
FIRST = '{"answer": 960, "steps": ["1000 * 1.2 = 1200", "1200 * 0.8 = 960"]}'
print("Test A (good)        :", check_logic(GOOD, 960))
print("Test B (no steps)    :", check_logic('{"answer": 960}', 960))
print("Test C (answer first):", check_logic(FIRST, 960))
print("Test D (wrong answer):", check_logic(GOOD.replace('"answer": 960', '"answer": 1000'), 960))
print("Test E (the trap)    :", check_logic(GOOD.replace("1200", "1100"), 960))
# Look at test E. Check each step by hand. Why does your control say OK?


def last_number(reply):
    """'It costs 1,000 DH' -> 1000.0"""
    numbers = re.findall(r"\d+(?:\.\d+)?", reply.replace(",", ""))
    return float(numbers[-1]) if numbers else None


def compare(ask_ai):
    """Same 5 problems: answer only, then steps first."""
    short, steps = 0, 0
    for question, expected in PROBLEMS:
        print("\n" + question, "( expected", expected, ")")
        reply = ask_ai(PROMPT_SHORT + question)
        print("  answer only:", reply)
        if last_number(reply) == expected:
            short = short + 1
        reply = ask_ai(PROMPT_STEPS + question)
        verdict = check_logic(reply, expected)
        print("  steps first:", reply)
        print("  control    :", verdict)
        if verdict == "OK":
            steps = steps + 1
    print("\nAnswer only:", str(short) + "/5", "- Steps first:", str(steps) + "/5")


if input("Compare with the real AI? 10 calls (y/n) ").strip().lower() == "y":
    from my_ai import ask_ai
    compare(ask_ai)

# BONUS - Write find_wrong_step(steps): for each step like "1000 * 1.2 = 1200",
#         calculate again and return the first false one. Then stop test E.
#         Tip: left, right = step.split("=")   and   a, sign, b = left.split()
