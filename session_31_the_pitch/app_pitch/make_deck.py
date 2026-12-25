# ============================================================
# CENIT AI ARCHITECTS - Session 31 - MAKE THE DECK (ready to use)
# Free: python make_deck.py - It puts your 3 pieces together: my_deck.html (the slides) and my_talk.md (for you).
# The deck is one file. It opens in a browser, without the internet. Print it to get a PDF.
# ============================================================

from html import escape
from pathlib import Path

import hard_jury
import identity_card
import pitch_plan
import pitch_story
import public_page
from privacy_filter import find_personal
from public_examples import EXAMPLES
from show_proofs import make_facts

FOLDER = Path(__file__).resolve().parent / "my_tools"   # git ignores this folder
MAX_WORDS = 30   # on one slide, without the title
STYLE = """
*{box-sizing:border-box}html{font-size:min(1.7vw,3vh)}body{margin:0;background:BACK;color:WORDS;font-family:Georgia,serif}
section{display:none;width:100vw;height:100vh;padding:5rem 6rem;flex-direction:column;justify-content:center;border-left:1.2rem solid MAIN;position:relative}
section.on{display:flex}h1{font-size:3.4rem;margin:0 0 2rem;line-height:1.1}h2{font-size:1.2rem;margin:0 0 1rem;font-family:Arial,sans-serif;text-transform:uppercase;letter-spacing:.1em}
h2::after{content:"";display:block;width:5rem;height:.4rem;background:MAIN;margin-top:.6rem}
p,li{font-size:1.9rem;line-height:1.35;margin:0 0 1rem;font-family:Arial,sans-serif}small{position:absolute;right:3rem;bottom:2rem;font:1rem Arial,sans-serif}
.saved p,.saved li{font-size:1.45rem}
@media print{@page{size:13.33in 7.5in;margin:0}html{font-size:20px}section{display:flex;width:13.33in;height:7.45in;break-after:page;-webkit-print-color-adjust:exact;print-color-adjust:exact}}
"""
MOVE = """
const all=[...document.querySelectorAll("section")];let now=0;
function show(n){now=Math.max(0,Math.min(all.length-1,n));all.forEach((s,i)=>s.classList.toggle("on",i===now))}
document.onkeydown=e=>{if(["ArrowRight","PageDown"," ","Enter"].includes(e.key))show(Math.min(now+1,Math.max(now,all.length-2)));
if(["ArrowLeft","PageUp"].includes(e.key))show(now===all.length-1?3:now-1);if(e.key.toLowerCase()==="b")show(all.length-1)};
document.onclick=()=>show(Math.min(now+1,Math.max(now,all.length-2)));show(0);
"""


def make_slides():
    """The 6 slides: the name, the big sentence, and the lines."""
    story, plan = pitch_story, pitch_plan
    return {"title": (public_page.NAME, [identity_card.SLOGAN]),
            "problem": (story.PROBLEM, [story.MOMENT]),
            "solution": (story.SOLUTION, []),
            "demo": ("Let us show you", plan.DEMO_STEPS),
            "value": (story.VALUE, [item["we_say"] for item in story.PROOFS]),
            "next": (story.NEXT, ["Today: " + story.LIMIT])}


def find_problems():
    """Read the 6 slides like a jury. Return the list of the problems."""
    known = " ".join(make_facts() + [item["proof"] for item in pitch_story.PROOFS]
                     + [public_page.PROMISE, public_page.NAME, identity_card.SLOGAN, identity_card.DOES])
    problems = []
    for name, (big, lines) in make_slides().items():
        text = " ".join([big] + lines)
        if "TODO" in text or not text.strip():
            problems.append("the slide " + name + " is not finished")
            continue
        if len(text.split()) > MAX_WORDS:
            problems.append("the slide " + name + " has " + str(len(text.split())) + " words. " + str(MAX_WORDS) + " is the maximum: say it, do not write it")
        problems += ["the slide " + name + ": your filter finds " + found for found in find_personal(text)]
        problems += ["the slide " + name + ": \"" + word + "\" is an empty word" for word in pitch_story.find_empty(text)]
        problems += ["the slide " + name + ": where does the number " + number + " come from? Give the proof" for number in hard_jury.find_new_numbers(text, known)]
    seconds = pitch_plan.total(pitch_plan.TIMES)
    if not 0 < seconds <= pitch_plan.MAX_SECONDS:
        problems.append("the time: " + str(seconds) + " seconds. It must be " + str(pitch_plan.MAX_SECONDS) + " or less")
    return problems


