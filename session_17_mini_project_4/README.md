# Session 17 · Mini-project 4: from idea to poster

The Atlas Lights festival (an invented festival) needs posters. You type one sentence, your tool makes a poster that is ready to print.

**idea → recipe → picture → check → human → file**

1. `poster_tools.py`: ready to use, nothing to write. 5 tools: write, draw, look, human, save.
2. `poster_tool.py` (step 1): your prompt, your control, your chain.
3. `crash_test.py` (step 2): 3 ideas from a classmate, one fix, the same 3 ideas again.

Run from this folder: `python poster_tool.py`, then `python crash_test.py`. The tests are free.

You have 10 images and 30 text calls. One poster = 1 image + 2 text calls.

Your files are in the folder `posters`. Click on a file to see it.

## Choose your event

- a night of lanterns
- a race of small robots
- a giant book fair
- music on the roofs
- a garden of inventions
- or your own invented event

## The rules

- No real person, no brand, no photo of a learner.
- Each poster says "Picture made with AI". Our code writes it.
- The human decides: no "yes", no poster.
- No API key in your files.

## No key?

Choose `s`: the spare tools make the same chain with a spare picture. No call at all.

## On a PC

Install once: `py -m pip install requests pillow`. In Codespaces, if you see `Pillow is missing`: `python -m pip install pillow`.

## Your own README

Hand in a short file `MY_TOOL.md`: what your tool does, how to run it, one choice, one limit.

## Bug hunt (optional, at home, after you hand in)

`python bug_hunt_poster.py`: 3 bugs, no AI call.
