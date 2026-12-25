# CENIT AI ARCHITECTS - Session 28 - BUG HUNT (optional): the app that said too much
# This public app runs, but it says too much to strangers!
# The 3 tests must say OK. Find the 3 bugs, one per test.
# Free: no AI call. The secret is invented.

ALLOWED = ["public_app.py", "public_page.py"]
FOLDER = ["public_app.py", "public_page.py", "history.json", "team_names.txt", ".env"]


def error_message(detail):
    """What the visitor reads when there is a problem."""
    return "Problem: " + detail


def files_out(names):
    """The files that go out with the app."""
    return [name for name in names if name != ".env"]


def label(saved):
    """What we write above a reply. saved = True: the reply was written before the visit."""
    return "Live reply of the AI"


def check(condition):
    return "OK" if condition else "PROBLEM"


page = error_message("the secret blue-cat-42 was refused")
print("The visitor reads:", page)
print("These files go out:", files_out(FOLDER))
print("Above a saved reply:", label(True))
print("-----")
print("Test A (the message) :", check("blue-cat-42" not in page and len(page) > 10))
print("Test B (the files)   :", check(files_out(FOLDER) == ALLOWED))
print("Test C (the label)   :", check("saved" in label(True).lower() and "live" in label(False).lower()))
