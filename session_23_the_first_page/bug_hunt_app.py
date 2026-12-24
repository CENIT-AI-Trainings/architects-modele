# CENIT AI ARCHITECTS - Session 23 - BUG HUNT (optional): the app that forgets nothing
# This program plays an app without a screen. Its path is broken in 3 places.
# The 3 tests must say OK. Find the 3 bugs, one per test.
# Free: no AI call, no key, no Streamlit.

FAKE_REPLY = "Question 1: at what temperature does water boil?"


def text_problem(text):
    """Return a message if the text is empty, or "" if it is good."""
    if text == "":
        return "Your text is empty."
    return ""


def send(memory, text, reply):
    """After the click. Return what the user sees."""
    problem = text_problem(text)
    if problem:
        return problem
    memory["reply"] = reply
    if reply is None:
        return "The AI does not answer. Try again."
    return "result page"


def start_again(memory):
    """Forget the old reply and go back to the start page."""
    memory["reply"] = ""


def page(memory):
    """Which page does the user see?"""
    return "result page" if "reply" in memory else "start page"


def check(condition):
    return "OK" if condition else "PROBLEM"


print("The user sends 3 spaces ->", send({}, "   ", FAKE_REPLY))
silent = {}
send(silent, "my lesson", None)
print("The AI does not answer  ->", page(silent))
again = {}
send(again, "my lesson", FAKE_REPLY)
start_again(again)
print("Start again             ->", page(again))
print("-----")
print("Test A (the empty text) :", check("empty" in send({}, "   ", FAKE_REPLY) and send({}, "a", "b") == "result page"))
print("Test B (the silent AI)  :", check(page(silent) == "start page"))
print("Test C (start again)    :", check(page(again) == "start page"))
