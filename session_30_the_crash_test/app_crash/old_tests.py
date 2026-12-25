# ============================================================
# CENIT AI ARCHITECTS - Session 30 - THE OLD TESTS (ready to use)
# Free: it never calls the AI. A fix can break something else: python old_tests.py
# ============================================================

import contextlib
import io
import logging
import os
import tempfile
from pathlib import Path

os.environ["STREAMLIT_BROWSER_GATHER_USAGE_STATS"] = "false"
logging.disable(logging.WARNING)

from streamlit.testing.v1 import AppTest

import ai_part
import app_brain
import connection
import consent_page
import history_page
import history_store
import privacy_filter
import test_texts
import address_rules
import make_public
import public_page
from find_old_name import find_left

HERE = Path(__file__).resolve().parent
LESSON = "Water boils at 100 degrees at sea level."
TECHNICAL = ["json", "file", "python", "database", "api", "session_state", "cookie"]
PAGE = "import streamlit as st, consent_page\nst.session_state['answer'] = consent_page.show_consent()"
STORE = """
import streamlit as st, consent_store as c, history_store as h
def look(): return [c.has_answered(), c.can_keep(), len(h.load_history())]
h.save_item({"date": "today", "subject": "S", "reply": "R"})
seen = [look()]
for step in [lambda: c.set_choice("yes"), c.ask_again, lambda: c.set_choice("no"), c.ask_again]:
    step()
    seen.append(look())
st.session_state["seen"] = seen
"""


def simple(sentence):
    return sentence.lower().replace(".", " ").replace(",", " ").replace("?", " ").replace(":", " ").split()


def shown(app):
    kinds = [app.title, app.subheader, app.markdown, app.caption, app.info, app.error, app.warning, app.text]
    return "\n".join(str(item.value) for kind in kinds for item in kind)


def click(app, label):
    return next(button for button in app.button if button.label == label).click().run()


def test_page():
    """Role product: consent_page.py."""
    sentences = [consent_page.WHAT, consent_page.WHY, consent_page.HOW_LONG, consent_page.SENT]
    buttons = [consent_page.YES, consent_page.NO]
    if any("TODO" in item or not item.strip() for item in sentences + buttons + [consent_page.TITLE]):
        return False
    if any(len(simple(item)) < 5 for item in sentences) or any(len(item.split()) > 4 for item in buttons) or len(set(buttons)) != 2:
        return False
    if any(word in simple(item) for item in sentences + buttons for word in TECHNICAL) or "ai" not in simple(consent_page.SENT):
        return False
    page = AppTest.from_string(PAGE, default_timeout=20).run()
    if page.exception or page.session_state["answer"] is not None or not all(item in shown(page) for item in sentences):
        return False
    if len(page.button) != 2 or len({button.proto.type for button in page.button}) != 1:   # no is as easy as yes
        return False
    answers = [click(AppTest.from_string(PAGE, default_timeout=20).run(), label).session_state["answer"] for label in buttons]
    return answers == ["yes", "no"]


def test_filter():
    """Role AI: privacy_filter.py."""
    find, words = privacy_filter.find_personal, privacy_filter.PRIVATE_WORDS
    if "TODO" in privacy_filter.WARNING or len(privacy_filter.WARNING.split()) < 5 or len(words) < 3:
        return False
    if any(len(item.strip()) < 4 or item != item.lower() for item in words):
        return False
    good = [LESSON, test_texts.NORMAL, "In 2027, 100 pupils read 35 books.", ""]
    return (all(find(text) == [] for text in good) and len(find("Write to sam@example.com")) == 1
            and all(len(find(text)) == 1 for text in ["Call 0600 000 000", "Call +212600000000"])
            and len(find("sam@example.com or 0600000000")) == 2
            and all(find("Hello. " + item.upper() + " ...") for item in words))


def test_store():
    """Role code: consent_store.py."""
    app = AppTest.from_string(STORE, default_timeout=20).run()
    return not app.exception and app.session_state["seen"] == [
        [False, False, 1], [True, True, 1], [False, False, 1], [True, False, 0], [False, False, 0]]


def new_visit():
    return AppTest.from_file(str(HERE / "app.py"), default_timeout=20).run()


def send(app, text):
    (list(app.text_area) + list(app.text_input))[0].set_value(text)
    return app.button[0].click().run()


def test_all():
    """The complete app, with your 3 pieces and a fake AI."""
    old = ai_part.REAL_AI, connection.has_key, connection.can_call, connection.ask_ai, app_brain.USE_MEMORY
    calls = []
    try:
        ai_part.REAL_AI, connection.has_key, connection.can_call = True, lambda: True, lambda: True
        connection.ask_ai, app_brain.USE_MEMORY = lambda sent: calls.append(sent) or ai_part.FAKE_REPLY, True
        page = new_visit()
        if page.title[0].value != consent_page.TITLE or list(page.text_area) + list(page.text_input):   # the question first
            return False
        page = send(click(page, consent_page.NO), LESSON)
        if ai_part.FAKE_REPLY not in shown(page) or history_store.load_history() != []:   # no: it works, and we keep nothing
            return False
        page = click(new_visit(), consent_page.YES)
        send(page, "Write to sam@example.com")
        if len(calls) != 1 or privacy_filter.WARNING not in shown(page):   # personal data never reaches the AI
            return False
        send(page, LESSON)
        if len(history_store.load_history()) != 1:
            return False
        page = click(new_visit(), consent_page.YES)
        send(page, LESSON)
        if len(calls[-1]) != 3:   # yes: the memory works
            return False
        page = click(new_visit(), consent_page.YES)
        page.button[1].click().run()
        if page.title[0].value != history_page.TITLE:
            return False
        page = click(new_visit(), consent_page.YES)
        page.button[2].click().run()   # the user changes their mind
        return (page.title[0].value == consent_page.TITLE and not click(page, consent_page.NO).exception
                and history_store.load_history() == [])
    finally:
        ai_part.REAL_AI, connection.has_key, connection.can_call, connection.ask_ai, app_brain.USE_MEMORY = old


def safe(test):
    """A test that crashes says 'not yet'. Each test has its own empty history."""
    old = history_store.HISTORY_FILE
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as folder:
        history_store.HISTORY_FILE = str(Path(folder) / "history.json")
        try:
            with contextlib.redirect_stdout(io.StringIO()):   # the fake problems stay silent
                return "OK" if test() else "not yet"
        except Exception:
            return "not yet"
        finally:
            history_store.HISTORY_FILE = old


TESTS = {"the question before we keep (session 27)": test_page, "the privacy filter (session 27)": test_filter,
         "the choice of the user (session 27)": test_store, "the complete app (session 27)": test_all}


def find_broken():
    """Return the list of what does not work any more."""
    broken = [name for name, test in TESTS.items() if safe(test) != "OK"]
    broken += ["the public app (session 28): " + problem for problem in make_public.find_problems()]
    broken += ["the name (session 29): the old name is in " + file + ", line " + str(number) for file, number in find_left()]
    address = address_rules.make_address(public_page.NAME)
    return broken + ["the address (session 29): " + problem for problem in address_rules.find_problems(address)]


if __name__ == "__main__":   # only when we run THIS file
    print("We try everything again. It takes some seconds...")
    print("\n".join("- BROKEN: " + problem for problem in find_broken()) or "Everything still works.")
