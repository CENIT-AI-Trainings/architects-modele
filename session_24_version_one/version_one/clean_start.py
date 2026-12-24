# ============================================================
# CENIT AI ARCHITECTS - Session 24 - THE CLEAN START (ready to use)
# It makes a NEW folder with only what is in main on GitHub, and an empty Python.
# Then a person follows your README, and nothing else.
# ============================================================

import os
import subprocess
import sys
from pathlib import Path

from check_repo import git

folder = Path.home() / "clean_start"
number = 1
while folder.exists():
    number += 1
    folder = Path.home() / ("clean_start_" + str(number))

address = git("remote", "get-url", "origin")[1]
print("I copy main from GitHub...")
if subprocess.run(["git", "clone", "-q", "--branch", "main", address, str(folder)]).returncode != 0:
    print("The copy did not work. Read the message of Git, then tell your trainer.")
    sys.exit()
print("I make an empty Python...")
if subprocess.run([sys.executable, "-m", "venv", str(folder / ".venv")]).returncode != 0:
    print("The empty Python did not work. Run this program again, or tell your trainer.")
    sys.exit()
activate = folder / ".venv" / ("Scripts" if os.name == "nt" else "bin") / "activate"
print("\nStop the app if it is open (Ctrl + C). Open a NEW terminal, and copy these 2 lines:\n")
print('cd "' + folder.as_posix() + '"')
print('source "' + activate.as_posix() + '"')
print("\nNow open README.md in this folder. The team does not speak!")
