# ============================================================
# CENIT AI ARCHITECTS - Session 16 - FOUR NUMBERS, ONE BOX
# The AI looks at a shelf and gives one label and one box per object.
# A box = [ymin, xmin, ymax, xmax], from 0 to 1000. y comes first!
# Tests A to E are free: they never call the AI.
# ============================================================

from box_tools import ask_boxes, draw_boxes, four_numbers, read_list, save_items, shelf_file

LABELS = ["teapot", "lamp", "rug", "bowl", "unknown"]


def build_prompt(labels):
    """Return the prompt: the task, the labels, the box, the format."""
    # STEP 1 - TODO: complete this text. Say:
    #   find EVERY object on the shelf, one item for each object, also the partly hidden ones
    #   use only these labels (add them with ", ".join(labels)), and unknown for another object
    #   the box: "box_2d" is [ymin, xmin, ymax, xmax], normalized from 0 to 1000
    #   answer only with a JSON list: [{"label": "...", "box_2d": [ymin, xmin, ymax, xmax]}]
    text = "What is on this shelf?"

    return text


def good_item(item, labels):
    """True if our program can use this object."""
    if not isinstance(item, dict) or item.get("label") not in labels:
        return False
    if not four_numbers(item.get("box_2d")):
        return False
    ymin, xmin, ymax, xmax = item["box_2d"]
    # STEP 2 - TODO: return True only if the box is possible:
    #   the top is above the bottom, the left is before the right, everything is between 0 and 1000
    #   Tip: 0 <= ymin < ymax <= 1000

    return True


def to_pixels(box, width, height):
    """[ymin, xmin, ymax, xmax] from 0 to 1000 -> (left, top, right, bottom) in pixels."""
    ymin, xmin, ymax, xmax = box
    # STEP 3 - TODO: x numbers use the width, y numbers use the height.
    #   Example: left = round(xmin / 1000 * width)
    left = top = right = bottom = 0

    return (left, top, right, bottom)


def detect(name, ask):
    """Shelf -> prompt -> AI -> control -> list of objects. None if we cannot read the reply."""
    # STEP 4 - TODO:
    #   items = read_list(ask(name, the prompt))
    #   if items is None, return None
    #   return a list with only the good items. Tip: good_item(item, LABELS)

    return None


def check(condition):
    return "OK" if condition else "not yet"


if __name__ == "__main__":   # only when we run THIS file
    lamp = {"label": "lamp", "box_2d": [100, 200, 500, 600]}
    prompt = build_prompt(["cat", "dog"])
    print("Test A (the prompt)          :", check(all(
        word in prompt for word in ["cat, dog", "unknown", "[ymin, xmin, ymax, xmax]", "1000", "JSON"])))
    print("Test B (impossible boxes)    :", check(good_item(lamp, LABELS) and not any(
        good_item({"label": "lamp", "box_2d": box}, LABELS)
        for box in [[500, 200, 100, 600], [100, 600, 500, 200], [100, 200, 500, 1200], [-5, 200, 500, 600]])))
    print("Test C (from 1000 to pixels) :", check(to_pixels([100, 200, 500, 600], 1200, 800) == (240, 80, 720, 400)))
    reply = '[{"label": "lamp", "box_2d": [100, 200, 500, 600]}, {"label": "cat", "box_2d": [1, 2, 3, 4]}]'
    print("Test D (the chain)           :", check(detect("x.png", lambda name, prompt: reply) == [lamp]))
    print("Test E (nothing or no reply?):", check(
        detect("x.png", lambda name, prompt: "[]") == []
        and detect("x.png", lambda name, prompt: "I see a lamp!") is None
        and detect("x.png", lambda name, prompt: None) is None))

    number = input("Send one shelf: write 1 to 4. Other = stop: ").strip()
    if number in ["1", "2", "3", "4"]:
        items = detect(shelf_file(number), ask_boxes)
        if items is None:
            print("No list to read. Nothing is saved.")
        else:
            for position, item in enumerate(items, start=1):
                print(position, item["label"], item["box_2d"])
            print("Objects found:", len(items))
            save_items(number, items)
            draw_boxes(shelf_file(number), items, to_pixels)
