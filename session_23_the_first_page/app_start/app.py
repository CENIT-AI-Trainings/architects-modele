# ============================================================
# CENIT AI ARCHITECTS - Session 23 - THE PATH OF THE APP
# Written by the role CODE, on the branch app-path.
# This file links the pages and the AI. Open the app with:
#     python -m streamlit run app.py
# ============================================================

import streamlit as st

from ai_part import get_reply
from start_page import show_start_page

MAX_WORDS = 150


def text_problem(text):
    """Return the message for the user if we cannot use the text, or "" if the text is good."""
    # STEP 1 - TODO:
    #   an empty text, or only spaces  -> return a message with the word "empty"
    #   more than MAX_WORDS words      -> return a message with the word "long"
    #   help: text.split() is the list of the words. An empty text has 0 words.
    return ""


def send(text):
    """After the click: check the text, ask the AI part, and keep the reply."""
    # STEP 2 - TODO: problem = text_problem(text)
    #   if there is a problem: st.warning(problem), then return   (we do not call the AI!)

    reply = get_reply(text)
    # STEP 3 - TODO: if reply is None: st.error("The AI does not answer. Try again in one minute."), then return

    st.session_state["reply"] = reply   # Streamlit reads this file again after each click: here, it remembers
    st.rerun()


def show_result_page():
    """Ready to use. Show the reply and a way back."""
    st.title("Your result")
    st.write(st.session_state["reply"])
    st.caption("The AI can make mistakes. Check the answer.")
    if st.button("Start again"):
        del st.session_state["reply"]
        st.rerun()


if "reply" in st.session_state:
    show_result_page()
else:
    user_text = show_start_page()
    if user_text is not None:
        send(user_text)
