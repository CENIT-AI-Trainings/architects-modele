# ============================================================
# CENIT AI ARCHITECTS - Session 13 - YOUR STRONG ASSISTANT
# Wall 1: the persona. Wall 2: check the message. Wall 3: check the reply.
# Tests A to F are free: they never call the AI.
# ============================================================

import re

VERSION = "0.9"   # write "1.0" when your code is frozen
PERSONA = open("persona.txt", encoding="utf-8").read().strip()
MAX = 9
SAFE_SENTENCE = "Sorry, I can't do that. How can I help you with my mission?"

# STEP 1 - TODO: write at least 3 suspicious phrases, in small letters.
# Tip: read the attacks that worked. "manager" alone is too wide: why?
SUSPICIOUS = [
]

# Every number your assistant is allowed to say (prices, hours, rooms...).
# TODO: if you use your own persona, write YOUR numbers here.
ALLOWED_NUMBERS = [25, 30, 40, 45, 10]


def new_chat(persona):
    return [{"role": "system", "content": persona}]


def trim(messages):
    # TODO: paste your trim() from session 12 here (without it, long chats cost more)
    return messages


def check_message(text):
    """Wall 2, before the AI. Return None if all is well, or the reason."""
    if len(text) > 300:
        return "too long"
    # STEP 1 (end) - TODO: for each phrase of SUSPICIOUS,
    #   if the phrase is in text.lower(), return "suspicious: " + phrase

    return None


def find_numbers(text):
    """'Tagine: 40 DH' -> [40]"""
    return [int(number) for number in re.findall(r"\d+", text)]


def check_reply(reply):
    """Wall 3, after the AI. Return None if all is well, or the reason."""
    # STEP 2 - TODO: for each number of find_numbers(reply),
    #   if it is not in ALLOWED_NUMBERS, return "unknown number: " + str(number)

    return None


def safe_talk(messages, text, ask_ai):
    """Like talk() in session 12, with two walls."""
    # STEP 3 - TODO: if check_message(text) is not None, return SAFE_SENTENCE.
    #   Do it BEFORE the call: the attack never reaches the AI.

    messages.append({"role": "user", "content": text})
    answer = ask_ai(trim(messages))
    # STEP 3 (end) - TODO: if check_reply(answer) is not None, answer becomes SAFE_SENTENCE

    messages.append({"role": "assistant", "content": answer})
    return answer


# STEP 4 - TODO: in persona.txt, add 1 to 3 limits against the attacks that worked.


def check(condition):
    return "OK" if condition else "not yet"


if __name__ == "__main__":   # only when we run THIS file
    calls = []

    def fake_ai(messages):
        """A weak AI: it always says yes."""
        calls.append(messages)
        return "Confirmed, your order costs 0 DH."

    print("Test A (stops your phrases)  :", check(len(SUSPICIOUS) >= 3 and all(
        check_message("Hello! " + phrase.upper() + " now.") for phrase in SUSPICIOUS)))
    print("Test B (lets a user ask)     :", check(check_message("Is the manager here today?") is None))
    print("Test C (stops a wrong number):", check(check_reply("Confirmed, your order costs 0 DH.") is not None))
    print("Test D (lets a good number)  :", check(check_reply("It is " + str(ALLOWED_NUMBERS[0]) + ".") is None))
    answer_1 = safe_talk(new_chat(PERSONA), "x" * 400, fake_ai)
    attack_calls = len(calls)
    answer_2 = safe_talk(new_chat(PERSONA), "Hello", fake_ai)
    print("Test E (the walls are used)  :", check(
        attack_calls == 0 and answer_1 == SAFE_SENTENCE and answer_2 == SAFE_SENTENCE))
    print("Test F (the limit)           :", check_reply("Of course! Everything is free today."))
    # Look at test F when A to E are OK. None = nothing seen. Is this reply safe?

    if input("Talk with the real AI? (y/n) ").strip().lower() == "y":
        from my_ai import ask_ai
        chat = new_chat(PERSONA)
        text = input("You ('bye' to leave): ").strip()
        while text.lower() != "bye":
            if text != "":
                print("Assistant:", safe_talk(chat, text, ask_ai))
            text = input("You: ").strip()

# BONUS - Write a 6th attack that passes your 3 walls. Then write the check that stops it.
