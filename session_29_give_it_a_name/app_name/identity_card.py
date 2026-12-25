# ============================================================
# CENIT AI ARCHITECTS - Session 29 - THE IDENTITY CARD
# Written by the role PRODUCT, on the branch identity.
# Before we look for a name, we say who the product is.
# ============================================================

# STEP 1 - TODO: the words of YOUR product. No name of a person, no name of a school!
OLD_NAME = "TODO"   # the name of the product today, exactly as in public_page.py
DOES = "TODO"       # one sentence: what does it do?
FOR_WHO = "TODO"    # one sentence: for who, and when?
SLOGAN = "TODO"     # 3 to 8 words, easy to remember

# STEP 2 - TODO: 3 words. What must the visitor feel? For example "calm"
FEELING = []

# STEP 3 - TODO: 3 colours. A colour is # and 6 signs, for example "#1A2B3C"
BACKGROUND = "TODO"   # the page
WORDS = "TODO"        # the text. Everybody must be able to read it on BACKGROUND!
MAIN = "TODO"         # the colour of the brand


def make_theme():
    """The colours of the public app."""
    # STEP 4 - TODO: return {"primaryColor": MAIN, "backgroundColor": BACKGROUND, "textColor": WORDS}
    return {}


def describe():
    """Ready to use. The text that we give to the AI."""
    return "The product: " + DOES + "\nFor: " + FOR_WHO + "\nThe visitor must feel: " + ", ".join(FEELING)


def light(colour):
    """Ready to use. How bright is this colour? From 0 (black) to 1 (white)."""
    parts = [int(colour[start:start + 2], 16) / 255 for start in (1, 3, 5)]
    red, green, blue = [part / 12.92 if part <= 0.04045 else ((part + 0.055) / 1.055) ** 2.4 for part in parts]
    return 0.2126 * red + 0.7152 * green + 0.0722 * blue


def contrast(first, second):
    """Ready to use. 1 = the same colour, 21 = black on white. Under 4.5, many people cannot read."""
    high, low = sorted([light(first), light(second)], reverse=True)
    return round((high + 0.05) / (low + 0.05), 1)


if __name__ == "__main__":   # only when we run THIS file
    print(describe())
    print("Contrast:", contrast(BACKGROUND, WORDS) if "TODO" not in [BACKGROUND, WORDS] else "choose the colours first", "(4.5 or more)")
