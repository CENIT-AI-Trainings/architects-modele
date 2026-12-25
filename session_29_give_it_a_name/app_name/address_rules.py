# ============================================================
# CENIT AI ARCHITECTS - Session 29 - THE RULES OF AN ADDRESS
# Written by the role CODE, on the branch address-rules.
# "Quiz Nest" is a name. "quiz-nest" is the start of an address.
# ============================================================

import unicodedata

# STEP 1 - TODO: the hosting website wants 6 to 63 characters
MINIMUM = 0
MAXIMUM = 0

# STEP 2 - TODO: 4 words or more that we never put in an address, in small letters: "cenit", "school"...
FORBIDDEN = []


def without_accents(text):
    """Ready to use. "Été" becomes "Ete"."""
    return "".join(sign for sign in unicodedata.normalize("NFD", text) if unicodedata.category(sign) != "Mn")


def make_address(name):
    """Return the start of the address for this name."""
    text = without_accents(name).lower()
    # STEP 3 - TODO: in text, replace each sign that is not a letter or a digit by a space
    #   help: text = "".join(sign if sign.isalnum() else " " for sign in text)
    # STEP 4 - TODO: put one "-" between the words
    #   help: "-".join(text.split())
    return text


def find_problems(address):
    """Return the list of problems (empty = no problem found)."""
    problems = []
    # STEP 5 - TODO: 4 checks. For each problem, problems.append("a short sentence")
    #   shorter than MINIMUM
    #   longer than MAXIMUM
    #   different from make_address(address): there is a strange sign in it
    #   one word of FORBIDDEN is in address.split("-")
    return problems
