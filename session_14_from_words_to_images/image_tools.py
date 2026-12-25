# ============================================================
# CENIT AI ARCHITECTS - Session 14 - IMAGE TOOLS (ready to use)
# make_image() sends a prompt and saves the image in the folder "images".
# You do not need to change this file.
# ============================================================

import base64
import os
import requests

API_KEY = os.environ.get("AI_API_KEY", "").strip()   # never written here!
IMAGE_URL = "https://passerelle-architects.cenit-ia.workers.dev/api/v1/images"
IMAGE_MODEL = "black-forest-labs/flux-3-image-klein"
FOLDER = "images"
LOG = os.path.join(FOLDER, "log.txt")   # one line for each image you paid for
MAX_IMAGES = 20
RATIOS = ["1:1", "16:9", "9:16", "4:3", "3:4"]   # square, wide, tall...

PROBLEMS = {
    400: "The request was refused. Read your prompt again: is it allowed?",
    401: "The key is missing or wrong. Tell your trainer.",
    402: "There is no credit left on the key. Tell your trainer.",
    403: "Refused: the prompt, or this key cannot make images. Tell your trainer.",
    429: "Too many requests. Wait one minute.",
}


def images_used():
    """Count the images already made."""
    if not os.path.exists(LOG):
        return 0
    with open(LOG, encoding="utf-8") as file:
        return len(file.readlines())


def free_path(name):
    """robot -> images/robot.jpg, then images/robot_2.jpg: we never lose an image."""
    path = os.path.join(FOLDER, name + ".jpg")
    number = 2
    while os.path.exists(path):
        path = os.path.join(FOLDER, name + "_" + str(number) + ".jpg")
        number = number + 1
    return path


def make_image(prompt, name, ratio="1:1", seed=7):
    """Create one image. Return its path, or None if there is a problem."""
    os.makedirs(FOLDER, exist_ok=True)
    if images_used() >= MAX_IMAGES:
        print("You have used your", MAX_IMAGES, "images. Choose your best ones!")
        return None

    print("Creating", name, "... it can take a minute.")
    data = {
        "model": IMAGE_MODEL,
        "prompt": prompt,
        "aspect_ratio": ratio,
        "resolution": "1K",
        "seed": seed,
        "output_format": "jpeg",
    }
    try:
        response = requests.post(IMAGE_URL, headers={"Authorization": "Bearer " + API_KEY},
                                 json=data, timeout=120)
    except requests.exceptions.RequestException:
        print("No answer. Check the internet connection.")
        return None
    if response.status_code != 200:
        print(PROBLEMS.get(response.status_code, "The image service is not available right now."),
              "(code " + str(response.status_code) + ")")
        return None

    # The image travels as text (base64). We change it back into an image.
    picture = base64.b64decode(response.json()["data"][0]["b64_json"])
    path = free_path(name)
    with open(path, "wb") as file:
        file.write(picture)
    with open(LOG, "a", encoding="utf-8") as file:
        file.write(path + " | " + ratio + " | seed " + str(seed) + " | " + prompt.replace("\n", " ") + "\n")
    print("Saved:", path, "- images used:", str(images_used()) + "/" + str(MAX_IMAGES))
    return path


def ask_judge(question):
    """The judge is a human. Return True for yes."""
    answer = ""
    while answer not in ["y", "n"]:
        answer = input(question + " (y/n) ").strip().lower()
    return answer == "y"


if __name__ == "__main__":   # only when we run THIS file
    print("Key found." if API_KEY else "No key: the free tests work, the images do not.")
    print("Images used:", str(images_used()) + "/" + str(MAX_IMAGES))
