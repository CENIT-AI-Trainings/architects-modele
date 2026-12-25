# ============================================================
# CENIT AI ARCHITECTS - Session 27 - THE PAGE OF THE QUESTION
# Written by the role PRODUCT, on the branch consent-page.
# The user reads this page BEFORE we keep something. Short, honest, no technical words.
# ============================================================

import streamlit as st

# STEP 1 - TODO: the words of YOUR product
TITLE = "TODO"      # a question, for example "Can we keep your results?"
WHAT = "TODO"       # what do we keep? Say also what we do NOT keep
WHY = "TODO"        # why is it useful for the user?
HOW_LONG = "TODO"   # how long, or how many? How can the user delete it?
SENT = "TODO"       # yes or no, the text goes to an AI, outside of our app: say it
YES = "TODO"        # the first button, 4 words maximum
NO = "TODO"         # the second button, 4 words maximum. No is as easy as yes!


def show_consent():
    """Show the question. Return "yes" or "no" after a click, or None before the click."""
    st.title(TITLE)

    # STEP 2 - TODO: show the 4 sentences: WHAT, WHY, HOW_LONG and SENT
    #   help: st.write(WHAT)

    # STEP 3 - TODO: two buttons, the same size. YES returns "yes", NO returns "no"
    #   help: if st.button(YES):

    return None
