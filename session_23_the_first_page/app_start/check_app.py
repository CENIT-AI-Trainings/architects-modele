# ============================================================
# CENIT AI ARCHITECTS - Session 23 - CHECK THE APP (ready to use)
# Free: it never calls the AI. Run it from the repository of your team: python check_app.py
# Tests A, B, C = one test for each role. Test D = the complete path.
# ============================================================

import logging
import os
import zipfile
from pathlib import Path

os.environ["STREAMLIT_BROWSER_GATHER_USAGE_STATS"] = "false"
logging.disable(logging.WARNING)

from streamlit.testing.v1 import AppTest

import ai_part
import start_page
from check_repo import KEY, git

HERE = Path(__file__).resolve().parent
PIECES = {"product": "start_page.py", "ai": "ai_part.py", "code": "app.py"}
LESSON = "Water boils at 100 degrees at sea level."
WARNING = "The AI can make mistakes. Check the answer."
real_page, real_reply = start_page.show_start_page, ai_part.get_reply


def no_call(prompt):
    return "TEST: " + prompt


def open_app(page=real_page, reply=real_reply):
    """Open the app without a browser. We can replace the page or the AI part."""
    start_page.show_start_page, ai_part.get_reply = page, reply
    return AppTest.from_file(str(HERE / "app.py"), default_timeout=20).run()


def simple_page():
    import streamlit as st
    text = st.text_area("Text")
    return text if st.button("Go") else None


def write_and_click(app, text):
    app.text_area[0].set_value(text)
    return app.button[0].click().run()


def is_result(app):
    return not app.exception and [title.value for title in app.title] == ["Your result"]


def test_page():
    """Role product."""
    words = [start_page.TITLE, start_page.HELP, start_page.BUTTON]
    if any(not word.strip() or "TODO" in word for word in words):
        return False
    seen = []
    app = open_app(reply=lambda text: seen.append(text) or "ok")
    if app.exception or len(app.text_area) + len(app.text_input) != 1 or len(app.button) != 1 or seen:
        return False
    box = (list(app.text_area) + list(app.text_input))[0]
    box.set_value(LESSON)
    app.button[0].click().run()
    return seen == [LESSON]


def test_ai():
    """Role AI."""
    old = ai_part.REAL_AI, ai_part.ask_ai
    try:
        ai_part.ask_ai = no_call
        ai_part.REAL_AI = False
        fake = real_reply(LESSON)
        ai_part.REAL_AI = True
        real = real_reply(LESSON)
        ai_part.ask_ai = lambda prompt: None
        nothing = real_reply(LESSON)
    finally:
        ai_part.REAL_AI, ai_part.ask_ai = old
    prompt = ai_part.make_prompt(LESSON)
    return (fake == ai_part.FAKE_REPLY and len(fake.split()) >= 5 and "TODO" not in fake and LESSON in prompt
            and len(prompt.replace(LESSON, "").split()) >= 15 and real == "TEST: " + prompt and nothing is None)


def test_path():
    """Role code. The page and the AI part are replaced: this test does not need your team."""
    calls = []

    def reply(text):
        calls.append(text)
        return None if text == "no answer" else "A reply"

    empty = write_and_click(open_app(simple_page, reply), "   ")
    long = write_and_click(open_app(simple_page, reply), "word " * 151)
    if calls or is_result(empty) or is_result(long) or not empty.warning or not long.warning:
        return False
    if "empty" not in empty.warning[0].value.lower() or "long" not in long.warning[0].value.lower():
        return False
    limit = write_and_click(open_app(simple_page, reply), "word " * 150)
    silent = write_and_click(open_app(simple_page, reply), "no answer")
    return is_result(limit) and not is_result(silent) and bool(silent.error)


def test_all():
    """The complete path, with the three real pieces and the fake reply."""
    old, ai_part.REAL_AI = ai_part.REAL_AI, False
    try:
        app = open_app()
        box = (list(app.text_area) + list(app.text_input))[0]
        box.set_value(LESSON)
        app.button[0].click().run()
        shown = [text.value for text in app.markdown] + [text.value for text in app.caption]
        if not is_result(app) or ai_part.FAKE_REPLY not in shown or WARNING not in shown:
            return False
        app.button[0].click().run()
        return not app.exception and [title.value for title in app.title] == [start_page.TITLE]
    finally:
        ai_part.REAL_AI = old


def safe(test):
    """A test that crashes says 'not yet'."""
    try:
        return "OK" if test() else "not yet"
    except Exception:
        return "not yet"
    finally:
        start_page.show_start_page, ai_part.get_reply = real_page, real_reply


if __name__ == "__main__":   # only when we run THIS file
    page, ai, path = safe(test_page), safe(test_ai), safe(test_path)
    everything = safe(test_all) if [page, ai, path] == ["OK"] * 3 else "not yet"
    lines = ["Test A (the start page, product):  " + page, "Test B (the AI part, ai):          " + ai,
             "Test C (the path, code):           " + path, "Test D (from start to result):     " + everything]
    print("\n".join(lines))
    branch = git("branch", "--show-current")[1]
    problems = []
    if git("status", "--porcelain")[1]:
        problems.append("some changes are not in a commit (look: git status)")
    if ai_part.REAL_AI:
        problems.append("REAL_AI is True: each click costs 1 call. Put False before you commit")
    if everything != "OK":
        problems.append("test D: bring the 3 pieces together in main, then git pull")
    if git("grep", "-l", "-i", "-e", KEY + "v")[1] or git("log", "--format=%h", "-S" + KEY + "v")[1]:
        problems.append("STOP! There is a key in the repository. Tell your trainer now.")
    print("\nBranch:", branch)
    print("\n".join("- PROBLEM: " + problem for problem in problems) or "No problem found.")
    if any(problem.startswith("STOP") for problem in problems):
        print("No .zip: tell your trainer first.")
    elif input("\nz = make the .zip now, other = stop: ").strip().lower() == "z":
        role = input("Your role (product, ai or code): ").strip().lower()
        report = ["# My skeleton", "", "- My role: " + (role if role in PIECES else "?"), "- Branch: " + branch, ""]
        report += ["```"] + lines + ["", git("log", "--graph", "--oneline", "-20")[1], "```", ""]
        report += ["- PROBLEM: " + problem for problem in problems] or ["No problem found."]
        report += ["", "The first place where the tester stopped: " + input("Where did the tester stop first? "),
                   "What we change: " + input("The ONE thing you change: ")]
        (HERE / "repo_report.md").write_text("\n".join(report) + "\n", encoding="utf-8")
        with zipfile.ZipFile(HERE / "my_skeleton.zip", "w") as folder:
            for name in ["repo_report.md"] + list(PIECES.values()):
                folder.write(HERE / name, name)
        print("Saved: my_skeleton.zip")
