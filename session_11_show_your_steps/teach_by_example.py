# ============================================================
# CENIT AI ARCHITECTS - Session 11 - EXERCISE 1: Teach by example
# Goal: teach a secret code to the AI with 3 examples, and measure it.
# Tests A to D are free: they never call the AI.
# ============================================================

INSTRUCTION = "Sort this message of a robotics club. Reply with one word only: ZIG, ZAG or ZOG."

# STEP 1 - TODO: write 3 examples, one for each code: ("message", "CODE")
#   ZIG = answer before tonight / ZAG = answer needed, can wait / ZOG = no answer needed
# Invent them. Never copy a message of TESTS: that would be cheating.
EXAMPLES = [
]

TESTS = [
    ("Robot 2 is smoking, what do we do", "ZIG"),
    ("BEST CLUB EVER!!!", "ZOG"),
    ("Which day is the demo in spring?", "ZAG"),
    ("We start in ten minutes and the room is locked", "ZIG"),
    ("Thank you for yesterday", "ZOG"),
    ("Can you send me the rules one day this month?", "ZAG"),
]


def build_prompt(message, examples):
    """Instruction + examples + the new message."""
    prompt = INSTRUCTION + "\n\n"
    # STEP 2 - TODO: for each (text, code) of examples, add these 2 lines to prompt:
    #   Message: the text
    #   Code: the code
    # Finish each example with an empty line: "\n\n"

    prompt = prompt + "Message: " + message + "\nCode:"
    return prompt


def clean(reply):
    """' Zig. ' -> 'ZIG'"""
    return reply.strip().strip(".").upper()


def score(ask_ai, examples):
    """Send the 6 test messages and count the right codes."""
    good = 0
    for message, expected in TESTS:
        code = clean(ask_ai(build_prompt(message, examples)))
        print("  ", message, "->", code, "( expected", expected + " )")
        # STEP 3 - TODO: if the code is the expected one, add 1 to good

    return str(good) + "/" + str(len(TESTS))


def check(condition):
    return "OK" if condition else "not yet"


demo = build_prompt("Hello", EXAMPLES)
codes = [code for text, code in EXAMPLES]
print("Test A (3 examples)       :", check(len(EXAMPLES) == 3))
print("Test B (3 different codes):", check(sorted(codes) == ["ZAG", "ZIG", "ZOG"]))
print("Test C (all in the prompt):", check(len(EXAMPLES) > 0 and all(
    "Message: " + text + "\nCode: " + code in demo for text, code in EXAMPLES)))
print("Test D (no cheating)      :", check(len(EXAMPLES) > 0 and not any(
    text == message for text, code in EXAMPLES for message, expected in TESTS)))

if input("Measure with the real AI? 12 calls (y/n) ").strip().lower() == "y":
    from my_ai import ask_ai
    print("0 example :", score(ask_ai, []))
    print("3 examples:", score(ask_ai, EXAMPLES))

# BONUS - Replace your 3 examples with 3 ZIG messages that end with "!!!".
#         What happens to "BEST CLUB EVER!!!"? Then put your good examples back.
