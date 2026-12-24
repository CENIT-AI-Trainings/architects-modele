# ============================================================
# CENIT AI ARCHITECTS - Session 12 - EXERCISE 2: Give your assistant a memory
# Goal: the AI remembers nothing. Your program keeps the conversation.
# Tests A to E are free: they never call the AI.
# ============================================================

PERSONA = open("persona.txt", encoding="utf-8").read().strip()
MAX = 9   # how many messages we send, without the persona


def new_chat(persona):
    """A chat is a list. The persona is always the first message."""
    return [{"role": "system", "content": persona}]


def trim(messages):
    """Return the messages to send: the persona + the last MAX messages."""
    # STEP 3 - TODO: if there are more than MAX + 1 messages,
    #   return the persona (messages[0]) and the last MAX messages (messages[-MAX:])
    return messages


def talk(messages, text, ask_ai):
    """Send the user's text, return the answer of the assistant."""
    # STEP 1 - TODO: this line sends only the last message. That is why it forgets!
    #   Replace it with 2 lines: add the user's message to messages (append),
    #   then to_send = trim(messages)
    to_send = [messages[0], {"role": "user", "content": text}]
    answer = ask_ai(to_send)
    # STEP 2 - TODO: add the answer to messages too. Its role is "assistant".

    return answer


# ---------- Free tests, with a fake AI ----------
sent = []


def fake_ai(messages):
    """It only knows what it receives, like the real one."""
    sent.append(list(messages))
    texts = [message["content"] for message in messages]
    return "vegetable tagine" if "I don't eat meat." in texts else "kefta sandwich"


def check(condition):
    return "OK" if condition else "not yet"


chat = new_chat("You are a waiter.")
talk(chat, "I don't eat meat.", fake_ai)
answer = talk(chat, "What should I order?", fake_ai)
print("Test A (persona first)  :", check(sent[-1][0]["role"] == "system"))
print("Test B (it remembers)   :", check(answer == "vegetable tagine"))
roles = [message["role"] for message in chat]
print("Test C (both voices)    :", check(roles == ["system", "user", "assistant", "user", "assistant"]))

for number in range(10):
    talk(chat, "Message " + str(number), fake_ai)
last = sent[-1]
print("Test D (not too long)   :", check(
    len(last) == MAX + 1 and last[0]["role"] == "system" and last[-1]["content"] == "Message 9"))
print("Test E (the limit)      :", talk(chat, "What should I order?", fake_ai))
# Look at test E when A to D are OK. The customer does not eat meat. What happened?


# ---------- The real chat ----------
if input("Talk with the real AI? 1 call for each message (y/n) ").strip().lower() == "y":
    from my_ai import ask_ai
    chat = new_chat(PERSONA)
    print("Type 'memory' to see what your program keeps, 'bye' to leave.")
    text = input("You: ").strip()
    while text.lower() != "bye":
        if text.lower() == "memory":
            for message in chat[1:]:
                print("  ", message["role"], ":", message["content"])
        elif text != "":
            print("Assistant:", talk(chat, text, ask_ai))
        text = input("You: ").strip()

# BONUS - Write a second persona in persona_2.txt. Same code, same 3 questions:
#         what changes in the answers, and what stays the same?
