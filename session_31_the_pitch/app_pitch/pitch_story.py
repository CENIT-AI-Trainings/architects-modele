# ============================================================
# CENIT AI ARCHITECTS - Session 31 - THE STORY OF THE PITCH
# Written by the role PRODUCT, on the branch pitch-story.
# We do not say what the app HAS. We say what it CHANGES for one person.
# ============================================================

# STEP 1 - TODO: the slide "problem". One invented person at one moment (6 words or more), then what blocks them.
#   No real name! For example "a student, the evening before a test"
MOMENT = "TODO"
PROBLEM = "TODO"

# STEP 2 - TODO: the slide "solution". One sentence, without a technical word
SOLUTION = "TODO"

# STEP 3 - TODO: the slide "value". What is different for the person AFTER the app?
VALUE = "TODO"

# STEP 4 - TODO: 2 things that we can prove. The proof = what did you see, count or test? (4 words or more)
#   help: python show_proofs.py gives the facts of your team
PROOFS = [
    {"we_say": "TODO", "proof": "TODO"},
    {"we_say": "TODO", "proof": "TODO"},
]

# STEP 5 - TODO: the slide "next". One thing that does not work yet, or that we do not know, then the next step
LIMIT = "TODO"
NEXT = "TODO"

# STEP 6 - TODO: the 5 parts of the positioning. Small pieces of a sentence, without a final point
POSITION = {"who": "TODO",         # for example "a student"
            "need": "TODO",        # for example "wants to know if a lesson is clear"
            "kind": "TODO",        # for example "a small web app"
            "result": "TODO",      # for example "gives 3 questions about the lesson"
            "other": "TODO",       # what do they use today? For example "reading the lesson again"
            "different": "TODO"}   # for example "it makes them answer"

# STEP 7 - TODO: 5 words or more, in small letters, that sound great and say nothing. For example "amazing"
EMPTY = []


def make_position(name, parts):
    """Return the 2 sentences of the positioning."""
    # STEP 8 - TODO: "For " + who + " who " + need + ", " + name + " is " + kind + " that " + result + ". Unlike " + other + ", " + different + "."
    #   help: parts["who"] gives the first part
    return ""


def find_empty(text):
    """Return the list of the empty words of this text."""
    words = text.lower().replace(",", " ").replace(".", " ").replace("!", " ").split()
    # STEP 9 - TODO: return the words that are in EMPTY
    #   help: [word for word in words if word in EMPTY]
    return []


if __name__ == "__main__":   # only when we run THIS file
    print(make_position("Our app", POSITION) or "Not yet: finish make_position().")
    for text in [MOMENT, PROBLEM, SOLUTION, VALUE, LIMIT, NEXT, "An amazing app!"]:
        print("-", text, "->", ", ".join(find_empty(text)) or "no empty word found")
