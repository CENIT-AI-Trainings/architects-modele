# ============================================================
# CENIT AI ARCHITECTS - Session 31 - THE HARD JURY
# Written by the role AI, on the branch hard-jury.
# The AI plays a jury: it helps us to prepare. It can also invent a number to make us look good: we say no.
# ============================================================

# STEP 1 - TODO: the rules for the AI (20 words or more). Say: you play a jury that listens to a team of teenagers,
#   you ask 3 hard and polite questions, one on each line, each one ends with ?, you do not write the answers
RULES = "TODO"

# STEP 5 - TODO: after python ask_jury.py, keep 3 questions and prepare your answers with the team.
#   proof = what do you show or say? (4 words or more). You do not know? Say it: "we do not know yet, we will ..."
ANSWERS = [
    {"question": "TODO", "answer": "TODO", "proof": "TODO"},
    {"question": "TODO", "answer": "TODO", "proof": "TODO"},
    {"question": "TODO", "answer": "TODO", "proof": "TODO"},
]


def make_messages(pitch):
    """Return the 2 messages for the AI: the rules, then the words of our pitch."""
    # STEP 2 - TODO: {"role": "system", ...} with RULES, then {"role": "user", ...} with "Our pitch:\n" + pitch
    return []


def read_questions(reply):
    """Return the list of the questions of the reply."""
    questions = []
    # STEP 3 - TODO: for each line of reply.split("\n"):
    #   line = line.strip(" -*.0123456789")
    #   if line ends with "?", add it to questions          help: line.endswith("?")
    return questions


def find_numbers(text):
    """Ready to use. "87% in 2 weeks" gives ["87", "2"]"""
    return "".join(letter if letter.isdigit() else " " for letter in text).split()


def find_new_numbers(text, known):
    """Return the numbers of text that are NOT in known: nobody gave them, so somebody invented them."""
    new = []
    # STEP 4 - TODO: for each number of find_numbers(text): if it is not in find_numbers(known) and not in new, add it to new
    return new


if __name__ == "__main__":   # only when we run THIS file
    print(read_questions("Hello!\n1. Who is it for?\n2. Why you?"))
    print(find_new_numbers("87% of 4 users love it", "4 users tried it"), "<- we must see 87 only")
