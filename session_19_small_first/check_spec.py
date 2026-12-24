# ============================================================
# CENIT AI ARCHITECTS - Session 19 - CHECK YOUR SPECIFICATION (ready to use)
# First our code looks for empty lines and vague words. It is free.
# Then the AI can play the stranger: it asks what it did not understand.
# ============================================================

from team_tools import ask_ai

VAGUE = ["everybody", "everything", "etc", "some things", "quickly", "beautiful", "smart", "easy"]

with open("spec.md", encoding="utf-8") as file:
    text = file.read()

lines = [line[2:] for line in text.splitlines() if line.startswith("- ") and ":" in line]
empty = [line.split(":")[0] for line in lines if not line.split(":", 1)[1].strip()]

print("Lines complete:", str(len(lines) - len(empty)) + "/" + str(len(lines)))
for name in empty:
    print("  still empty:", name)
if len(lines) < 20:
    print("Some lines are missing. Keep the 20 lines of the page.")
for line in lines:
    for word in VAGUE:
        if word in line.split(":", 1)[1].lower().replace(",", " ").replace(".", " ").split() or (" " in word and word in line.lower()):
            print("  vague word:", word, "->", line.split(":")[0], "(can you be more exact?)")
if "sk-or-" in text:
    print("DANGER: there is a key in this file. Delete it and tell your trainer.")
elif len(lines) >= 20 and not empty:
    choice = input("The page is complete. 1 = the AI plays the stranger (1 call), other = stop: ").strip()
    if choice == "1":
        print(ask_ai("You are a new developer. You must build the product of this page, and you cannot speak to the team."
                     " Ask the 3 most important questions that the page does not answer. One short line each.\n\n" + text))
        print("Choose one question. Answer it IN the page, not with your voice.")
