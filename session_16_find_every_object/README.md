# Session 16 · Find every object

Last time, one image got one label. Today, the AI must find **each** object and draw a box around it. The craft cooperative wants to count its stock.

1. `box_tools.py`: ready to use, nothing to write. It sends one shelf, counts your calls and draws the boxes.
2. `detect.py` (exercise 1): your prompt, your control, your boxes in pixels.
3. `inventory.py` (exercise 2): count, compare with the truth, write the object list.

`shelves` contains 4 drawings. `truth.csv` contains the real number of objects, counted by a human.

Run from this folder: `python detect.py`, then `python inventory.py`. The tests are free. You have 40 calls: one call = one shelf.

To see your boxes, open `boxes_shelf_1.png` in VS Code (click on the file).

## The labels

teapot, lamp, rug, bowl, unknown.

## A box

`[ymin, xmin, ymax, xmax]`, from 0 to 1000. **y comes first**: top, left, bottom, right.

## The rules

- Never send a photo of a real person, or your own photos.
- No API key in your files.

## On a PC

Install once: `py -m pip install requests pillow`. In Codespaces, if you see `No module named 'PIL'`: `python -m pip install pillow`.

## Bug hunt (optional, at home, after you hand in)

`python bug_hunt_boxes.py`: 3 bugs, no AI call.
