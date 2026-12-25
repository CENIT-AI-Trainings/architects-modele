# ============================================================
# CENIT AI ARCHITECTS - Session 32 - MAKE MY PORTFOLIO (ready to use)
# Free: python make_portfolio.py - It reads YOUR page (portfolio_product.py, portfolio_ai.py or portfolio_code.py)
# and makes one file: index.html. It opens in a browser, without the internet. Nothing goes online here.
# ============================================================

import importlib
import re
import zipfile
from html import escape
from pathlib import Path

from identity_card import contrast
from key_inspection import has_secret
from pitch_story import find_empty
from privacy_filter import find_personal

FOLDER = Path(__file__).resolve().parent / "my_tools"   # git ignores this folder
ROLES = ["product", "ai", "code"]
PARTS = {"what": "What it is", "mine": "What I did", "ai": "What the AI did", "checked": "How I checked"}
STYLE = """
*{box-sizing:border-box}body{margin:0;background:BACK;color:WORDS;font:18px/1.5 Arial,sans-serif}main{max-width:900px;margin:auto;padding:40px 24px}
h1{font:bold 44px/1.1 Georgia,serif;margin:0 0 10px}h2{font:bold 26px/1.2 Georgia,serif;margin:36px 0 12px}h3{font:bold 21px/1.2 Georgia,serif;margin:0 0 10px}
header{border-left:12px solid MAIN;padding-left:22px}article{border:2px solid WORDS;border-top:10px solid MAIN;padding:20px;margin:0 0 20px;break-inside:avoid}
p{margin:0 0 8px}footer{margin-top:40px;border-top:2px solid WORDS;padding-top:12px;font-size:15px}
@media print{body{-webkit-print-color-adjust:exact;print-color-adjust:exact}}
"""


def load_page(role):
    """The file of this role: portfolio_product.py, portfolio_ai.py or portfolio_code.py"""
    return importlib.import_module("portfolio_" + role)


def read_texts(page):
    """All the texts, with their place."""
    texts = {"PSEUDONYM": page.PSEUDONYM, "HELLO": page.HELLO, "PROBLEM": page.PROBLEM, "REPAIR": page.REPAIR, "NEXT": page.NEXT}
    for number, project in enumerate(page.PROJECTS, 1):
        for part in ["title"] + list(PARTS):
            texts["project " + str(number) + ", " + part] = project[part]
    return texts


def find_problems(page):
    """Read the page like a stranger. Return the list of the problems."""
    problems = []
    for place, text in read_texts(page).items():
        words = len(text.split())
        if "TODO" in text or not text.strip():
            problems.append(place + " is not finished")
            continue
        if place == "PSEUDONYM" and words > 2 or place.endswith("title") and words > 6:
            problems.append(place + " is too long")
        if words < (1 if place == "PSEUDONYM" or place.endswith("title") else 5 if place == "HELLO" else 4):
            problems.append(place + " is too short: write a complete sentence")
        problems += [place + ": your filter finds " + found for found in find_personal(text)]
        problems += [place + ": \"" + word + "\" is an empty word. What did you do?" for word in find_empty(text)]
        if has_secret(text):
            problems.append("STOP! " + place + " contains a key")
    titles = [project["title"] for project in page.PROJECTS]
    if len(titles) != 3 or len(set(titles)) != 3 and "TODO" not in titles:
        problems.append("we want 3 different projects")
    if any(not re.fullmatch("#[0-9A-Fa-f]{6}", colour) for colour in [page.BACKGROUND, page.WORDS, page.MAIN]):
        problems.append("a colour is # and 6 signs, for example #1A2B3C")
    elif contrast(page.BACKGROUND, page.WORDS) < 4.5:
        problems.append("the contrast is " + str(contrast(page.BACKGROUND, page.WORDS)) + ": many people cannot read. It must be 4.5 or more")
    return problems


def make_html(page):
    """The page, in one file."""
    style = STYLE
    for word, colour in {"BACK": page.BACKGROUND, "WORDS": page.WORDS, "MAIN": page.MAIN}.items():
        style = style.replace(word, colour)
    cards = "".join("<article><h3>" + escape(project["title"]) + "</h3>" + "".join(
        "<p><strong>" + name + ":</strong> " + escape(project[part]) + "</p>" for part, name in PARTS.items()) + "</article>\n" for project in page.PROJECTS)
    return ('<!DOCTYPE html>\n<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            + '<meta name="robots" content="noindex"><title>' + escape(page.PSEUDONYM) + " - portfolio</title><style>" + style + "</style></head><body><main>\n<header><h1>"
            + escape(page.PSEUDONYM) + "</h1><p>" + escape(page.HELLO) + "</p></header>\n<h2>3 projects</h2>\n" + cards
            + "<h2>It did not work, so...</h2>\n<p>" + escape(page.PROBLEM) + "</p><p>" + escape(page.REPAIR) + "</p>\n<h2>Next</h2>\n<p>" + escape(page.NEXT)
            + "</p>\n<footer>Made in the programme AI Architects. I wrote this page, and I say what the AI did.</footer>\n</main></body></html>\n")


if __name__ == "__main__":   # only when we run THIS file
    role = ""
    while role not in ROLES:
        role = input("Your page: product, ai or code? ").strip().lower()
    page = load_page(role)
    found = find_problems(page)
    if found:
        print("Not yet:\n" + "\n".join("- " + problem for problem in found))
        raise SystemExit
    print("The pseudonym:", page.PSEUDONYM)
    if input("Is it your real name, or can a stranger find you with it? (y/n) ").strip().lower() != "n":
        print("Choose another pseudonym first. Nothing is saved.")
        raise SystemExit
    folder = FOLDER / ("portfolio_" + role)
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "index.html").write_text(make_html(page), encoding="utf-8")
    with zipfile.ZipFile(FOLDER.parent / "my_portfolio.zip", "w") as box:
        box.write(folder / "index.html", "index.html")
    print("\nSaved: my_tools/portfolio_" + role + "/index.html, and my_portfolio.zip to hand in."
          "\nIt is not online. Only your trainer can put it online, and only if your parents said yes.")
