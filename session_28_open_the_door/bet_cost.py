# CENIT AI ARCHITECTS - Session 28 - THE BET
# Our app is public, with the real AI inside. A stranger clicks 100 times. Who pays?
# Vote first. Then run: python bet_cost.py
# No AI call. The price is INVENTED, to make the calculation easy.

PRICE = 0.001     # dollars for one click (invented)
CREDIT = 10       # dollars on the key


def cost(clicks):
    """The price of these clicks, in dollars."""
    return round(clicks * PRICE, 3)


print("The owner of the key pays. Always.\n")
for who, clicks in [("You try the app", 5), ("A stranger clicks", 100), ("A class of 30 plays", 30 * 20), ("A video talks about you", 5000)]:
    print(who.ljust(25), str(clicks).rjust(6), "clicks ->", cost(clicks), "dollars")
    input("   Next: press Enter. ")
minutes = CREDIT / PRICE / 10 / 60
print("A robot makes 10 clicks per second. Our", CREDIT, "dollars are finished in", round(minutes), "minutes.")
print("With saved replies: 0 dollars, for 5 clicks or for 5 million clicks.")
