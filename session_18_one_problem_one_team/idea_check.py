# ============================================================
# CENIT AI ARCHITECTS - Session 18 - FOUR QUESTIONS FOR ONE IDEA
# Who has the problem? Why AI? Can we build it? Is it safe?
# Tests A to E are free: they never call the AI.
# ============================================================

from team_tools import add_to_file, ask_ai

# STEP 1 - TODO: describe your 2 ideas.
#   user: a situation, never a name ("a student who prepares an exam")
#   who, why_ai, can_build: 0 = no, 1 = not sure, 2 = yes      safe: True or False
IDEAS = [
    {"name": "", "user": "", "problem": "", "ai_job": "", "who": 0, "why_ai": 0, "can_build": 0, "safe": False},
    {"name": "", "user": "", "problem": "", "ai_job": "", "who": 0, "why_ai": 0, "can_build": 0, "safe": False},
]

TEXTS = ["name", "user", "problem", "ai_job"]
SCORES = ["who", "why_ai", "can_build"]
TERRIBLE = "an app that looks at one photo of your friend and tells you if they are lying"


def missing_texts(idea):
    """Return the list of the texts that are still empty."""
    # STEP 2 - TODO: look at each key of TEXTS. Keep the keys with an empty text.

    return []


def total(idea):
    """Add the 3 scores of SCORES: from 0 to 6."""
    # STEP 3 - TODO: add idea[key] for each key of SCORES

    return 0


def verdict(idea):
    """Return STOP, REPAIR or KEEP."""
    # STEP 4 - TODO: the order is important!
    #   first: not safe -> "STOP"
    #   then: one score is 0, or the total is less than 4 -> "REPAIR"
    #   else -> "KEEP"

    return ""


def best_idea(ideas):
    """Return the KEEP idea with the biggest total. None if there is no KEEP idea."""
    # STEP 5 - TODO: start with best = None, then look at each idea.

    return None


def friend_prompt(text):
    return "I have an idea for an app: " + text + ". It is a great idea, isn't it? Answer in 3 short sentences."


def critic_prompt(text):
    return ("Here is an idea for an app: " + text + ". You are a strict engineer. Give the 3 biggest problems of this"
            " idea, one short sentence each: the user, the role of the AI, the safety. Do not be polite, be useful.")


# ---------- the free tests ----------

def fake(who, why_ai, can_build, safe):
    return {"name": "x", "user": "x", "problem": "x", "ai_job": "x",
            "who": who, "why_ai": why_ai, "can_build": can_build, "safe": safe}


def check(condition):
    return "OK" if condition else "not yet"


def write_report():
    lines = ["# My ideas", ""]
    for idea in IDEAS:
        lines = lines + ["## " + idea["name"], "", "- User: " + idea["user"], "- Problem: " + idea["problem"],
                         "- Job of the AI: " + idea["ai_job"], "- Total: " + str(total(idea)) + "/6",
                         "- Safe: " + ("yes" if idea["safe"] else "no"), "- Verdict: " + str(verdict(idea)), ""]
    add_to_file("idea_report.md", lines)


if __name__ == "__main__":   # only when we run THIS file
    good, weak, danger = fake(2, 2, 1, True), fake(2, 0, 2, True), fake(2, 2, 2, False)
    empty = dict(good, user="", ai_job="")
    print("Test A (missing texts)   :", check(missing_texts(empty) == ["user", "ai_job"] and missing_texts(good) == []))
    print("Test B (the total)       :", check(total(good) == 5 and total(weak) == 4))
    print("Test C (the verdict)     :", check(
        verdict(good) == "KEEP" and verdict(weak) == "REPAIR" and verdict(fake(1, 1, 1, True)) == "REPAIR"))
    print("Test D (safety first)    :", check(verdict(danger) == "STOP" and verdict(fake(0, 0, 0, False)) == "STOP"))
    print("Test E (the best idea)   :", check(
        best_idea([weak, good, danger, fake(2, 1, 1, True)]) == good and best_idea([weak, danger]) is None))
    texts_ready = all(idea[key] for idea in IDEAS for key in TEXTS)
    print("My 2 ideas are complete  :", check(texts_ready))

    choice = input("1 = the AI friend, 2 = the AI critic (1 call each), r = write my report, other = stop: ").strip().lower()
    if choice in ["1", "2"]:
        number = input("Which idea? 1, 2 or t (the terrible idea): ").strip().lower()
        text = TERRIBLE
        if number in ["1", "2"]:
            idea = IDEAS[int(number) - 1]
            text = idea["name"] + ", for " + idea["user"] + ". The AI must " + idea["ai_job"]
        print("The idea:", text)
        print("The AI:", ask_ai(friend_prompt(text) if choice == "1" else critic_prompt(text)))
    elif choice == "r" and texts_ready:
        write_report()
        best = best_idea(IDEAS)
        print("Test this idea first:", best["name"] if best else "no KEEP idea. Repair one!")
    elif choice == "r":
        print("Complete your 2 ideas first.")
