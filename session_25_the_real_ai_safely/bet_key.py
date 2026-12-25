# CENIT AI ARCHITECTS - Session 25 - THE BET
# Where is a key safe?  1. In the code   2. In a secret of the codespace   3. In the README   4. In a picture
# Vote first. Then run: python bet_key.py
# The key below is FAKE. The program works in a temporary folder, and deletes it at the end.

import subprocess
import tempfile
from pathlib import Path

FAKE_KEY = "FAKE-KEY-FOR-THE-BET"


def git(*words):
    who = ["-c", "user.name=Bet", "-c", "user.email=bet@users.noreply.github.com"]
    return subprocess.run(["git", *who, *words], cwd=folder, capture_output=True, text=True).stdout


with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as folder:
    file = Path(folder) / "app.py"
    git("init", "-q")
    file.write_text('KEY = "' + FAKE_KEY + '"\n')
    git("add", "."), git("commit", "-qm", "Add the key")
    file.write_text('KEY = ""\n')
    git("add", "."), git("commit", "-qm", "Oops, remove the key")
    print("The file today:   ", file.read_text().strip())
    input("Is the key gone? Vote, then press Enter. ")
    print("\nThe history of the file:")
    print("\n".join(line for line in git("log", "-p", "--format=* %s").split("\n") if line[:5] in ["* Add", "* Oop"] or "KEY" in line))
