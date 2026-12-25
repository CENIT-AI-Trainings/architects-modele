# ============================================================
# CENIT AI ARCHITECTS - Session 26 - CHECK THE APP (ready to use, new version)
# Free: it never calls the AI, and it never touches your real history.
# Run it from the repository of your team: python check_app.py
# Tests A, B, C = one test for each role. Test D = the complete app.
# ============================================================

import contextlib
import io
import logging
import os
import tempfile
import zipfile
from pathlib import Path

os.environ["STREAMLIT_BROWSER_GATHER_USAGE_STATS"] = "false"
logging.disable(logging.WARNING)

from streamlit.testing.v1 import AppTest

import ai_part
import app_brain
import connection
import history_page
import history_store
import memory_rules
import messages
from check_repo import git
from key_inspection import find_leaks

HERE = Path(__file__).resolve().parent
LESSON = "Water boils at 100 degrees at sea level."
TECHNICAL = ["json", "file", "disk", "python", "database", "api"]
PIECES = ["history_page.py", "memory_rules.py", "history_store.py", "app_brain.py", "app.py", ".gitignore", "README.md"]
PAGE = "import streamlit as st, history_page\nst.session_state['choice'] = history_page.show_history(st.session_state['items'])"


def example_items(number):
    return [{"date": "2027-01-0" + str(n), "subject": "Subject" + str(n), "reply": "Reply" + str(n)} for n in range(1, number + 1)]


def shown(app):
    kinds = [app.title, app.subheader, app.markdown, app.caption, app.info, app.error, app.warning, app.text]
    return "\n".join(str(item.value) for kind in kinds for item in kind)


def click(app, label):
    return next(button for button in app.button if button.label == label).click().run()


def open_page(items):
    app = AppTest.from_string(PAGE, default_timeout=20)
    app.session_state["items"] = items
    return app.run()


def test_page():
    """Role product: history_page.py."""
    words = [history_page.TITLE, history_page.WHAT_WE_KEEP, history_page.EMPTY, history_page.BACK, history_page.CLEAR]
    if any("TODO" in item or not item.strip() for item in words) or history_page.BACK == history_page.CLEAR:
        return False
    if any(word in item.lower().replace(".", " ").replace(",", " ").split() for item in words for word in TECHNICAL):
        return False
    empty, full = open_page([]), open_page(example_items(3))
    if empty.exception or full.exception or history_page.EMPTY not in shown(empty) or history_page.EMPTY in shown(full):
        return False
    page = "\n".join(str(item.value) for item in full.main if hasattr(item, "value"))
    if not all(item[key] in page for item in example_items(3) for key in item) or page.index("Reply3") > page.index("Reply1"):
        return False
    return (full.session_state["choice"] is None and click(full, history_page.BACK).session_state["choice"] == "back"
            and click(open_page(example_items(3)), history_page.CLEAR).session_state["choice"] == "clear")


def test_rules():
    """Role AI: memory_rules.py."""
    long_text = " ".join("word" + str(n) for n in range(40))
    item = memory_rules.make_item(long_text, "A reply")
    if "TODO" in memory_rules.INTRO or len(memory_rules.INTRO.split()) < 12 or set(item) != {"date", "subject", "reply"}:
        return False
    if item["reply"] != "A reply" or not item["subject"].startswith("word0 word1") or "word6" in str(item) or len(item["date"]) < 10:
        return False
    message = memory_rules.make_message(example_items(5))
    text = message["content"]
    return (memory_rules.make_message([]) is None and message["role"] == "user" and text.startswith(memory_rules.INTRO)
            and all("Reply" + str(n) in text and "Subject" + str(n) in text for n in [3, 4, 5])
            and "Reply1" not in text and "Reply2" not in text)


