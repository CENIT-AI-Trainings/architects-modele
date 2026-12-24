# Session 15 · What does the AI see?

An invented craft cooperative wants to sort its pictures. You test two AIs, then you write a report.

1. `vision_tools.py`: ready to use, nothing to write. It sends one image and counts your calls.
2. `classify.py` (exercise 1): your labels, your rules, your control.
3. `report.py` (exercise 2): two models, two grids, one decision.

`photos` contains 12 drawings. `truth.csv` contains the correct answers.

Run from this folder: `python classify.py`, then `python report.py`. The tests are free. You have 60 calls: 12 images with 2 models = 24 calls. The results are saved, so the report itself is free.

## The labels

teapot, lamp, rug, bowl, unknown.

The rule of the cooperative: no object of the list, or two of them, is `unknown`. A human decides.

## The rules

- Never send a photo of a real person, or your own photos.
- No API key in your files.

## Bug hunt (optional, at home, after you hand in)

`python bug_hunt_classifier.py`: 3 bugs, no AI call.
