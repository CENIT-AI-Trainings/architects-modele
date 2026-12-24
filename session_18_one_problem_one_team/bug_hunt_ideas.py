# CENIT AI ARCHITECTS - Session 18 - BUG HUNT (optional): the jury that loves danger
# The jury must choose the best SAFE idea. It chooses the worst one!
# The 3 tests must say OK. Find the 3 bugs, one per test.
# Free: no AI call, no key needed.

SCORES = ["who", "why_ai", "can_build"]
IDEAS = [
    {"name": "Lie detector", "who": 2, "why_ai": 2, "can_build": 2, "safe": False},
    {"name": "Revision coach", "who": 2, "why_ai": 2, "can_build": 1, "safe": True},
    {"name": "Price adder", "who": 2, "why_ai": 1, "can_build": 1, "safe": True},
]


def total(idea):
    """Add the 3 scores."""
    result = 0
    for key in SCORES:
        result = result + idea[key]
        return result


def verdict(idea):
    """STOP if the idea is not safe. Then REPAIR (less than 4) or KEEP."""
    points = idea["who"] + idea["why_ai"] + idea["can_build"]
    if points >= 4:
        return "KEEP"
    if not idea["safe"]:
        return "STOP"
    return "REPAIR"


def biggest(numbers):
    """Return the biggest number of the list."""
    best = numbers[0]
    for number in numbers:
        if number < best:
            best = number
    return best


def check(condition):
    return "OK" if condition else "PROBLEM"


for idea in IDEAS:
    print(idea["name"], "- total:", total(idea), "-", verdict(idea))
print("The biggest of 4, 6 and 5 is:", biggest([4, 6, 5]))
print("-----")
print("Test A (the total)     :", check([total(idea) for idea in IDEAS] == [6, 5, 4]))
print("Test B (safety first)  :", check([verdict(idea) for idea in IDEAS] == ["STOP", "KEEP", "KEEP"]))
print("Test C (the biggest)   :", check(biggest([4, 6, 5]) == 6))
