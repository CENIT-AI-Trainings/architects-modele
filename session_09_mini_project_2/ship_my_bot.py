# ============================================================
# CENIT AI ARCHITECTS - Session 9 - MINI-PROJECT 2: Ship your AI bot
# Goal: a chain with a control step.
#   source text -> AI summary -> CONTROL -> AI quiz question
# Tests A to D are free: they never call the AI.
# ============================================================

import os
import re
import requests

API_KEY = os.environ.get("AI_API_KEY", "").strip()   # never written here!
API_URL = "..."    # TODO: same line as in mini_bot_ai.py
MODEL = "..."      # TODO: same line as in mini_bot_ai.py

SYSTEM_PROMPT = "You are a careful assistant. Use only the text you are given."

SOURCE = ("School trip on Friday. The bus leaves at 7:30, not at 8:30. "
          "Bring 1 bottle of water and 20 dirhams.")


def ask_ai(question):
    """Send a question to the AI and return its answer."""
    # STEP 1 - TODO: paste your COMPLETE ask_ai() from mini_bot_ai.py here
    return "..."


def find_numbers(text):
    """Given: '7:30 and 20' -> ['7:30', '20']"""
    return re.findall(r"\d+(?::\d+)?", text)


def check_reply(reply, source):
    """The control step: return "OK" or the reason of the refusal."""
    # STEP 2 - TODO: if the reply is empty, return "empty reply"

    # STEP 3 - TODO: if the reply has more than 60 words, return "too long"
    # Tip: len(reply.split())

    # STEP 4 - TODO: for each number of the reply,
    #          if it is not in find_numbers(source), return "unknown number: " + number

    return "OK"


def run_chain(source):
    """Summary -> control -> quiz. A bad summary stops the chain."""
    summary = ask_ai("Summarise this text in 2 sentences:\n" + source)
    print("SUMMARY:", summary)
    verdict = check_reply(summary, source)
    print("CONTROL:", verdict)
    # STEP 5 - TODO: if the verdict is not "OK", return "Chain stopped: " + verdict

    return ask_ai("Write 1 quiz question with its answer about this text:\n" + summary)


print("Test A (empty)          :", check_reply("", SOURCE))
print("Test B (too long)       :", check_reply("bus " * 61, SOURCE))
print("Test C (invented number):", check_reply("The bus leaves at 9:15.", SOURCE))
print("Test D (the trap)       :", check_reply("The bus leaves at 8:30.", SOURCE))
# Look at test D. Is the sentence true? What does your control say? Why?

if input("Run the chain with the real AI? (y/n) ").strip().lower() == "y":
    print("QUIZ:", run_chain(SOURCE))

# BONUS - When the control refuses, ask the AI ONE more time before you stop.
