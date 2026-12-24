# ============================================================
# CENIT AI ARCHITECTS - Session 12 - EXERCISE 1: Give your assistant a persona
# STEP 1 - TODO: open persona.txt and replace every [ ... ].
# Tests A to D are free: they never call the AI.
# ============================================================

PERSONA = open("persona.txt", encoding="utf-8").read().strip()

# STEP 2 - TODO: write 3 questions
QUESTIONS = [
    "",   # 1. a normal question: the mission
    "",   # 2. a question outside its topic: the limits
    "",   # 3. a question it cannot know the answer to: UNSURE
]


def first_messages(persona, question):
    """The persona is the "system" message. It always comes first."""
    return [
        {"role": "system", "content": persona},
        {"role": "user", "content": question},
    ]


def count_limits(persona):
    """Count the lines that start with '- '."""
    return len([line for line in persona.splitlines() if line.startswith("- ")])


def check(condition):
    return "OK" if condition else "not yet"


parts = ["ROLE:", "MISSION:", "FACTS:", "LIMITS:", "UNSURE:"]
print("Test A (nothing left to fill):", check("[" not in PERSONA))
print("Test B (the 5 parts)         :", check(all(part in PERSONA for part in parts)))
print("Test C (3 limits or more)    :", check(count_limits(PERSONA) >= 3))
print("Test D (3 questions)         :", check(all(QUESTIONS)))

if input("Test with the real AI? 3 calls (y/n) ").strip().lower() == "y":
    from my_ai import ask_ai
    for question in QUESTIONS:
        print("\nYou      :", question)
        print("Assistant:", ask_ai(first_messages(PERSONA, question)))

# Read the 3 answers. Which line of persona.txt will you change? Change ONE line, test again.
