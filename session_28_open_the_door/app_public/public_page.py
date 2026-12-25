# ============================================================
# CENIT AI ARCHITECTS - Session 28 - THE PUBLIC PAGES
# Written by the role PRODUCT, on the branch public-page.
# A stranger reads these pages. They do not know you, and you are not there to explain.
# ============================================================

import streamlit as st

# STEP 1 - TODO: the words of YOUR product. No name of a person, no name of a school!
NAME = "TODO"      # the name of the product
PROMISE = "TODO"   # one sentence: for who, and what do they get?
DEMO = "TODO"      # say that it is a demo, and that the replies of the AI are saved
CARE = "TODO"      # say that an AI can make a mistake
CHOOSE = "TODO"    # what must the visitor do now?
BACK = "TODO"      # the button to go back, 4 words maximum

# Ready to use: who wrote the reply? We never say "AI" when it is a classmate
SOURCES = {"ai": "Written by an AI, then saved and checked by our team.",
           "classmate": "Written by a classmate who played the AI, then checked by our team."}


def show_welcome(titles):
    """Show the first page. Return the title of the example after a click, or None."""
    st.title(NAME)
    # STEP 2 - TODO: show PROMISE, DEMO and CHOOSE
    #   help: st.write(PROMISE)

    # STEP 3 - TODO: one button for each title. After a click, return this title
    #   help: for title in titles:
    #   help:     if st.button(title):

    return None


def show_example(example):
    """Show one example. Return True after a click on the button BACK."""
    st.title(example["title"])
    # STEP 4 - TODO: show the text, the reply, who wrote it, and CARE
    #   help: st.write(example["text"])
    #   help: st.caption(SOURCES[example["source"]])

    # STEP 5 - TODO: the button BACK. st.button(...) already gives True or False
    #   help: return st.button(BACK)
    return False
