# ============================================================
# CENIT AI ARCHITECTS - Session 16 - COUNT THE STOCK
# An item = {"label": "lamp", "box_2d": [100, 200, 500, 600]}
# Tests A to E are free: they never call the AI.
# ============================================================

import csv

from box_tools import ask_boxes, draw_boxes, load_items, load_truth, overlap, save_items, shelf_file
from detect import LABELS, detect, to_pixels


def remove_doubles(items):
    """Sometimes the AI gives the same object twice. Keep it only once."""
    kept = []
    for item in items:
        double = False
        # STEP 1 - TODO: for each other of kept:
        #   if it has the same label AND overlap(item["box_2d"], other["box_2d"]) > 0.7, then double = True

        if not double:
            kept.append(item)
    return kept


def count_labels(items):
    """Return {"bowl": 2, "lamp": 1}: how many objects for each label?"""
    counts = {}
    # STEP 2 - TODO: for each item, add 1 to counts[item["label"]]. Tip: counts.get(label, 0) + 1

    return counts


def compare(counts, truth):
    """Return only the differences: {"bowl": -1} = one bowl is missing, {"lamp": 1} = one lamp too many."""
    differences = {}
    for label in LABELS:
        # STEP 3 - TODO: difference = number counted - real number. Keep it only if it is not 0.
        #   Tip: counts.get(label, 0) and truth.get(label, 0)
        pass
    return differences


# STEP 4 - TODO: AFTER you look at the 4 images with boxes, write your decision
BEST_SHELF = ""       # where does the AI count well? Use a number.
HUMAN_CHECK = ""      # which shelf must a human check? Why?
LIMIT = ""            # the count is correct: does it prove that every box is correct?


def shelf_text(number, items):
    """The part of the report about one shelf."""
    counts = count_labels(items)
    truth = load_truth(number)
    lines = ["## Shelf " + str(number), "", "| label | counted | truth |", "|---|---|---|"]
    for label in LABELS:
        if counts.get(label, 0) or truth.get(label, 0):
            lines.append("| " + label + " | " + str(counts.get(label, 0)) + " | " + str(truth.get(label, 0)) + " |")
    differences = compare(counts, truth)
    lines.append("\nDifferences: " + (str(differences) if differences else "none"))
    return "\n".join(lines) + "\n"


def write_list():
    """Write object_list.csv (one line per object) and inventory.md (the report)."""
    parts = ["# Inventory of the cooperative\n"]
    rows = []
    for number in range(1, 5):
        items = load_items(number)
        if items is None:
            parts.append("## Shelf " + str(number) + "\n\nNot tested.\n")
            continue
        items = remove_doubles(items)
        parts.append(shelf_text(number, items))
        for position, item in enumerate(items, start=1):
            rows.append([number, position, item["label"]] + item["box_2d"])
    parts.append("## My decision\n\n- The AI counts well here: " + BEST_SHELF + "\n- A human must check: " + HUMAN_CHECK
                 + "\n- What a correct count does not prove: " + LIMIT + "\n")
    with open("object_list.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["shelf", "object", "label", "ymin", "xmin", "ymax", "xmax"])
        writer.writerows(rows)
    with open("inventory.md", "w", encoding="utf-8") as file:
        file.write("\n".join(parts))
    print("\n".join(parts))
    print("Saved: object_list.csv (" + str(len(rows)) + " objects) and inventory.md")


def check(condition):
    return "OK" if condition else "not yet"


if __name__ == "__main__":   # only when we run THIS file
    bowl = {"label": "bowl", "box_2d": [100, 100, 300, 300]}
    same = {"label": "bowl", "box_2d": [102, 101, 301, 304]}
    behind = {"label": "bowl", "box_2d": [100, 220, 300, 420]}
    lamp = {"label": "lamp", "box_2d": [100, 100, 300, 300]}
    print("Test A (the same bowl, twice) :", check(remove_doubles([bowl, same]) == [bowl]))
    print("Test B (keep the real objects):", check(remove_doubles([bowl, same, behind, lamp]) == [bowl, behind, lamp]))
    print("Test C (count)                :", check(count_labels([bowl, behind, lamp]) == {"bowl": 2, "lamp": 1}))
    print("Test D (differences)          :", check(
        compare({"bowl": 2, "lamp": 1, "rug": 1}, {"bowl": 3, "lamp": 1}) == {"rug": 1, "bowl": -1}))
    print("Test E (your decision)        :", check(BEST_SHELF and HUMAN_CHECK and LIMIT))

    choice = input("1 to 4 = send this shelf, r = write the object list (free), other = stop: ").strip().lower()
    if choice in ["1", "2", "3", "4"]:
        items = detect(shelf_file(choice), ask_boxes)
        if items is None:
            print("No list to read. Nothing is saved.")
        else:
            save_items(choice, items)
            draw_boxes(shelf_file(choice), remove_doubles(items), to_pixels)
            print("\n" + shelf_text(choice, remove_doubles(items)))
    elif choice == "r":
        write_list()

# BONUS - Send shelf 3 again with a better prompt. Is the hidden bowl found now?
#   Change only ONE sentence at a time, and write what changed.
