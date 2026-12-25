# ============================================================
# CENIT AI ARCHITECTS - Session 26 - DAMAGE THE HISTORY (ready to use)
# d = damage the file of the history, r = repair it. Free: no AI call.
# Between the two, open your app: it must still work.
# ============================================================

from pathlib import Path

HERE = Path(__file__).resolve().parent
FILE = HERE / "history.json"
COPY = HERE / "history_copy.json"   # git ignores it too: history*.json

if __name__ == "__main__":   # only when we run THIS file
    choice = input("d = damage the file, r = repair it: ").strip().lower()
    if choice == "d" and COPY.exists():
        print("It is already damaged. Choose r first.")
    elif choice == "d" and FILE.exists() and FILE.stat().st_size > 20:
        data = FILE.read_bytes()
        COPY.write_bytes(data)
        FILE.write_bytes(data[:len(data) // 2])
        print("Half of the file is gone. Open your app and look at the history.")
    elif choice == "d":
        print("The history is empty. Use your app first, then come back.")
    elif choice == "r" and COPY.exists():
        COPY.replace(FILE)
        print("Repaired: the old history is back.")
    else:
        print("Nothing to repair.")
