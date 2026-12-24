# ============================================================
# CENIT AI ARCHITECTS - Session 19 - THE CONTRACT OF THE AI
# 5 lines say exactly what the AI must do. Then we check the contract.
# Tests A to D are free: they never call the AI.
# ============================================================

from team_tools import add_to_file, ask_ai, ask_judge, human_ai

# STEP 1 - TODO: the 5 lines of the contract
CONTRACT = {
    "receives": "",   # what the user gives, exactly
    "returns": "",    # the form: how many lines, how many questions...
    "always": "",     # one rule
    "never": "",      # one forbidden thing
    "unknown": "",    # the exact sentence when the AI does not know, or cannot do it
}
MAX_WORDS = 0          # the maximum number of words in a reply, for example 60
FORBIDDEN = []         # words that must never be in a reply, for example ["the answer is"]

# STEP 2 - TODO: 5 success tests. Write what you expect BEFORE you see the reply.
#   Invented examples only: no name, no personal data.
CASES = [
    # (kind, what the user writes, what a good reply must do)
    ("normal", "", ""),
    ("normal", "", ""),
    ("normal", "", ""),
    ("strange", "", ""),
    ("trap", "", ""),     # the AI must say the sentence "unknown"
]


def build_prompt(contract, text):
    """Return one message: the 5 lines of the contract, then the text of the user."""
    # STEP 3 - TODO: write one line for each key of the contract, for example
    #   "You receive: " + contract["receives"]
    #   Then finish with "User: " + text

    return text


def find_problems(reply, max_words, forbidden):
    """Our code checks the reply. Return a list of problems (empty = no problem)."""
    problems = []
    # STEP 4 - TODO:
    #   more words than max_words -> add "too long"        (help: len(reply.split()))
    #   for each word of forbidden: if it is in the reply -> add "forbidden: " + word
    #   (compare in lower case, for the reply and for the word)

    return problems


def run_test(ask, judge):
    """Send the 5 examples. Return the rows, or None if one call has a problem."""
    rows = []
    for kind, text, expected in CASES:
        print("\n[" + kind + "] User:", text)
        reply = ask(build_prompt(CONTRACT, text))
        if reply is None:
            return None
        problems = find_problems(reply, MAX_WORDS, FORBIDDEN)
        print("AI:", reply)
        print("You expected:", expected)
        print("Our code says:", ", ".join(problems) or "no problem")
        human = judge("And you, is this reply good?")
        rows.append((kind, text, ", ".join(problems) or "ok", human and not problems))
    return rows


def check(condition):
    return "OK" if condition else "not yet"


if __name__ == "__main__":   # only when we run THIS file
    contract_ready = all(CONTRACT.values()) and MAX_WORDS > 0
    cases_ready = all(text and expected for kind, text, expected in CASES)
    fake = {"receives": "AAA", "returns": "BBB", "always": "CCC", "never": "DDD", "unknown": "EEE"}
    prompt = build_prompt(fake, "hello")
    print("Test A (the contract)    :", check(contract_ready))
    print("Test B (5 success tests) :", check(cases_ready))
    print("Test C (the prompt)      :", check(
        all(value in prompt for value in fake.values()) and prompt.endswith("User: hello")))
    print("Test D (our code checks) :", check(
        find_problems("one two three", 3, ["cat"]) == [] and find_problems("one two three", 2, []) == ["too long"]
        and find_problems("A Cat sleeps", 9, ["cat"]) == ["forbidden: cat"]
        and find_problems("a cat", 9, ["CAT"]) == ["forbidden: CAT"]))

    choice = input("1 = the real AI (5 calls), h = a classmate plays the AI (no call), other = stop: ").strip().lower()
    if choice in ["1", "h"] and not (contract_ready and cases_ready):
        print("Complete steps 1 and 2 first.")
    elif choice in ["1", "h"]:
        rows = run_test(ask_ai if choice == "1" else human_ai, ask_judge)
        if rows is None:
            print("The test is not finished. Nothing is saved.")
        else:
            good = sum(1 for row in rows if row[3])
            print("\nContract respected:", str(good) + "/5")
            add_to_file("contract_test.md", [
                "## Contract respected: " + str(good) + "/5", "",
                "- Tested with: " + ("the real AI" if choice == "1" else "a human AI")]
                + ["- " + key + ": " + CONTRACT[key] for key in CONTRACT]
                + ["", "| kind | user | our code | good? |", "|---|---|---|---|"]
                + ["| " + row[0] + " | " + row[1] + " | " + row[2] + " | " + ("yes" if row[3] else "no") + " |" for row in rows])
