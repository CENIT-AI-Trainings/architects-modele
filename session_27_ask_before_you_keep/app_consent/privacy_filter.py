# ============================================================
# CENIT AI ARCHITECTS - Session 27 - THE PRIVACY FILTER
# Written by the role AI, on the branch privacy-filter.
# It reads the text BEFORE it goes to the AI. It is free, and it is not perfect!
# ============================================================

import re

# Ready to use: a pattern describes the form of a text
EMAIL = r"\S+@\S+\.\w+"                          # something @ something . something
PHONE = r"(?<!\d)(\+212|0)([ .-]?\d){9}(?!\d)"   # 0 or +212, then 9 digits, with or without spaces

# STEP 1 - TODO: 3 groups of words or more, in small letters. They often come before personal data.
#   for example "my name is"
PRIVATE_WORDS = []

# STEP 2 - TODO: one sentence for the user: what must they do with their text now?
WARNING = "TODO"


def find_personal(text):
    """Return the list of what we found, for example ["an e-mail"]. An empty list = nothing found."""
    found = []
    # STEP 3 - TODO: if EMAIL is in the text, add "an e-mail". The same for PHONE and "a phone number"
    #   help: if re.search(EMAIL, text):
    #   help: found.append("an e-mail")
    # STEP 4 - TODO: if one of the PRIVATE_WORDS is in the text, add "a name or a place" (one time only)
    #   help: if any(words in text.lower() for words in PRIVATE_WORDS):
    return found
