# CENIT AI ARCHITECTS - Session 19 - BUG HUNT (optional): the shop that never says stop
# We have 10 coins. The shop sells everything, and the lists are wrong!
# The 3 tests must say OK. Find the 3 bugs, one per test.
# Free: no AI call, no key needed.

COINS = 10
SHOP = {"paste a lesson": 2, "ask 3 questions": 4, "user account": 7, "score": 3}


def buy(names):
    """Buy the features in order. Refuse a feature if we do not have enough coins."""
    coins = COINS
    bought = []
    for name in names:
        price = SHOP[name]
        if price <= COINS:
            bought.append(name)
            coins = coins - price
    return bought


def not_bought(names, bought):
    """Return the features for LATER: the ones we did NOT buy."""
    later = []
    for name in names:
        if name in bought:
            later.append(name)
    return later


def count_words(sentence):
    """Count the words, to respect the maximum of the contract."""
    return len(sentence)


def check(condition):
    return "OK" if condition else "PROBLEM"


wanted = ["paste a lesson", "ask 3 questions", "user account", "score"]
print("We buy:", buy(wanted), "- coins needed:", sum(SHOP[name] for name in buy(wanted)), "of", COINS)
print("Later, if we buy only the lesson and the score:", not_bought(wanted, ["paste a lesson", "score"]))
print("Words in 'Please give me a lesson':", count_words("Please give me a lesson"))
print("-----")
print("Test A (never more than 10 coins):", check(buy(wanted) == ["paste a lesson", "ask 3 questions", "score"]))
print("Test B (the list for later)      :", check(
    not_bought(wanted, ["paste a lesson", "score"]) == ["ask 3 questions", "user account"]))
print("Test C (words, not letters)      :", check(count_words("Please give me a lesson") == 5))
