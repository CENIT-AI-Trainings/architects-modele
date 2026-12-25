# ============================================================
# CENIT AI ARCHITECTS - Session 15 - VISION TOOLS (ready to use)
# ask_vision() sends ONE image and ONE prompt to a model that can see.
# You do not need to change this file.
# ============================================================

import base64
import csv
import os
import requests

API_KEY = os.environ.get("AI_API_KEY", "").strip()   # never written here!
API_URL = "https://passerelle-architects.cenit-ia.workers.dev/api/v1/chat/completions"
MODELS = {"1": "openai/gpt-4o-mini", "2": "google/gemini-2.5-flash-lite"}
FOLDER = "photos"
LOG = "calls.txt"   # one line for each call you paid for
MAX_CALLS = 60

PROBLEMS = {
    400: "The request was refused. Read your prompt again.",
    401: "The key is missing or wrong. Tell your trainer.",
    402: "There is no credit left on the key. Tell your trainer.",
    403: "Refused: this key cannot use this model. Tell your trainer.",
    404: "This model is not available for this key. Tell your trainer.",
    429: "Too many requests. Wait one minute.",
}


def calls_used():
    """Count the calls already made."""
    if not os.path.exists(LOG):
        return 0
    with open(LOG, encoding="utf-8") as file:
        return len(file.readlines())


def clean(reply):
    """Some models put ```json around their answer. We remove it."""
    return reply.replace("```json", "").replace("```", "").strip()


def ask_vision(name, prompt, model):
    """Send photos/name and the prompt. Return the reply, or None if there is a problem."""
    if calls_used() >= MAX_CALLS:
        print("You have used your", MAX_CALLS, "calls. Work with the results you saved!")
        return None
    with open(os.path.join(FOLDER, name), "rb") as file:
        picture = base64.b64encode(file.read()).decode()   # the image travels as text
    kind = "png" if name.lower().endswith(".png") else "jpeg"
    data = {
        "model": model,
        "max_tokens": 200,
        "messages": [{"role": "user", "content": [
            {"type": "text", "text": prompt},
            {"type": "image_url",
             "image_url": {"url": "data:image/" + kind + ";base64," + picture, "detail": "low"}},
        ]}],
    }
    try:
        response = requests.post(API_URL, headers={"Authorization": "Bearer " + API_KEY},
                                 json=data, timeout=60)
    except requests.exceptions.RequestException:
        print("No answer. Check the internet connection.")
        return None
    if response.status_code != 200:
        print(PROBLEMS.get(response.status_code, "The AI is not available right now."),
              "(code " + str(response.status_code) + ")")
        return None
    with open(LOG, "a", encoding="utf-8") as file:
        file.write(model + " | " + name + "\n")
    try:
        return clean(response.json()["choices"][0]["message"]["content"] or "")
    except (KeyError, IndexError, TypeError, ValueError):
        return ""   # a strange reply: your control will refuse it


def load_truth():
    """Return the correct answers: [("photo_01.png", "bowl"), ...]"""
    with open("truth.csv", encoding="utf-8") as file:
        return [(row["file"], row["truth"]) for row in csv.DictReader(file)]


def result_file(model):
    return "results_" + model.split("/")[1] + ".csv"


def save_results(model, rows):
    with open(result_file(model), "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["file", "truth", "answer"])
        writer.writerows(rows)


def load_results(model):
    """Return the saved rows of a model, or an empty list."""
    if not os.path.exists(result_file(model)):
        return []
    with open(result_file(model), encoding="utf-8") as file:
        return [(row["file"], row["truth"], row["answer"]) for row in csv.DictReader(file)]


def grid_text(rows, labels):
    """The grid: one line for each true label, one column for each answer."""
    columns = labels + ["invalid"]
    lines = ["truth \\ answer".ljust(15) + "".join(label.rjust(9) for label in columns)]
    for truth in labels:
        line = truth.ljust(15)
        for answer in columns:
            number = len([row for row in rows if row[1] == truth and row[2] == answer])
            line = line + (str(number) if number else ".").rjust(9)
        lines.append(line)
    return "\n".join(lines)


if __name__ == "__main__":   # only when we run THIS file
    print("Key found." if API_KEY else "No key: the free tests work, the AI does not.")
    print("Calls used:", str(calls_used()) + "/" + str(MAX_CALLS))