def make_html():
    """The deck: the 6 slides, then the plan B with a saved example."""
    parts = []
    for number, (name, (big, lines)) in enumerate(make_slides().items(), 1):
        kind = "ol" if name == "demo" else "ul"
        body = "".join("<p>" + escape(line) + "</p>" for line in lines) if name in ["title", "problem", "next"] else (
            "<" + kind + ">" + "".join("<li>" + escape(line) + "</li>" for line in lines) + "</" + kind + ">" if lines else "")
        head = "" if name == "title" else "<h2>" + name + "</h2>"
        parts.append("<section>" + head + "<h1>" + escape(big) + "</h1>" + body + "<small>" + str(number) + " / 6</small></section>")
    steps = " ".join(pitch_plan.DEMO_STEPS).lower()
    example = next((item for item in EXAMPLES if item["title"].lower() in steps), EXAMPLES[0])   # the example of the demo
    parts.append('<section class="saved"><h2>plan B: a saved example</h2><h1>' + escape(example["title"]) + "</h1><p>" + escape(example["text"]) + "</p>"
                 + "".join("<p>" + escape(line) + "</p>" for line in example["reply"].split("\n") if line.strip())
                 + "<small>" + escape(public_page.SOURCES[example["source"]]) + "</small></section>")
    theme = {"BACK": identity_card.BACKGROUND, "WORDS": identity_card.WORDS, "MAIN": identity_card.MAIN}
    style = STYLE
    for word, colour in theme.items():
        style = style.replace(word, colour)
    return ('<!DOCTYPE html>\n<html lang="en"><head><meta charset="utf-8"><title>' + escape(public_page.NAME) + "</title><style>" + style
            + "</style></head><body>\n" + "\n".join(parts) + "\n<script>" + MOVE + "</script></body></html>\n")


def make_talk():
    """The sheet for the team: who speaks, how long, the positioning, the answers, the plan B."""
    plan = pitch_plan
    lines = ["# Our talk: " + public_page.NAME, "", "**Our positioning:** " + pitch_story.make_position(public_page.NAME, pitch_story.POSITION),
             "", "| Slide | Time | Who speaks |", "|---|---|---|"]
    lines += ["| " + name + " | " + plan.say_time(plan.TIMES[name]) + " | " + plan.SPEAKERS[name] + " |" for name in plan.SLIDES]
    lines += ["", "The total: " + plan.say_time(plan.total(plan.TIMES)), "", "**If the internet stops:** " + plan.PLAN_B, "", "## Our proofs", ""]
    lines += ["- " + item["we_say"] + " -> " + item["proof"] for item in pitch_story.PROOFS]
    lines += ["", "## The hard questions", ""]
    lines += ["- **" + item["question"] + "** " + item["answer"] + " Proof: " + item["proof"] for item in hard_jury.ANSWERS]
    return "\n".join(lines) + "\n"


def save():
    FOLDER.mkdir(exist_ok=True)
    (FOLDER / "my_deck.html").write_text(make_html(), encoding="utf-8")
    (FOLDER / "my_talk.md").write_text(make_talk(), encoding="utf-8")


if __name__ == "__main__":   # only when we run THIS file
    found = find_problems()
    print("\n".join("- " + problem for problem in found) or "The 6 slides are ready to be read.")
    save()
    print("\nSaved in my_tools: my_deck.html (right click, Download, then open it) and my_talk.md (for you)."
          "\nIn the deck: the arrows change the slide, and the key B opens the plan B.")
