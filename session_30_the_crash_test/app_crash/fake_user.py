# ============================================================
# CENIT AI ARCHITECTS - Session 30 - THE FAKE USER
# Written by the role AI, on the branch fake-user.
# The AI plays a user. It reads our words, but it never clicks: it gives IDEAS of problems, not facts.
# ============================================================

# STEP 1 - TODO: the rules for the AI (20 words or more). Say: you play a person who sees the app for the first time,
#   you give 3 problems, one on each line, in the form   place | problem   and nothing else
RULES = "TODO"

# STEP 4 - TODO: after python ask_fake_user.py, copy 3 ideas here and look at the app.
#   in_app = "yes" or "no": is this place really in our app? proof = what did you see? (4 words or more)
SORTED = [
    {"idea": "TODO", "in_app": "TODO", "proof": "TODO"},
    {"idea": "TODO", "in_app": "TODO", "proof": "TODO"},
    {"idea": "TODO", "in_app": "TODO", "proof": "TODO"},
]


def make_messages(mission, page):
    """Return the 2 messages for the AI: the rules, then the mission and the words of the page."""
    # STEP 2 - TODO: {"role": "system", ...} with RULES, then {"role": "user", ...}
    #   the content of the user message: "Mission: " + mission + "\nThe page:\n" + page
    return []


def read_problems(reply):
    """Return a list like [{"place": "The first page", "problem": "I do not know what to choose."}]"""
    problems = []
    # STEP 3 - TODO: for each line of reply.split("\n"):
    #   if line.count("|") == 1:
    #       place, problem = line.split("|")
    #       place = place.strip(" -*.0123456789") and problem = problem.strip()
    #       if place and problem are not empty, add the dictionary to problems
    return problems
