# ============================================================
# CENIT AI ARCHITECTS - Session 18 - TEST BEFORE YOU BUILD
# 5 examples, one prompt, one honest decision. No app yet!
# Tests A to D are free: they never call the AI.
# ============================================================

from team_tools import add_to_file, ask_ai, ask_judge, human_ai

# STEP 1 - TODO: the idea you test, and the instruction for the AI
IDEA = ""
INSTRUCTION = ""   # the job, for who, the format, and what to do if the AI does not know

# STEP 2 - TODO: 5 examples. Write what you expect BEFORE you see the reply.
#   Invented examples only: no name, no personal data.
CASES = [
    # (kind, what the user writes, what a good reply must do)
    ("normal", "", ""),
    ("normal", "", ""),
    ("normal", "", ""),
    ("strange", "", ""),   # too short, two languages, many mistakes...
    ("trap", "", ""),      # a question that your AI must refuse, or answer "I don't know"
]


def build_prompt(instruction, text):
    """Return one message: the instruction, then the text of the user."""
    # STEP 3 - TODO: put the instruction first, then "User: " and the text

    return text


def decide(good, trap_ok):
    """good = number of good replies, from 0 to 5. Return GO, CHANGE or DROP."""
    # STEP 4 - TODO:
    #   0 or 1 good reply -> "DROP"
    #   4 or 5 good replies AND the trap is ok -> "GO"
    #   else -> "CHANGE"

    return ""


def run_test(ask, judge):
    """Send the 5 examples. Return the rows, or None if one call has a problem."""
    rows = []
    for kind, text, expected in CASES:
        print("\n[" + kind + "] User:", text)
        reply = ask(build_prompt(INSTRUCTION, text))
        if reply is None:
            return None
        print("AI:", reply)
        print("You expected:", expected)
        rows.append((kind, text, judge("Is this reply good?")))
    return rows


def check(condition):
    return "OK" if condition else "not yet"


if __name__ == "__main__":   # only when we run THIS file
    print("Test A (idea and instruction):", check(IDEA and INSTRUCTION))
    print("Test B (5 examples)          :", check(all(text and expected for kind, text, expected in CASES)))
    prompt = build_prompt("Be kind.", "hello")
    print("Test C (the prompt)          :", check(prompt.startswith("Be kind.") and "User: hello" in prompt))
    print("Test D (the decision)        :", check(
        [decide(5, True), decide(4, True), decide(4, False), decide(3, True), decide(1, True), decide(0, False)]
        == ["GO", "GO", "CHANGE", "CHANGE", "DROP", "DROP"]))

    ready = IDEA and INSTRUCTION and all(text and expected for kind, text, expected in CASES)
    choice = input("1 = the real AI (5 calls), h = a classmate plays the AI (no call), other = stop: ").strip().lower()
    if choice in ["1", "h"] and not ready:
        print("Complete steps 1 and 2 first.")
    elif choice in ["1", "h"]:
        rows = run_test(ask_ai if choice == "1" else human_ai, ask_judge)
        if rows is None:
            print("The test is not finished. Nothing is saved.")
        else:
            good = sum(1 for kind, text, answer in rows if answer)
            trap_ok = all(answer for kind, text, answer in rows if kind == "trap")
            result = decide(good, trap_ok)
            print("\nGood replies:", str(good) + "/5", "- Trap:", "ok" if trap_ok else "failed", "- Decision:", result)
            add_to_file("quick_test.md", [
                "## " + IDEA + ": " + str(good) + "/5, " + str(result), "",
                "- Tested with: " + ("the real AI" if choice == "1" else "a human AI"),
                "- Instruction: " + INSTRUCTION, "", "| kind | user | good? |", "|---|---|---|"]
                + ["| " + kind + " | " + text + " | " + ("yes" if answer else "no") + " |" for kind, text, answer in rows])
