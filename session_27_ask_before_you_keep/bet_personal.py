# CENIT AI ARCHITECTS - Session 27 - THE BET
# Is it personal data?  1. A voice message   2. The weather   3. "The goalkeeper of our team"   4. The first name Sam
# Vote first. Then run: python bet_personal.py
# All these people are INVENTED. Personal data = information about a person we can recognise.

SCHOOL = [("Sam", "class 2A", "no team"), ("Sam", "class 2B", "goalkeeper"), ("Lina", "class 2B", "striker"),
          ("Adam", "class 2A", "striker"), ("Nour", "class 2B", "no team"), ("Yanis", "class 2A", "defender")]


def who(*clues):
    """How many people have all these clues?"""
    return len([person for person in SCHOOL if all(clue in person for clue in clues)])


print("Our small invented school:", len(SCHOOL), "people.\n")
for clues in [("Sam",), ("Sam", "class 2B"), ("class 2B",), ("goalkeeper",)]:
    number = who(*clues)
    print(" + ".join(clues).ljust(16), "->", number, "person: we know who it is!" if number == 1 else "people: we are not sure")
    input("   Next clue: press Enter. ")
print("No name, but one person only: it is personal data too.")
print("A voice can also be recognised. The weather speaks about nobody.")
