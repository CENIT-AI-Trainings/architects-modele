# ============================================================
# CENIT AI ARCHITECTS - Session 26 - THE HISTORY PAGE
# Written by the role PRODUCT, on the branch history-page.
# This file only shows the list it receives. It does not know the file on the disk.
# ============================================================

import streamlit as st

# STEP 1 - TODO: the words of YOUR product. No technical words: no "file", no "JSON".
TITLE = "TODO"         # the title of the page
WHAT_WE_KEEP = "TODO"  # what does the app keep, and how many? The user must know it
EMPTY = "TODO"         # there is nothing yet: what can the user do?
BACK = "TODO"          # the button to go back
CLEAR = "TODO"         # the button to delete everything


def show_history(items):
    """Show the page. Return "back" or "clear" after a click, or None before the click."""
    st.title(TITLE)
    st.caption(WHAT_WE_KEEP)

    # STEP 2 - TODO: if the list is empty, st.info(EMPTY)

    # STEP 3 - TODO: for each item, the NEWEST first: its date, its subject and its reply
    #   help: for item in reversed(items):
    #   help: st.subheader(item["subject"]), st.caption(item["date"]), st.write(item["reply"])

    # STEP 4 - TODO: two buttons. A click on BACK returns "back", a click on CLEAR returns "clear"
    #   help: if st.button(BACK):

    return None