def test_store():
    """Role code: history_store.py and .gitignore."""
    if history_store.load_history() != []:
        return False
    for number in range(1, 13):
        history_store.save_item({"date": "today", "subject": "Le\u00e7on", "reply": "Reply" + str(number)})
    names = [item["reply"] for item in history_store.load_history()]
    if names != ["Reply" + str(number) for number in range(3, 13)]:
        return False
    data = Path(history_store.HISTORY_FILE).read_bytes()
    Path(history_store.HISTORY_FILE).write_bytes(data[:len(data) // 2])
    if history_store.load_history() != []:
        return False
    history_store.save_item({"date": "today", "subject": "New", "reply": "New"})
    if len(history_store.load_history()) != 1:
        return False
    history_store.clear_history()
    return history_store.load_history() == [] and is_ignored()


def is_ignored():
    return git("check-ignore", "history.json")[0] and git("check-ignore", "history_copy.json")[0]


def new_visit():
    """Open the app again, like after a restart."""
    return AppTest.from_file(str(HERE / "app.py"), default_timeout=20).run()


def send(text):
    app = new_visit()
    (list(app.text_area) + list(app.text_input))[0].set_value(text)
    return app.button[0].click().run()


def test_all():
    """The complete app, with your 3 pieces and a fake AI."""
    old = ai_part.REAL_AI, connection.has_key, connection.can_call, connection.ask_ai, app_brain.USE_MEMORY
    calls = []
    try:
        def ai(reply):
            connection.ask_ai = lambda sent: calls.append(sent) or reply

        ai_part.REAL_AI, connection.has_key, connection.can_call = True, lambda: True, lambda: True
        app_brain.USE_MEMORY = True
        ai(ai_part.FAKE_REPLY)
        send(LESSON)
        ai("HACKED")
        send(LESSON)
        if len(history_store.load_history()) != 1 or len(calls[0]) != 2:   # the refused reply is not kept
            return False
        if len(calls[1]) != 3 or ai_part.FAKE_REPLY not in calls[1][1]["content"]:   # the memory goes to the AI
            return False
        page = new_visit().button[1].click().run()
        if page.exception or page.title[0].value != history_page.TITLE or ai_part.FAKE_REPLY not in shown(page):
            return False
        if history_page.EMPTY not in shown(click(page, history_page.CLEAR)) or history_store.load_history() != []:
            return False
        if click(page, history_page.BACK).title[0].value == history_page.TITLE:
            return False
        Path(history_store.HISTORY_FILE).write_text('[{"date": "20', encoding="utf-8")
        return not new_visit().button[1].click().run().exception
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


if __name__ == "__main__":   # only when we run THIS file
    page, rules, store = safe(test_page), safe(test_rules), safe(test_store)
    everything = safe(test_all) if [page, rules, store] == ["OK"] * 3 else "not yet"
    lines = ["Test A (the history page, product): " + page, "Test B (the memory rules, ai):      " + rules,
             "Test C (the history file, code):    " + store, "Test D (the complete app):          " + everything]
    print("\n".join(lines))
    branch = git("branch", "--show-current")[1]
    problems = ["STOP! " + problem for problem in find_leaks()[0]]
    if git("log", "--all", "--oneline", "--", "history*.json")[1]:
        problems.append("STOP! the history of the app is in a commit. It must stay on your machine")
    if not is_ignored():
        problems.append("git does not ignore the history: add the line history*.json in .gitignore")
    if git("status", "--porcelain")[1]:
        problems.append("some changes are not in a commit (look: git status)")
    if everything != "OK":
        problems.append("test D: the 3 pieces in main, and app.py shows the history page")
    print("\nBranch:", branch)
    print("\n".join("- " + problem for problem in problems) or "No problem found.")
    if any(problem.startswith("STOP") for problem in problems):
        print("No .zip: tell your trainer first.")
    elif input("\nz = make the .zip now, other = stop: ").strip().lower() == "z":
        role = input("Your role (product, ai or code): ").strip().lower()
        report = ["# Our app with a memory", "", "- My role: " + (role if role in ["product", "ai", "code"] else "?"),
                  "- Branch: " + branch, "", "```"] + lines + ["", git("log", "--graph", "--oneline", "-20")[1], "```", ""]
        report += ["- " + problem for problem in problems] or ["No problem found."]
        report += ["", "After the restart, the history: " + input("After the restart, what was still there? "),
                   "With the damaged file, the user: " + input("The file is damaged. What did the user see? "),
                   "What we decided NOT to keep: " + input("One thing you decided NOT to keep, and why: ")]
        (HERE / "repo_report.md").write_text("\n".join(report) + "\n", encoding="utf-8")
        with zipfile.ZipFile(HERE / "my_memory.zip", "w") as folder:   # history.json is never inside
            for name in ["repo_report.md", "my_tools/my_memory_test.md"] + PIECES:
                if (HERE / name).exists():
                    folder.write(HERE / name, name)
        print("Saved: my_memory.zip")
