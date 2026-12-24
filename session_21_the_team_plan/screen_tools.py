# ============================================================
# CENIT AI ARCHITECTS - Session 21 - SCREEN TOOLS (ready to use)
# Small functions to draw one part of a phone screen, and to save all the screens in one picture.
# You do not need to change this file.
# ============================================================

import unicodedata

try:
    from PIL import Image, ImageDraw, ImageFont
except ImportError:
    raise SystemExit("Pillow is missing. In the terminal: python -m pip install pillow")

WIDTH, HEIGHT = 360, 640
NAVY, GOLD, CREAM, WHITE, GREY = "#0E1528", "#C79A3B", "#F3ECDD", "#FFFFFF", "#6B7280"
FONTS = ["DejaVuSans-Bold.ttf", "arialbd.ttf", "Arial Bold.ttf"]   # Linux, Windows, Mac


def write(image, x, y, text, size, color, anchor="lt", width=300):
    """Write a text. A long line is cut; \\n in the text also starts a new line."""
    drawing = ImageDraw.Draw(image)
    font = None
    for name in FONTS:
        try:
            font = ImageFont.truetype(name, size)
            break
        except OSError:
            pass
    if font is None:   # simple font: no accents
        font = ImageFont.load_default(size)
        text = unicodedata.normalize("NFKD", text.replace("\u2019", "'")).encode("ascii", "ignore").decode()
    for paragraph in text.split("\n"):
        line = ""
        for word in paragraph.split() + [None]:
            if word is None or (line and drawing.textlength(line + " " + word, font=font) > width):
                drawing.text((x, y), line, font=font, fill=color, anchor=anchor)
                y = y + size + 8
                line = ""
            line = (line + " " + (word or "")).strip()


def new_screen():
    """An empty phone screen."""
    return Image.new("RGB", (WIDTH, HEIGHT), CREAM)


def add_title(image, text):
    """The navy bar at the top, with the title."""
    ImageDraw.Draw(image).rectangle((0, 0, WIDTH, 80), fill=NAVY)
    write(image, 30, 28, text, 22, CREAM)


def add_text(image, y, text):
    """The text of the screen."""
    write(image, 30, y, text, 18, NAVY)


def add_lines(image, y, lines):
    """Lines that are already cut: one under the other. A line that is too long leaves the screen!"""
    for number, line in enumerate(lines):
        write(image, 30, y + number * 23, line, 15, NAVY, width=100000)


def add_field(image, y, text):
    """The white box where the user writes."""
    ImageDraw.Draw(image).rectangle((30, y, 330, y + 110), fill=WHITE, outline=NAVY, width=2)
    write(image, 42, y + 14, text, 16, GREY, width=275)


def add_button(image, y, text):
    """One gold button."""
    ImageDraw.Draw(image).rounded_rectangle((30, y, 330, y + 54), 10, fill=GOLD)
    write(image, 180, y + 27, text, 18, NAVY, anchor="mm")


def save_board(screens, notes, filename):
    """All the screens in one picture. screens = {name: image}, notes = {name: a short text}."""
    board = Image.new("RGB", (40 + len(screens) * (WIDTH + 40), HEIGHT + 190), WHITE)
    for number, name in enumerate(screens):
        x = 40 + number * (WIDTH + 40)
        write(board, x, 22, str(number + 1) + ". " + name, 24, NAVY)
        board.paste(screens[name], (x, 65))
        ImageDraw.Draw(board).rectangle((x, 65, x + WIDTH, 65 + HEIGHT), outline=NAVY, width=3)
        write(board, x, HEIGHT + 82, notes[name], 15, GREY, width=WIDTH)
    board.save(filename)
    print("Saved:", filename + ". Click on the file to open it.")
