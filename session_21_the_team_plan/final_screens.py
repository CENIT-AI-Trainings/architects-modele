# ============================================================
# CENIT AI ARCHITECTS - Session 21 - THE FINAL SCREEN
# Our mock-up had perfect words. A real AI writes more, or less. Does the text stay on the screen?
# Tests A to C are free: they never call the AI.
# ============================================================

from saved_replies import REPLIES
from screen_tools import add_button, add_lines, add_title, new_screen, save_board
from team_tools import add_to_file, ask_ai, human_ai

LINE = 28        # letters on one line
MAX_LINES = 12   # lines on the result screen
TOO_LONG = "(...) The reply was cut."

# STEP 1 - TODO: the result screen of YOUR project, and what your code asks the AI
TITLE = ""        # 1 to 3 words
NOTE = "The AI can make mistakes."
BUTTONS = []      # 1 or 2 buttons, for example ["Check my answers", "New lesson"]
REQUEST = ""      # the message for the AI, with one invented example inside
LIMIT = 0         # the maximum number of words that we ask for. Choose it after your first picture!


def cut_lines(text, width):
    """Cut a text into lines. No line is longer than width (we never cut a word)."""
    # STEP 2 - TODO: delete the line "return [text]", then:
    #   lines = []   and   line = ""
    #   for each word in text.split():
    #       if line is empty                        -> line = word
    #       elif line + " " + word is short enough  -> line = line + " " + word     (help: len(...) <= width)
    #       else                                    -> add line to lines, then line = word
    #   after the loop: if line is not empty, add it to lines
    return [text]


def fits(lines):
    """True if all the lines have a place on the screen."""
    # STEP 3 - TODO: compare the number of lines with MAX_LINES
    return True


def shorten(lines):
    """Too many lines? Keep the first ones, and SAY that the reply was cut."""
    # STEP 4 - TODO: if the lines do not fit:
    #   return the first MAX_LINES - 1 lines + [TOO_LONG]     (help: lines[:5] gives the first 5 lines)

    return lines


def all_lines(text):
    """Ready to use. An AI writes **stars** and starts new lines: we clean, then we cut each part."""
    lines = []
    for part in text.replace("**", "").split("\n"):
        if part.strip():
            lines = lines + cut_lines(part, LINE)
    return lines


def draw_result(text):
    """Ready to use. The result screen, with this reply of the AI."""
    image = new_screen()
    add_title(image, TITLE)
    add_lines(image, 100, shorten(all_lines(text)))
    add_lines(image, 420, cut_lines(NOTE, LINE))
    for number, name in enumerate(BUTTONS):
        add_button(image, 480 + number * 70, name)
    return image


def make_picture(replies, filename):
    """Ready to use. One screen for each reply, in one picture. Return the report."""
    images, notes = {}, {}
    for name in replies:
        lines = all_lines(replies[name])
        images[name] = draw_result(replies[name])
        notes[name] = (str(len(replies[name].split())) + " words, " + str(len(lines)) + " lines: "
                       + ("it fits" if fits(lines) else "TOO LONG"))
        print(name + ":", notes[name])
    save_board(images, notes, filename)
    return ["- " + name + ": " + notes[name] for name in notes]


def check(condition):
    return "OK" if condition else "not yet"


if __name__ == "__main__":   # only when we run THIS file
    lines20 = [str(number) for number in range(20)]
    print("Test A (cut the lines)  :", check(
        cut_lines("we test our screens", 10) == ["we test", "our", "screens"]
        and cut_lines("we test", 7) == ["we test"] and cut_lines("", 10) == []))
    print("Test B (does it fit?)   :", check(fits(lines20[:12]) and not fits(lines20[:13])))
    print("Test C (say it was cut) :", check(
        shorten(lines20) == lines20[:11] + [TOO_LONG] and shorten(lines20[:12]) == lines20[:12]))

    if not (TITLE and BUTTONS and REQUEST):
        print("My result screen        : not yet. Write STEP 1.")
    else:
        make_picture(REPLIES, "test_result.png")
        choice = input("1 = the real AI (2 calls), h = a classmate plays the AI, other = stop: ").strip().lower()
        if choice in ["1", "h"] and LIMIT == 0:
            print("Choose your LIMIT first (STEP 1). How many words fit on your screen?")
        elif choice in ["1", "h"]:
            speak = ask_ai if choice == "1" else human_ai
            with_limit = REQUEST + "\nUse " + str(LIMIT) + " words maximum. No introduction."
            replies = {}
            for name, message in [("no limit", REQUEST), ("limit " + str(LIMIT), with_limit)]:
                reply = speak(message)
                if not reply:
                    break
                replies[name] = reply
            if len(replies) == 2:
                report = make_picture(replies, "final_result.png")
                add_to_file("my_limit.md", ["## My limit: " + str(LIMIT) + " words ("
                                            + ("AI" if choice == "1" else "classmate") + ")", ""] + report)
