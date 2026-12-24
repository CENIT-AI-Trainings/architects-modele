# CENIT AI ARCHITECTS - Session 24 - THE BET
# 3 remarks about text_problem(), in the style of an AI (written by CENIT). Which ones are true?
#   1. An empty text is accepted.
#   2. A text of exactly 150 words is refused.
#   3. The word "text" could be a longer name.
# Vote first. Then run this program: python bet_program.py


def text_problem(text):
    if len(text.split()) > 150:
        return "Your text is too long."
    return ""


for name, text in [("an empty text", ""), ("150 words", "word " * 150), ("151 words", "word " * 151)]:
    print(name, "->", text_problem(text) or "accepted")
