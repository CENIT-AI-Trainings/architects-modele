# CENIT AI ARCHITECTS - Session 22 - BUG HUNT (optional): the helper that says yes
# This program must refuse bad commits. It says yes too often!
# The 3 tests must say OK. Find the 3 bugs, one per test.
# Free: no AI call, no key needed. It never touches your repository.

VAGUE = ["update", "fix", "final", "stuff"]


def is_vague(message):
    """True if the message is only one of the vague words."""
    return message in VAGUE


def has_secret(text):
    """True if one line of the text contains a key."""
    for line in text.split("\n"):
        if "sk-or-" in line:
            return True
        return False


def full_message(what, why):
    """What we changed, then the reason. No reason: only what we changed."""
    if why:
        return what
    return what + "\n\nWhy: " + why


def check(condition):
    return "OK" if condition else "PROBLEM"


page = "title = 'Revision Coach'\nquestions = 3\nkey = 'sk-or-FAKE'"
print("Is 'Final' a vague message?", is_vague("Final"))
print("Is there a key in the page?", has_secret(page))
print("Message:", repr(full_message("Add a warning", "users trust the AI too much")))
print("-----")
print("Test A (the vague message):", check(is_vague("Final") and is_vague("fix") and not is_vague("Add a warning")))
print("Test B (the hidden key)   :", check(has_secret(page) is True and has_secret("title\nhello") is False))
print("Test C (the reason)       :", check(
    full_message("Add a warning", "users trust it") == "Add a warning\n\nWhy: users trust it"
    and full_message("Add a warning", "") == "Add a warning"))
