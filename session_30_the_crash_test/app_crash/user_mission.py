# ============================================================
# CENIT AI ARCHITECTS - Session 30 - THE MISSION OF THE USER
# Written by the role PRODUCT, on the branch user-mission.
# Every user gets the same mission, with the same words. Then we can compare.
# ============================================================

# STEP 1 - TODO: what do you say first? 3 ideas: we test the app and not you, you can stop at any time, we do not write your name
HELLO = "TODO"

# STEP 2 - TODO: a small story and a goal (8 words or more).
#   Do NOT say how to do it: no "click", no "button", no "menu", no "press"
MISSION = "TODO"

# STEP 3 - TODO: what must we SEE to say "they did it"? One sentence, a fact
DONE = "TODO"

# STEP 4 - TODO: 3 open questions, for the end. For example "What did you ...?" or "Where did you ...?"
QUESTIONS = ["TODO", "TODO", "TODO"]

# STEP 5 - TODO: 5 words or more, in small letters, that push the user to a nice answer. For example "easy"
PRAISE = []

YES_NO = ["do", "does", "did", "is", "are", "was", "were", "can", "could", "would", "will", "have", "has"]


def find_traps(question):
    """Return the list of the problems of this question (empty = no problem found)."""
    words = question.lower().replace("?", " ").replace(",", " ").replace(".", " ").split()
    traps = []
    # STEP 6 - TODO: if the first word is in YES_NO, add "yes or no question"
    #   help: if words and words[0] in YES_NO:
    # STEP 7 - TODO: if one word of the question is in PRAISE, add "it pushes the user"
    #   help: if any(word in PRAISE for word in words):
    return traps


if __name__ == "__main__":   # only when we run THIS file
    for question in QUESTIONS + ["Did you like our easy app?"]:
        print(question, "->", ", ".join(find_traps(question)) or "no problem found")
