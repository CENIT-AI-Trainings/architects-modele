# ============================================================
# CENIT AI ARCHITECTS - Session 26 - THE HISTORY FILE
# Written by the role CODE, on the branch history-store.
# This file saves the history on the disk and reads it again. It does not know the pages.
# ============================================================

import json
import os

HISTORY_FILE = "history.json"   # git must ignore it: look at .gitignore
MAX_ITEMS = 10                  # we keep only the last 10 results


def load_history():
    """Return the list of the items, or [] if there is no good file."""
    # STEP 1 - TODO: if the file does not exist, return []
    #   help: os.path.exists(HISTORY_FILE)
    # STEP 2 - TODO: open the file, read it with json.load(file), and return the list
    #   help: with open(HISTORY_FILE, encoding="utf-8") as file:
    # STEP 3 - TODO: a damaged file must not stop the app. Put STEP 2 in a try:
    #   except ValueError: print("Memory: the file is damaged"), then return []
    return []


def write_history(items):
    """Ready to use. Write the complete list in the file."""
    with open(HISTORY_FILE, "w", encoding="utf-8") as file:
        json.dump(items, file, ensure_ascii=False, indent=2)


def save_item(item):
    """Add one item at the end, and keep only the last MAX_ITEMS items."""
    # STEP 4 - TODO: items = load_history(), then add the item (append)
    #   then write_history() with the LAST items only
    #   help: items[-MAX_ITEMS:]


def clear_history():
    """Delete everything: write an empty list."""
    # STEP 5 - TODO: one line, with write_history()
