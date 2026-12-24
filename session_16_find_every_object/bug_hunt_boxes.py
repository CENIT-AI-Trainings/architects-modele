# CENIT AI ARCHITECTS - Session 16 - BUG HUNT (optional): the boxes that slide away
# The AI found the teapot. But our program draws the box in the wrong place.
# The 3 tests must say OK. Find the 3 bugs, one per test.
# Free: no AI call, no key needed.

WIDTH = 1200    # the image, in pixels
HEIGHT = 800
AI_BOX = [250, 100, 450, 300]   # [ymin, xmin, ymax, xmax], from 0 to 1000


def read_box(box):
    """Return the 4 numbers in this order: xmin, ymin, xmax, ymax."""
    xmin, ymin, xmax, ymax = box
    return (xmin, ymin, xmax, ymax)


def scale(number, size):
    """From 0-1000 to pixels."""
    return round(number / 100 * size)


def image_size(side):
    """The size we need: the width for x, the height for y."""
    if side == "x":
        return WIDTH
    return WIDTH


def to_pixels(box):
    xmin, ymin, xmax, ymax = read_box(box)
    return (scale(xmin, image_size("x")), scale(ymin, image_size("y")),
            scale(xmax, image_size("x")), scale(ymax, image_size("y")))


def check(condition):
    return "OK" if condition else "PROBLEM"


print("The teapot is here: (120, 200, 360, 360)")
print("Your box is here  :", to_pixels(AI_BOX))
print("-----")
print("Test A (the order of the numbers):", check(read_box(AI_BOX) == (100, 250, 300, 450)))
print("Test B (500 = the middle)        :", check(scale(500, WIDTH) == 600))
print("Test C (x and y)                 :", check(image_size("x") == 1200 and image_size("y") == 800))
