# ============================================================
# CENIT AI ARCHITECTS - Session 17 - POSTER TOOLS (ready to use)
# 5 tools: write (text AI), draw (image AI), look (vision AI), human (you), save (the file).
# You do not need to change this file.
# ============================================================

import base64
import json
import os
import unicodedata
import requests

try:
    from PIL import Image, ImageDraw, ImageFont
except ImportError:
    raise SystemExit("Pillow is missing. In the terminal: python -m pip install pillow")

API_KEY = os.environ.get("AI_API_KEY", "").strip()   # never written here!
CHAT_URL = "https://passerelle-architects.cenit-ia.workers.dev/api/v1/chat/completions"
IMAGE_URL = "https://passerelle-architects.cenit-ia.workers.dev/api/v1/images"
MODEL = "openai/gpt-4o-mini"                         # it writes and it looks
IMAGE_MODEL = "black-forest-labs/flux-3-image-klein"
FOLDER = "posters"
LOG = "calls.txt"   # one line for each call you paid for
FONTS = ["DejaVuSans-Bold.ttf", "arialbd.ttf", "Arial Bold.ttf"]   # Linux, Windows, Mac
MAX_IMAGES = 10
MAX_CALLS = 30

PROBLEMS = {
    400: "The request was refused. Read your prompt again: is it allowed?",
    401: "The key is missing or wrong. Tell your trainer.",
    402: "There is no credit left on the key. Tell your trainer.",
    403: "Refused: the prompt, or this key cannot use this model. Tell your trainer.",
    404: "This model is not available for this key. Tell your trainer.",
    429: "Too many requests. Wait one minute.",
}


def used(kind):
    """Count the calls of one kind: image or text."""
    if not os.path.exists(LOG):
        return 0
    with open(LOG, encoding="utf-8") as file:
        return len([line for line in file if line.startswith(kind)])


def send(url, data, kind, limit):
    """Send one request. Return the reply (a dictionary), or None if there is a problem."""
    if used(kind) >= limit:
        print("You have used your", limit, kind, "calls. Work with the files you saved!")
        return None
    try:
        response = requests.post(url, headers={"Authorization": "Bearer " + API_KEY}, json=data, timeout=120)
    except requests.exceptions.RequestException:
        print("No answer. Check the internet connection.")
        return None
    if response.status_code != 200:
        print(PROBLEMS.get(response.status_code, "The AI is not available right now."),
              "(code " + str(response.status_code) + ")")
        return None
    with open(LOG, "a", encoding="utf-8") as file:
        file.write(kind + "\n")
    print("  ", kind, "calls used:", str(used(kind)) + "/" + str(limit))
    return response.json()


def free_path(name, ending):
    """night -> posters/night.png, then posters/night_2.png: we never lose a file."""
    os.makedirs(FOLDER, exist_ok=True)
    safe = "".join(letter if letter.isalnum() else "_" for letter in name.lower()).strip("_") or "poster"
    path = os.path.join(FOLDER, safe + ending)
    number = 2
    while os.path.exists(path):
        path = os.path.join(FOLDER, safe + "_" + str(number) + ending)
        number = number + 1
    return path


def read_json(reply):
    """Text of the AI -> dictionary. None if we cannot read it."""
    try:
        data = json.loads(str(reply).replace("```json", "").replace("```", "").strip())
    except ValueError:
        return None
    return data if isinstance(data, dict) else None


# ---------- the 5 tools ----------

def write(prompt):
    """WRITE: the text AI answers the prompt."""
    print("1. The text AI writes the recipe...")
    reply = send(CHAT_URL, {"model": MODEL, "max_tokens": 200,
                            "messages": [{"role": "user", "content": prompt}]}, "text", MAX_CALLS)
    if reply is None:
        return None
    text = reply["choices"][0]["message"]["content"]
    print("   It says:", text)
    return text


def draw(prompt):
    """DRAW: the image AI makes one square picture. Return its path."""
    print("2. The image AI draws... it can take a minute.")
    reply = send(IMAGE_URL, {"model": IMAGE_MODEL, "prompt": prompt, "aspect_ratio": "1:1",
                             "resolution": "1K", "output_format": "jpeg"}, "image", MAX_IMAGES)
    if reply is None:
        return None
    path = free_path("picture", ".jpg")
    with open(path, "wb") as file:
        file.write(base64.b64decode(reply["data"][0]["b64_json"]))
    print("   Picture saved:", path)
    return path


