# CENIT AI ARCHITECTS - Session 11 - BUG HUNT (optional): the bad teacher
# This program builds a prompt with 3 examples, but the AI learns badly.
# The 3 tests must say OK. Find the 3 bugs, one per test.
# Free: no AI call, no key needed.

EXAMPLES = [
    ("The door is locked and we are outside", "ZIG"),
    ("Can I bring a friend next month?", "ZAG"),
    ("Great session, thanks!!!", "ZOG"),
]


def build_prompt(message, examples):
    prompt = "Sort this message. Reply with one word only: ZIG, ZAG or ZOG.\n\n"
    for i in range(len(examples) - 1):
        text, code = examples[i]
        prompt = prompt + "Message: " + code + "\nCode: " + text + "\n\n"
    prompt = prompt + "Code:" + "\nMessage: " + message
    return prompt


def check(condition):
    return "OK" if condition else "PROBLEM"


prompt = build_prompt("The robot lost a wheel", EXAMPLES)
print(prompt)
print("-----")
print("Test A (3 examples)       :", check(prompt.count("Message:") == 4))
print("Test B (message then code):", check("Code: ZIG" in prompt))
print("Test C (ends with Code:)  :", check(prompt.endswith("Code:")))
