# ============================================================
# CENIT AI ARCHITECTS - Session 23 - THE START PAGE
# Written by the role PRODUCT, on the branch start-page.
# This file only shows the page. It does not know the AI.
# ============================================================

import streamlit as st

# STEP 1 - TODO: the words of YOUR product (look at README.md and at your screens)
TITLE = "TODO"
HELP = "TODO"     # one sentence: what must the user do here?
BUTTON = "TODO"   # a verb, for example "Ask me questions"


def show_start_page():
    """Show the page. Return the text of the user after a click, or None before the click."""
    st.title(TITLE)
    st.write(HELP)
    # STEP 2 - TODO: a box to write in. Put its result in the variable text
    #   help: text = st.text_area("Your text")

    # STEP 3 - TODO: if the user clicks on the button, return text
    #   help: st.button(BUTTON) is True only just after the click

    return None
