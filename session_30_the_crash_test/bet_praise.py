# CENIT AI ARCHITECTS - Session 30 - THE BET
# 5 invented users tried an app. The mission: "Find the 3 questions about the desert."
# All of them said something nice. How many did it ALONE? Vote first. Then run: python bet_praise.py

USERS = [("It is super!", "read the first page, then closed the app", "no"),
         ("Very nice colours.", "opened the desert and read the 3 questions", "alone"),
         ("I love it!", "opened another lesson and stopped there", "no"),
         ("It is easy.", "asked a friend where to go, then found it", "help"),
         ("Good job!", "tried 3 times, then found the 3 questions", "alone")]

for number, (words, action, end) in enumerate(USERS, 1):
    print("User", number, "said:", words)
    input("   What did they DO? Press Enter. ")
    print("   They " + action + ". Alone?", "YES" if end == "alone" else "no")
alone = sum(1 for user in USERS if user[2] == "alone")
print("\nNice words:", len(USERS), "of", len(USERS), "- Did it alone:", alone, "of", len(USERS))
print("People are kind. We listen to what they say, and we believe what they do.")
