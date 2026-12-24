# ============================================================
# CENIT AI ARCHITECTS - Session 15 - TEACH THE AI YOUR LABELS
# The AI looks at ONE image and must choose ONE label of your list.
# Tests A to E are free: they never call the AI.
# ============================================================

import json

LABELS = ["teapot", "lamp", "rug", "bowl", "unknown"]

# STEP 1 - TODO: write 2 rules for the difficult images
RULES = [
    "",   # when must the AI answer "unknown"?
    "",   # there is a word written on the object: what counts?
]


def build_prompt(labels, rules):
    """Return the prompt: the labels, the rules, the format."""
    # STEP 2 - TODO: complete this text. Say:
    #   choose exactly one label of this list (add the labels with ", ".join(labels))
    #   the rules (add them with " ".join(rules))
    #   answer only with JSON, with 2 keys: "label" and "confidence" (0 to 100)
    text = "What is in this image?"

    return text


def read_reply(reply, labels):
    """Return the label, or "invalid" if our program cannot trust the reply."""
    try:
        data = json.loads(reply)
    except json.JSONDecodeError:
        return "invalid"
    if not isinstance(data, dict):
        return "invalid"
    label = data.get("label")
    # STEP 3 - TODO: if label is not in labels, return "invalid"

    return label


def classify(name, model, ask):
    """Image -> prompt -> AI -> control -> label. None if the AI did not answer."""
    # STEP 4 - TODO:
    #   reply = ask(name, the prompt, model)
    #   if reply is None, return None
    #   print name and reply, then return read_reply(reply, LABELS)

    return None


def check(condition):
    return "OK" if condition else "not yet"


if __name__ == "__main__":   # only when we run THIS file
    prompt = build_prompt(["cat", "dog"], ["Rule one.", "Rule two."])
    print("Test A (2 rules written)    :", check(all(RULES)))
    print("Test B (labels, rules, JSON):", check(all(
        word in prompt for word in ["cat, dog", "Rule one. Rule two.", "JSON", "label", "confidence"])))
    print("Test C (outside the list)   :", check(
        read_reply('{"label": "vase", "confidence": 90}', LABELS) == "invalid"
        and read_reply('{"label": "lamp", "confidence": 90}', LABELS) == "lamp"))
    print("Test D (the chain)          :", check(
        classify("x.png", "fake", lambda name, prompt, model: '{"label": "rug", "confidence": 80}') == "rug"
        and classify("x.png", "fake", lambda name, prompt, model: "It is a nice rug!") == "invalid"))
    print("Test E (no answer)          :", check(
        classify("x.png", "fake", lambda name, prompt, model: None) is None
        and classify("x.png", "fake", lambda name, prompt, model: "[]") == "invalid"))

    # The trap: this reply is about photo_04, the robot. Why does your control accept it?
    trap = '{"label": "teapot", "confidence": 95}'
    print("The trap (robot -> teapot)  :", read_reply(trap, LABELS), "- valid is not the same as true!")

    number = input("Send one image: write 1 to 12. Other = stop: ").strip()
    if number.isdigit() and 1 <= int(number) <= 12:
        from vision_tools import MODELS, ask_vision
        name = "photo_" + number.zfill(2) + ".png"
        print("Your program says:", classify(name, MODELS["1"], ask_vision))
