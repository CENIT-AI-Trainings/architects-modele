# ============================================================
# CENIT AI ARCHITECTS - Session 8 - EXERCISE 1: Your first call to an AI
# Goal: send a question to a real AI model with an API, and print its answer.
# Before you start (once, in the VS Code terminal):  pip install requests
# ============================================================

import os
import requests

API_KEY = os.environ["AI_API_KEY"].strip()   # never written here!
API_URL = "..."                      # TODO: given by your trainer
MODEL = "..."                        # TODO: given by your trainer

SYSTEM_PROMPT = "You are a friendly assistant. Answer in 2 sentences."

def ask_ai(question):
    """Send a question to the AI and return its answer."""
    # STEP 1 - TODO: if the question is empty, return "Please type a message."
    #          (we don't waste a paid call!)


    # STEP 2 - the headers: they carry your key
    headers = {"Authorization": "Bearer " + API_KEY}

    # STEP 3 - TODO: complete the data: a LIST of 2 DICTIONARIES
    #          1. role "system" with SYSTEM_PROMPT
    #          2. role "user" with the question
    data = {
        "model": MODEL,
        "max_tokens": 200,   # short answers = low cost. Do not remove!
        "messages": [
            # TODO

        ],
    }

    # STEP 4 - send the request
    response = requests.post(API_URL, headers=headers, json=data)

    # STEP 5 - TODO: if response.status_code is not 200,
    #          return "Sorry, the AI is not available right now."


    # STEP 6 - turn the response into a dictionary and return the text
    answer = response.json()
    return answer["choices"][0]["message"]["content"]


question = input("Ask the AI: ")
print("AI:", ask_ai(question))

# YOUR TESTS
# 1. Ask 3 different questions. Write them here:
#    - 
#    - 
#    - 
# 2. Press Enter without typing anything: the program must NOT crash.
# 3. BONUS: change SYSTEM_PROMPT ("Answer like a pirate") and ask again. What changes?
