# ============================================================
# CENIT AI ARCHITECTS - Session 28 - CHECK THE PUBLIC APP (ready to use, new version)
# Free: it never calls the AI. Run it from the repository of your team: python check_app.py
# Tests A, B, C = one test for each role. Test D = the public app in an empty folder.
# ============================================================

import contextlib
import io
import logging
import os
import zipfile
from pathlib import Path

os.environ["STREAMLIT_BROWSER_GATHER_USAGE_STATS"] = "false"
logging.disable(logging.WARNING)

from streamlit.testing.v1 import AppTest

import ai_part
import ai_rules
import make_public
import messages
import public_examples
import public_files
import public_page
from check_repo import git
from key_inspection import find_leaks
from privacy_filter import find_personal

HERE = Path(__file__).resolve().parent
TECHNICAL = ["json", "python", "database", "api", "session_state", "server"]
PIECES = ["public_page.py", "public_examples.py", "public_app.py", "public_files.py"]
SAMPLE = {"title": "The water", "text": "Water boils at 100 degrees.", "reply": "A saved reply.", "source": "classmate", "checked": "ok"}
WELCOME = "import streamlit as st, public_page\nst.session_state['answer'] = public_page.show_welcome(['One', 'Two', 'Three'])"
EXAMPLE = "import streamlit as st, public_page\nst.session_state['answer'] = public_page.show_example(" + repr(SAMPLE) + ")"


def simple(sentence):
    for sign in ".,?!:;()\"'":
        sentence = sentence.replace(sign, " ")
    return sentence.lower().split()


def shown(app):
    kinds = [app.title, app.subheader, app.markdown, app.caption, app.info, app.success, app.warning, app.text]
    return "\n".join(str(item.value) for kind in kinds for item in kind)


def open_page(code):
    return AppTest.from_string(code, default_timeout=20).run()


def test_page():
    """Role product: public_page.py."""
    page = public_page
    sentences = [page.PROMISE, page.DEMO, page.CARE, page.CHOOSE]
    words = sentences + [page.NAME, page.BACK]
    if any("TODO" in item or not item.strip() for item in words) or any(len(simple(item)) < 4 for item in sentences):
        return False
    if any(word in simple(item) for item in words for word in TECHNICAL) or find_personal(" ".join(words)):
        return False
    if "demo" not in simple(page.DEMO) or not {"mistake", "mistakes", "wrong", "error", "errors"} & set(simple(page.CARE)):
        return False
    first = open_page(WELCOME)
    if first.exception or first.session_state["answer"] is not None or [button.label for button in first.button] != ["One", "Two", "Three"]:
        return False
    if not all(item in shown(first) for item in [page.NAME, page.PROMISE, page.DEMO, page.CHOOSE]):
        return False
    if first.button[1].click().run().session_state["answer"] != "Two":
        return False
    second = open_page(EXAMPLE)
    if second.exception or second.session_state["answer"] or [button.label for button in second.button] != [page.BACK]:
        return False
    if not all(item in shown(second) for item in [SAMPLE["text"], SAMPLE["reply"], page.SOURCES["classmate"], page.CARE]):
        return False
    return second.button[0].click().run().session_state["answer"] is True


def test_examples():
    """Role AI: public_examples.py."""
    items = public_examples.EXAMPLES
    if len(items) < 3 or len({item["title"] for item in items}) != len(items) or len({item["reply"] for item in items}) != len(items):
        return False
    for item in items:
        everything = " ".join(item.values())
        if "TODO" in everything or find_personal(everything) or item["source"] not in public_page.SOURCES:
            return False
        if not 1 <= len(item["title"].split()) <= 5 or not 8 <= len(item["text"].split()) <= 60 or len(item["checked"].split()) < 4:
            return False
        if not ai_rules.is_good(item["reply"]) or item["reply"].strip() == ai_part.FAKE_REPLY.strip() or messages.EXAMPLE in item["reply"]:
            return False
    return True


