# ============================================================
# CENIT AI ARCHITECTS - Session 18 - CHECK YOUR PROJECT CARD (ready to use)
# It looks for empty lines. It cannot tell you if your project is good!
# ============================================================

with open("project_card.md", encoding="utf-8") as file:
    text = file.read()

lines = [line[2:] for line in text.splitlines() if line.startswith("- ") and ":" in line]
empty = [line.split(":")[0] for line in lines if not line.split(":", 1)[1].strip()]
result = [line.split(":", 1)[1] for line in lines if line.startswith("Result of our quick test")]

print("Lines complete:", str(len(lines) - len(empty)) + "/" + str(len(lines)))
for name in empty:
    print("  still empty:", name)
if len(lines) < 13:
    print("Some lines are missing. Keep the 13 lines of the card.")
if result and result[0].strip() and not any(letter.isdigit() for letter in result[0]):
    print("Your test result needs a number, for example 4/5.")
if "sk-or-" in text:
    print("DANGER: there is a key in this file. Delete it and tell your trainer.")
if len(lines) >= 13 and not empty:
    print("The card is complete. Now read it to somebody: do they understand?")
