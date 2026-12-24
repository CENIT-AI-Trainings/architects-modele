# ============================================================
# CENIT AI ARCHITECTS - Session 21 - CHECK OUR DESIGN FOLDER (ready to use)
# Free: no AI call. It says what is missing. Then it can make the .zip file.
# You do not need to change this file.
# ============================================================

import os
import zipfile

FILES = {
    "spec.md": "our specification (session 19)",
    "my_journey.md": "the journey of the user (session 20)",
    "screens.png": "our 4 screens (session 20)",
    "final_result.png": "the result screen with a real reply (exercise 1)",
    "team_plan.md": "the plan of the team (exercise 2)",
    "go_or_no_go.md": "the answer of the client (end of the session)",
    "final_screens.py": "my own code",
    "team_plan.py": "my own code",
}
ZIP = "design_folder.zip"


def look(name):
    """Return the state of one file."""
    if not os.path.exists(name):
        return "MISSING"
    if name.endswith(".png"):
        return "OK"
    with open(name, encoding="utf-8", errors="replace") as file:
        text = file.read()
    if "sk-or-" in text:
        return "STOP! There is a key inside. Delete it and tell your trainer."
    empty = [line for line in text.split("\n") if line.startswith("- ") and line.strip().endswith(":")]
    if name.endswith(".md") and empty:
        return str(len(empty)) + " line(s) still empty"
    return "OK"


if __name__ == "__main__":   # only when we run THIS file
    states = {name: look(name) for name in FILES}
    for name in FILES:
        print(name.ljust(18), states[name].ljust(9), "<-", FILES[name])
    if any(state.startswith("STOP") for state in states.values()):
        print("No .zip: remove the key first.")
    else:
        not_ready = [name for name in states if states[name] != "OK"]
        print("\nOur folder is complete!" if not not_ready else "\nTo finish: " + ", ".join(not_ready))
        if input("z = make the .zip now, other = stop: ").strip().lower() == "z":
            with zipfile.ZipFile(ZIP, "w") as folder:
                for name in FILES:
                    if os.path.exists(name):
                        folder.write(name)
            print("Saved:", ZIP)