def test_code():
    """Role code: public_app.py and public_files.py, with two very simple pages."""
    import streamlit as st

    def simple_welcome(titles):
        st.title("start")
        return next((title for title in titles if st.button(title)), None)

    def simple_example(example):
        st.title(example["title"] + "/" + example["reply"])
        return st.button("back")

    if any("goes out" in problem or "missing in FILES" in problem or "public_app.py" in problem for problem in make_public.inspect_files()):
        return False
    if "streamlit" not in public_files.LIBRARIES:
        return False
    old = public_page.show_welcome, public_page.show_example, public_examples.EXAMPLES
    try:
        public_page.show_welcome, public_page.show_example = simple_welcome, simple_example
        public_examples.EXAMPLES = [dict(SAMPLE, title=title, reply="reply " + title) for title in ["One", "Two", "Three"]]
        app = AppTest.from_file(str(HERE / "public_app.py"), default_timeout=20).run()
        for number, title in [(1, "Two"), (0, "One"), (2, "Three")]:
            if app.exception or app.title[0].value != "start" or len(app.button) != 3:
                return False
            app.button[number].click().run()
            if app.exception or [item.value for item in app.title] != [title + "/reply " + title] or len(app.markdown):
                return False
            app.button[0].click().run()
        return not app.exception and app.title[0].value == "start"
    finally:
        public_page.show_welcome, public_page.show_example, public_examples.EXAMPLES = old


def test_all():
    """The 3 pieces, in an empty folder, without a key."""
    return not make_public.find_problems()


def safe(test):
    """A test that crashes says 'not yet'."""
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            return "OK" if test() else "not yet"
    except Exception:
        return "not yet"


if __name__ == "__main__":   # only when we run THIS file
    page, examples, code = safe(test_page), safe(test_examples), safe(test_code)
    everything = safe(test_all) if [page, examples, code] == ["OK"] * 3 else "not yet"
    lines = ["Test A (the pages, product):     " + page, "Test B (the examples, ai):       " + examples,
             "Test C (the app, code):          " + code, "Test D (in an empty folder):     " + everything]
    print("\n".join(lines))
    branch = git("branch", "--show-current")[1]
    problems = ["STOP! " + problem for problem in find_leaks()[0]]
    if git("log", "--all", "--oneline", "--", "history*.json")[1]:
        problems.append("STOP! the history of the app is in a commit. It must stay on your machine")
    if git("status", "--porcelain")[1]:
        problems.append("some changes are not in a commit (look: git status)")
    if everything != "OK":
        problems.append("test D: the 3 pieces in main. For the details: python make_public.py")
    print("\nBranch:", branch)
    print("\n".join("- " + problem for problem in problems) or "No problem found.")
    if any(problem.startswith("STOP") for problem in problems):
        print("No .zip: tell your trainer first.")
    elif input("\nz = make the .zip now, other = stop: ").strip().lower() == "z":
        role = input("Your role (product, ai or code): ").strip().lower()
        report = ["# Our app opens the door", "", "- My role: " + (role if role in ["product", "ai", "code"] else "?"),
                  "- Branch: " + branch, "", "```"] + lines + ["", git("log", "--graph", "--oneline", "-20")[1], "```", ""]
        report += ["- " + problem for problem in problems] or ["No problem found."]
        report += ["", "What the stranger understood: " + input("In the words of the stranger: what does the app do? "),
                   "Where the stranger stopped: " + input("Where did the stranger stop or look lost? "),
                   "What we repair first: " + input("The ONE thing you repair first: ")]
        (HERE / "repo_report.md").write_text("\n".join(report) + "\n", encoding="utf-8")
        with zipfile.ZipFile(HERE / "my_launch.zip", "w") as folder:
            for name in ["repo_report.md", "my_tools/my_launch.md", "my_tools/my_replies.md"] + PIECES:
                if (HERE / name).exists():
                    folder.write(HERE / name, name)
        print("Saved: my_launch.zip")