def look(path, must_see):
    """LOOK: the vision AI searches each thing. Return the list of missing things, None = no answer."""
    print("3. The vision AI looks at the picture...")
    with open(path, "rb") as file:
        picture = base64.b64encode(file.read()).decode()
    questions = "\n".join(str(number) + ". " + str(thing) for number, thing in enumerate(must_see, start=1))
    prompt = ("Look at this picture. Can you really see each of these things?\n" + questions
              + '\nAnswer only with JSON, true or false for each number: {"1": true, "2": false, "3": true}')
    reply = send(CHAT_URL, {"model": MODEL, "max_tokens": 200, "messages": [{"role": "user", "content": [
        {"type": "text", "text": prompt},
        {"type": "image_url", "image_url": {"url": "data:image/jpeg;base64," + picture, "detail": "low"}},
    ]}]}, "text", MAX_CALLS)
    answers = read_json(reply["choices"][0]["message"]["content"]) if reply else None
    if answers is None:
        return None
    return [thing for number, thing in enumerate(must_see, start=1) if answers.get(str(number)) is not True]


def ask_judge(question):
    """The judge is a human. Return True for yes."""
    answer = ""
    while answer not in ["y", "n"]:
        answer = input(question + " (y/n) ").strip().lower()
    return answer == "y"


def human(recipe, path, missing):
    """HUMAN: you open the picture, you decide."""
    print("4. Your turn. Open this picture:", path)
    print("   We must see:", ", ".join(str(thing) for thing in recipe["must_see"]))
    if missing is None:
        print("   The vision AI gave no answer. Only your eyes can check.")
    elif missing:
        print("   The vision AI did not see:", ", ".join(str(thing) for thing in missing))
    else:
        print("   The vision AI says: everything is here. Is it true?")
    return ask_judge("   Do you accept this picture?")


def get_font(size):
    """Return a font, and True if it knows the accents."""
    for name in FONTS:
        try:
            return ImageFont.truetype(name, size), True
        except OSError:
            pass
    return ImageFont.load_default(size), False


def write_line(drawing, text, y, size, color):
    """Write one centered line. The letters get smaller if the line is too long."""
    font, accents = get_font(size)
    if not accents:   # simple font: é becomes e
        text = unicodedata.normalize("NFKD", text.replace("\u2019", "'")).encode("ascii", "ignore").decode()
    while drawing.textlength(text, font=font) > 1080 and size > 20:
        size = size - 2
        font, accents = get_font(size)
    drawing.text((600, y), text, font=font, fill=color, anchor="mm")


def save(path, recipe):
    """SAVE: picture + title + line -> one poster (A4 shape). Our CODE writes the words."""
    poster = Image.new("RGB", (1200, 1697), "#0E1528")
    with Image.open(path) as picture:
        poster.paste(picture.convert("RGB").resize((1200, 1200)), (0, 0))
    drawing = ImageDraw.Draw(poster)
    drawing.rectangle((0, 1200, 1200, 1212), fill="#C79A3B")
    write_line(drawing, recipe["title"], 1345, 120, "#F3ECDD")
    write_line(drawing, recipe["line"], 1490, 56, "#C79A3B")
    write_line(drawing, "Picture made with AI", 1635, 30, "#F3ECDD")
    file_path = free_path(recipe["title"], ".png")
    poster.save(file_path)
    print("5. Your poster:", file_path)
    return file_path


TOOLS = {"write": write, "draw": draw, "look": look, "human": human, "save": save}

# ---------- no key? the spare tools: no call at all ----------

SPARE_RECIPE = {"title": "Night of Lanterns", "line": "Saturday, 8 pm, on the roofs",
                "picture": "a cat on a roof at night, three lanterns, a big moon",
                "must_see": ["a cat", "three lanterns", "a big moon"]}


def spare_write(prompt):
    print("1. Spare recipe (no AI).")
    return json.dumps(SPARE_RECIPE)


def spare_draw(prompt):
    print("2. Spare picture (no AI).")
    return "spare_picture.png"


def spare_look(path, must_see):
    print("3. Spare checker (no AI): it always says yes!")
    return []


SPARE_TOOLS = {"write": spare_write, "draw": spare_draw, "look": spare_look, "human": human, "save": save}


if __name__ == "__main__":   # only when we run THIS file
    print("Key found." if API_KEY else "No key: the free tests and the spare tools work, the AI does not.")
    print("Images used:", str(used("image")) + "/" + str(MAX_IMAGES))
    print("Text calls used:", str(used("text")) + "/" + str(MAX_CALLS))
