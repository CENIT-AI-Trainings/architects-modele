# ============================================================
# CENIT AI ARCHITECTS - Session 27 - THE CHOICE OF THE USER
# Written by the role CODE, on the branch consent-store.
# No answer = we keep nothing. The yes of one visit is not the yes of the next visitor:
# so the choice stays in session_state, and we ask again at each visit.
# ============================================================

import streamlit as st

from history_store import clear_history


def has_answered():
    """True if the user clicked on yes or no."""
    # STEP 1 - TODO: is "choice" in st.session_state?
    return False


def can_keep():
    """True ONLY if the user said yes."""
    # STEP 2 - TODO: compare st.session_state.get("choice") and "yes"
    return False


def set_choice(answer):
    """Remember the answer: "yes" or "no"."""
    # STEP 3 - TODO: write the answer in st.session_state["choice"]
    # STEP 4 - TODO: if the answer is "no", delete what we kept: clear_history()


def ask_again():
    """Forget the answer: the user can change their mind."""
    # STEP 5 - TODO: st.session_state.pop("choice", None)
