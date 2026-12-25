# ============================================================
# CENIT AI ARCHITECTS - Session 29 - THE IDEAS FOR A NAME
# Written by the role AI, on the branch name-ideas.
# The AI gives many ideas, very fast. It does not know if a name is free: a human looks.
# ============================================================

# STEP 1 - TODO: the rules for the AI. Say: how many names (8), how many words in a name (1 to 3),
#   easy to say and to write, no digit, no name of a person, no known brand, and ONLY the list, one name on each line
RULES = "TODO"

# STEP 4 - TODO: after python find_names.py, choose 3 finalists.
#   why = why it is good for OUR product. doubt = what can be a problem?
FINALISTS = [
    {"name": "TODO", "why": "TODO", "doubt": "TODO"},
    {"name": "TODO", "why": "TODO", "doubt": "TODO"},
    {"name": "TODO", "why": "TODO", "doubt": "TODO"},
]


def make_messages(card):
    """Return the 2 messages for the AI: the rules, then the card of the product."""
    # STEP 2 - TODO: like in ai_rules.py: {"role": "system", ...} with RULES, then {"role": "user", ...} with card
    return []


def read_names(reply):
    """Return the list of the names in the reply. The AI often adds numbers, stars or a polite sentence."""
    names = []
    # STEP 3 - TODO: for each line of reply.split("\n"):
    #   name = line.strip(" -*.)\"0123456789")
    #   if the name has 1, 2 or 3 words (len(name.split())), add it to names
    return names
