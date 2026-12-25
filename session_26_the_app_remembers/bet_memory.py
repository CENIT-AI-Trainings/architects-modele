# CENIT AI ARCHITECTS - Session 26 - THE BET
# We close the app, then we open it again. What is still there?
#   1. The reply on the page   2. The text in the box   3. The lines of calls.txt   4. The session_state
# Vote first. Then run: python bet_memory.py
# It opens a very small app two times, in a temporary folder. Free: no AI call.

import subprocess
import sys
import tempfile
from pathlib import Path


def small_app(word):
    """This app remembers a word in two places: in Python, and in a file."""
    memory = []                      # like the page, the box and session_state
    memory.append(word) if word else None
    with open("notes.txt", "a", encoding="utf-8") as file:   # like calls.txt
        file.write(word + "\n" if word else "")
    print("   in the memory of the program:", memory or "nothing")
    print("   in the file:                 ", Path("notes.txt").read_text(encoding="utf-8").split() or "nothing")


if len(sys.argv) > 1:
    small_app(sys.argv[1].strip())
else:
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as folder:
        for title, word in [("The app is open. The user writes: Hello", "Hello"), ("We open the app again", " ")]:
            print(title, flush=True)
            subprocess.run([sys.executable, str(Path(__file__).resolve()), word], cwd=folder)
            input("The app is closed now. Press Enter. ")
