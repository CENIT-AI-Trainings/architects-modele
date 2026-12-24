# CENIT AI ARCHITECTS - Session 9 - BUG HUNT (optional): the control that sleeps
# This chain should refuse the summary below: 9:15 is not in the source.
# It says OK and writes the quiz. Find the 3 bugs, one after the other.
# Free: no AI call, no key needed.
import re

SOURCE = ("School trip on Friday. The bus leaves at 7:30, not at 8:30. "
          "Bring 1 bottle of water and 20 dirhams.")
SUMMARY = "Bring 20 dirhams. The bus leaves at 9:15."


def find_numbers(text):
    return re.findall(r"\d+(?::\d+)?", text)


def check_reply(reply, source):
    for number in find_numbers(reply):
        if number in find_numbers(source):
            return "OK"
        return "unknown number: " + number
    return "OK"


def run_chain(source, summary):
    verdict = check_reply(source, source)
    print("CONTROL:", verdict)
    if verdict != "OK":
        print("Chain stopped:", verdict)
    return "QUIZ: When does the bus leave?"


print(run_chain(SOURCE, SUMMARY))
