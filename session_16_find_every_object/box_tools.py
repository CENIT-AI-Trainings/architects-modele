# ============================================================
# CENIT AI ARCHITECTS - Session 16 - BOX TOOLS (ready to use)
# ask_boxes() sends ONE shelf and ONE prompt to a model that can see.
# draw_boxes() draws the boxes on the image.
# You do not need to change this file.
# ============================================================

import base64
import csv
import json
import os
import requests

API_KEY = os.environ.get("AI_API_KEY", "").strip()   # never written here!
API_URL = "https://passerelle-architects.cenit-ia.workers.dev/api/v1/chat/completions"
MODELS = ["google/gemini-2.5-flash-lite", "google/gemini-3.5-flash-lite"]   # the second one is a backup
FOLDER = "shelves"
LOG = "calls.txt"   # one line for each call you paid for
MAX_CALLS = 40
COLORS = {"teapot": "#D62828", "lamp": "#1D4ED8", "rug": "#7B2CBF", "bowl": "#0B7A4B", "unknown": "#111111"}

PROBLEMS = {
    400: "The request was refused. Read your prompt again.",
    401: "The key is missing or wrong. Tell your trainer.",
    402: "There is no credit left on the key. Tell your trainer.",
    403: "Refused: this key cannot use this model. Tell your trainer.",
    404: "This model is not available for this key. Tell your trainer.",
    429: "Too many requests. Wait one minute.",
}


def shelf_file(number):
    return "shelf_" + str(number) + ".png"


def calls_used():
    """Count the calls already made."""
    if not os.path.exists(LOG):
        return 0
    with open(LOG, encoding="utf-8") as file:
        return len(file.readlines())


def ask_boxes(name, prompt):
    """Send shelves/name and the prompt. Return the reply, or None if there is a problem."""
    if calls_used() >= MAX_CALLS:
        print("You have used your", MAX_CALLS, "calls. Work with the boxes you saved!")
        return None
    with open(os.path.join(FOLDER, name), "rb") as file:
        picture = base64.b64encode(file.read()).decode()   # the image travels as text
    data = {
        "max_tokens": 800,   # more than usual, for this session only: many objects = a long list
        "temperature": 0,
        "messages": [{"role": "user", "content": [
            {"type": "text", "text": prompt},
            {"type": "image_url", "image_url": {"url": "data:image/png;base64," + picture}},
        ]}],
    }
    for model in MODELS:
        data["model"] = model
        try:
            response = requests.post(API_URL, headers={"Authorization": "Bearer " + API_KEY},
                                     json=data, timeout=60)
        except requests.exceptions.RequestException:
            print("No answer. Check the internet connection.")
            return None
        if response.status_code not in (403, 404):
            break   # 403 or 404: this model is closed for us, we try the backup
    if response.status_code != 200:
        print(PROBLEMS.get(response.status_code, "The AI is not available right now."),
              "(code " + str(response.status_code) + ")")
        return None
    with open(LOG, "a", encoding="utf-8") as file:
        file.write(model + " | " + name + "\n")
    try:
        reply = response.json()["choices"][0]["message"]["content"] or ""
    except (KeyError, IndexError, TypeError, ValueError):
        reply = ""
    print("The AI answers:", reply[:200].replace("\n", " "), "..." if len(reply) > 200 else "")
    return reply


def read_list(reply):
    """Turn the reply into a Python list. None = we cannot read it. [] = the AI saw nothing."""
    if reply is None:
        return None
    text = reply.replace("```json", "").replace("```", "").strip()
    try:
        items = json.loads(text)
    except json.JSONDecodeError:
        return None
    return items if isinstance(items, list) else None


def four_numbers(box):
    """True if box is a list of 4 numbers."""
    return isinstance(box, list) and len(box) == 4 and all(type(n) in (int, float) for n in box)


def overlap(box_a, box_b):
    """0 = the boxes do not touch. 1 = exactly the same box."""
    height = min(box_a[2], box_b[2]) - max(box_a[0], box_b[0])
    width = min(box_a[3], box_b[3]) - max(box_a[1], box_b[1])
    if height <= 0 or width <= 0:
        return 0
    both = height * width
    area_a = (box_a[2] - box_a[0]) * (box_a[3] - box_a[1])
    area_b = (box_b[2] - box_b[0]) * (box_b[3] - box_b[1])
    return both / (area_a + area_b - both)


def draw_boxes(name, items, to_pixels):
    """Draw the boxes with YOUR function to_pixels, and save boxes_shelf_1.png."""
    try:
        from PIL import Image, ImageDraw, ImageFont
    except ImportError:
        print("Pillow is missing. In the terminal: python -m pip install pillow")
        return
    image = Image.open(os.path.join(FOLDER, name)).convert("RGB")
    pen = ImageDraw.Draw(image)
    font = ImageFont.load_default(22)
    for number, item in enumerate(items, start=1):
        left, top, right, bottom = to_pixels(item["box_2d"], image.width, image.height)
        if right <= left or bottom <= top:
            continue   # an impossible box: nothing to draw
        color = COLORS.get(item["label"], "#111111")
        text = str(number) + " " + item["label"]
        pen.rectangle([left, top, right, bottom], outline=color, width=5)
        text_top = max(0, top - 30)
        pen.rectangle([left, text_top, left + pen.textlength(text, font=font) + 12, text_top + 30], fill=color)
        pen.text((left + 6, text_top + 2), text, fill="white", font=font)
    image.save("boxes_" + name)
    print("Open this image: boxes_" + name)


def save_items(number, items):
    with open("found_shelf_" + str(number) + ".json", "w", encoding="utf-8") as file:
        json.dump(items, file, indent=1)


def load_items(number):
    """Return the saved objects of a shelf, or None if you did not test it."""
    path = "found_shelf_" + str(number) + ".json"
    if not os.path.exists(path):
        return None
    with open(path, encoding="utf-8") as file:
        return json.load(file)


def load_truth(number):
    """Return the real stock of a shelf: {"teapot": 1, "lamp": 1, ...}"""
    with open("truth.csv", encoding="utf-8") as file:
        return {row["label"]: int(row["count"]) for row in csv.DictReader(file) if row["shelf"] == str(number)}


if __name__ == "__main__":   # only when we run THIS file
    print("Key found." if API_KEY else "No key: the free tests work, the AI does not.")
    print("Calls used:", str(calls_used()) + "/" + str(MAX_CALLS))
