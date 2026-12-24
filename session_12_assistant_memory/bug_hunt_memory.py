# CENIT AI ARCHITECTS - Session 12 - BUG HUNT (optional): the bot that forgets
# This assistant has a memory, but it works badly.
# The 3 tests must say OK. Find the 3 bugs, one per test.
# Free: no AI call, no key needed.

MAX = 5


def trim(messages):
    if len(messages) > MAX + 1:
        return messages[-MAX:]
    return messages


def talk(messages, text, ask_ai):
    messages.append({"role": "user", "content": text})
    answer = ask_ai(messages[-1:])
    messages.append({"role": "user", "content": answer})
    return answer


def fake_ai(messages):
    """It only knows what it receives."""
    texts = [message["content"] for message in messages]
    return "the Red table" if "We are 12 people." in texts else "the Blue table"


def check(condition):
    return "OK" if condition else "PROBLEM"


chat = [{"role": "system", "content": "You are a waiter."}]
talk(chat, "We are 12 people.", fake_ai)
answer = talk(chat, "Which table do you suggest?", fake_ai)
for message in chat:
    print(message["role"], ":", message["content"])
print("-----")
print("Test A (it remembers)      :", check(answer == "the Red table"))
print("Test B (who said what?)    :", check([m["role"] for m in chat[1:]] == ["user", "assistant"] * 2))
long_chat = chat + [{"role": "user", "content": "Message " + str(n)} for n in range(8)]
print("Test C (keeps its persona) :", check(
    trim(long_chat)[0]["role"] == "system" and len(trim(long_chat)) == MAX + 1))
