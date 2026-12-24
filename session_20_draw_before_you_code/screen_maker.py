# ============================================================
# CENIT AI ARCHITECTS - Session 20 - THE SCREEN MAKER
# Your journey (user_journey.py) + your words = the first mock-ups of your product.
# Tests A to C are free: they never call the AI.
# ============================================================

from screen_tools import GOLD, NAVY, WHITE, add_button, add_field, add_text, add_title, new_screen, save_board
from team_tools import add_to_file, ask_ai, human_ai
from user_journey import SCREENS, is_click

MAX_WORDS = 20     # on one screen
MAX_BUTTONS = 2    # on one screen

# STEP 1 - TODO: the words of each screen. The buttons come from your journey!
#   title: 1 to 3 words   text: 20 words maximum   field: the help inside the box ("" = no box)
#   In the text, \n starts a new line: "Question 1\nQuestion 2"
PAGES = {
    "home": {"title": "", "text": "", "field": ""},
    "waiting": {"title": "", "text": "", "field": ""},
    "result": {"title": "", "text": "", "field": ""},
    "problem": {"title": "", "text": "", "field": ""},   # say what happened AND what to do now
}


def button_y(number):
    """Button 0 is at 480. Each next button is 70 lower: 480, 550..."""
    # STEP 2 - TODO: return the good number
    return 0


def draw_screen(page, buttons):
    """Draw one screen: title, text, box (if there is one), buttons."""
    image = new_screen()
    # STEP 3 - TODO:
    #   add_title(image, the title of the page)
    #   add_text(image, 110, the text of the page)
    #   if the field is not empty: add_field(image, 300, the field of the page)
    #   for each button: add_button(image, its y, its name)     (help: enumerate(buttons) gives number, name)

    return image


def find_problems(page, buttons):
    """Our code checks one screen. Return a list of problems (empty = no problem)."""
    problems = []
    # STEP 4 - TODO:
    #   the title is empty                   -> add "no title"
    #   more words than MAX_WORDS in text    -> add "too much text"
    #   more buttons than MAX_BUTTONS        -> add "too many buttons"

    return problems


def describe(pages, screens):
    """Our screens in words, for the AI (it does not see the picture)."""
    lines = []
    for name in pages:
        page = pages[name]
        lines.append("Screen " + name + ": title '" + page["title"] + "', text '" + page["text"] + "', box '"
                     + page["field"] + "', actions " + str(screens.get(name, {})))
    return "\n".join(lines)


def check(condition):
    return "OK" if condition else "not yet"


if __name__ == "__main__":   # only when we run THIS file
    from PIL import ImageColor
    fake = {"title": "T", "text": "hello", "field": "write"}
    gold, navy, white = [ImageColor.getrgb(color) for color in (GOLD, NAVY, WHITE)]
    full, empty = draw_screen(fake, ["one", "two"]), draw_screen(dict(fake, field=""), ["one"])
    print("Test A (place of the buttons):", check([button_y(0), button_y(1), button_y(2)] == [480, 550, 620]))
    print("Test B (the drawing)         :", check(
        full.getpixel((5, 5)) == navy and full.getpixel((320, 400)) == white
        and full.getpixel((40, 507)) == gold and full.getpixel((40, 577)) == gold
        and empty.getpixel((320, 400)) != white and empty.getpixel((40, 577)) != gold
        and any(full.getpixel((x, y)) == navy for x in range(30, 100) for y in range(105, 135))))
    long = dict(fake, title="", text="word " * 21)
    print("Test C (our code checks)     :", check(
        find_problems(fake, ["one", "two"]) == [] and find_problems(dict(fake, text="word " * 20), []) == []
        and find_problems(long, ["1", "2", "3"]) == ["no title", "too much text", "too many buttons"]))

    if not all(page["title"] and page["text"] for page in PAGES.values()) or not any(SCREENS.values()):
        print("My screens                   : not yet. Write STEP 1, and finish user_journey.py.")
    else:
        images, notes = {}, {}
        for name in PAGES:
            actions = SCREENS[name]   # KeyError? Use the same names in the two files
            buttons = [button for button in actions if is_click(button)]
            images[name] = draw_screen(PAGES[name], buttons)
            notes[name] = "  |  ".join(button + " -> " + actions[button] for button in actions)
            print(name + ":", ", ".join(find_problems(PAGES[name], buttons)) or "no problem")
        save_board(images, notes)
        choice = input("1 = the AI plays a lost user (1 call), h = a classmate plays, other = stop: ").strip().lower()
        if choice in ["1", "h"]:
            reply = (ask_ai if choice == "1" else human_ai)(
                "You see this app for the first time. You are in a hurry and a little lost. Here are its screens.\n"
                + describe(PAGES, SCREENS)
                + "\nAsk the 3 most important questions of a lost user. One short question per line. Do not give solutions.")
            if reply:
                print(reply)
                add_to_file("lost_user.md", ["## Questions of the lost user ("
                                             + ("AI" if choice == "1" else "classmate") + ")", "", reply])
                print("Choose ONE question. Change one screen, then run again.")
