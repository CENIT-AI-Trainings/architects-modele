# ============================================================
# CENIT AI ARCHITECTS - Session 28 - THE PUBLIC APP
# Written by the role CODE, on the branch public-app.
# No key, no AI call, no history, no box to write in: nothing to steal, and nothing to keep.
# Try it: python -m streamlit run public_app.py
# ============================================================

import streamlit as st

from public_examples import EXAMPLES
from public_page import show_example, show_welcome


def find_example(title):
    """Return the example with this title, or None."""
    # STEP 1 - TODO: look at each example of EXAMPLES. The good title? Return this example
    return None


example = find_example(st.session_state.get("title"))

# STEP 2 - TODO: if example is None:
#              title = show_welcome([item["title"] for item in EXAMPLES])
#              if title is not None: keep it in st.session_state["title"], then st.rerun()
# STEP 3 - TODO: else, if show_example(example) is True:
#              st.session_state.pop("title", None), then st.rerun()
st.write("Not ready yet.")   # delete this line at the end
