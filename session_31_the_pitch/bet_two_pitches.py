# CENIT AI ARCHITECTS - Session 31 - THE BET
# Two pitches for the same invented app. Each one gives 6 ideas. Which one do you remember better?
# Vote first. Then ONE person runs it and reads aloud, the others only listen: python bet_two_pitches.py

PITCHES = {"A": ["an app with 3 buttons", "written in Python", "it uses an AI model", "it has a history page", "a blue design", "it runs in a browser"],
           "B": ["Sunday evening, 9 o'clock", "a test tomorrow, and a long lesson", "they read it 4 times", "they still do not know if they are ready",
                 "the app asks 3 questions", "after 5 minutes, they know what to read again"]}

for name, ideas in PITCHES.items():
    input("\nPitch " + name + ". Press Enter, then read it aloud, slowly, one time. ")
    print("   " + ". ".join(idea[0].upper() + idea[1:] for idea in ideas) + ".")
input("\nHide the screen. Everybody counts back from 40, by 3: 40, 37, 34... to 1. Then press Enter. ")
print("\nWithout looking: each person writes what they remember, 1 minute. Then we look together.")
input("Press Enter to see the ideas. ")
for name, ideas in PITCHES.items():
    print("\nPitch", name)
    for number, idea in enumerate(ideas, 1):
        print("  " + str(number) + ".", idea)
found = {}
for name in PITCHES:
    text = input("\nHow many ideas of pitch " + name + " did the group remember, for all the people together? ").strip()
    found[name] = int(text) if text.isdigit() else 0
print("\nYour group remembered: A =", found["A"], "- B =", found["B"])
print("It is YOUR result, with few people, and B came last: that can help B. It does not prove a law.")
print("Now the real question: after A, do you know WHO needs this app?")
