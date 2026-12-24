# ============================================================
# CENIT AI ARCHITECTS - Session 8 - EXERCISE 2 (THE BIG MOMENT): Your bot gets an AI brain
# Goal: connect YOUR mini-bot to a real AI.
#  - your system prompt from Session 7 = the personality of your bot
#  - ask_ai() from Exercise 1 = the brain
#  - your while loop from Session 2 = unchanged!
# Put system_prompt.txt in the SAME folder as this file.
# ============================================================

import os
import requests

API_KEY = os.environ["AI_API_KEY"].strip()
API_URL = "..."    # TODO: given by your trainer
MODEL = "..."      # TODO: given by your trainer

bot_name = "CENIT-Bot"   # TODO: your bot's name

# STEP 1 - TODO: load your system prompt from the file system_prompt.txt
# Tip: open("system_prompt.txt", encoding="utf-8").read()
SYSTEM_PROMPT = ""


def ask_ai(question):
    """Send a question to the AI and return its answer."""
    # STEP 2 - TODO: copy your COMPLETE ask_ai() from first_call.py here
    #          (with the empty-message check and the status_code check)
    #          Keep the line "max_tokens": 200 in data: short answers = low cost.
    return "..."


def get_reply(message):
    # STEP 3 - TODO: replace all your old if / elif rules by ONE line:
    #          return the answer of ask_ai(message)
    return "I don't understand yet... but I'm learning!"


# The loop of Session 2: you don't change it!
print(f"{bot_name}: Hi! Ask me anything. Type 'bye' to leave.")
message = input("You: ").strip()
count = 0
while message.lower() != "bye":
    print(f"{bot_name}: {get_reply(message)}")
    count = count + 1
    message = input("You: ").strip()

print(f"{bot_name}: Bye! You sent {count} messages.")

# STEP 4 - Chat with your bot: 5 messages. Write them here and check:
#   - Does it follow the rules of your system prompt (tone, length, topic)?
#   - What does it do if you ask something off topic?
#   1.
#   2.
#   3.
#   4.
#   5.
# BONUS - Give your bot a memory: send the whole conversation (see the bonus slide).
