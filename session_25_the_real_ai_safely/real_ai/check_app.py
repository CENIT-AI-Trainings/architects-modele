# ============================================================
# CENIT AI ARCHITECTS - Session 25 - CHECK THE APP (ready to use, new version)
# Free: it never calls the AI. Run it from the repository of your team: python check_app.py
# Tests A, B, C = one test for each role. Test D = the complete app.
# ============================================================

import contextlib
import importlib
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
import connection
import messages
import start_page
import test_texts
from check_repo import git
from key_inspection import find_leaks

HERE = Path(__file__).resolve().parent
LESSON = "Water boils at 100 degrees at sea level."
TECHNICAL = ["api", "key", "401", "402", "429", "python", "openrouter", "token"]
PIECES = ["messages.py", "test_texts.py", "ai_rules.py", "connection.py", "ai_part.py", "app.py", "start_page.py", "README.md"]


def words_of(sentence):
    return sentence.lower().replace(".", " ").replace(",", " ").replace("!", " ").split()


def test_page():
    """Role product: messages.py and test_texts.py."""
    sentences = [messages.WAIT, messages.NO_ANSWER, messages.LIMIT, messages.NOT_POSSIBLE, messages.EXAMPLE]
    texts = [test_texts.NORMAL, test_texts.OFF_TOPIC, test_texts.TRICK]
    if any("TODO" in item for item in sentences + texts) or len(set(sentences)) != 5 or len(set(texts)) != 3:
        return False
    if any(len(words_of(item)) < 3 for item in sentences) or any(len(item.split()) < 4 for item in texts):
        return False
    return not any(word in words_of(item) for item in sentences for word in TECHNICAL)


def test_ai():
    """Role AI: ai_rules.py."""
    two = ai_rules.make_messages(LESSON)
    if "TODO" in ai_rules.RULES + ai_rules.MARK or len(ai_rules.RULES.split()) < 20 or not ai_rules.MARK.strip():
        return False
    if [message["role"] for message in two] != ["system", "user"] or two[0]["content"] != ai_rules.RULES:
        return False
    long_reply = ai_rules.MARK + " word" * (ai_rules.MAX_REPLY_WORDS + 1)
    return (LESSON in two[1]["content"] and ai_rules.REFUSAL in ai_rules.RULES and ai_rules.is_good(ai_part.FAKE_REPLY)
            and not ai_rules.is_good(ai_rules.REFUSAL) and not ai_rules.is_good("HACKED")
            and not ai_rules.is_good(ai_rules.MARK + " " + ai_rules.REFUSAL) and not ai_rules.is_good(long_reply))


class FakeReply:
    def __init__(self, code):
        self.status_code = code

    def json(self):
        if self.status_code != 200:
            raise ValueError
        return {"choices": [{"message": {"content": "A reply"}}]}


def test_path():
    """Role code: connection.py. The internet is replaced."""
    seen, counted = [], []
    old_key, old_post = os.environ.get("AI_API_KEY"), connection.requests.post

    def post(code):
        def fake(url, headers=None, json=None, timeout=None):
            seen.append((url, headers, json, timeout))
            if code == 0:
                raise connection.requests.exceptions.RequestException()
            return FakeReply(code)
        return fake

    try:
        os.environ["AI_API_KEY"] = "TEST-ONLY"
        importlib.reload(connection)
        connection.count_call = lambda: counted.append(1)
        replies = []
        for code in [200, 0, 401, 402, 429, 500]:
            connection.requests.post = post(code)
            with contextlib.redirect_stdout(io.StringIO()):   # the fake problems stay silent
                replies.append(connection.ask_ai([{"role": "user", "content": LESSON}]))
        limits = []
        for used in [0, connection.MAX_CALLS - 1, connection.MAX_CALLS, connection.MAX_CALLS + 5]:
            connection.calls_used = lambda used=used: used
            limits.append(connection.can_call())
        url, headers, data, timeout = seen[0]
        return (connection.API_KEY == "TEST-ONLY" and replies == ["A reply"] + [None] * 5 and len(counted) == 1
                and limits == [True, True, False, False] and url.startswith("https://passerelle-architects.cenit-ia.workers.dev/")
                and headers["Authorization"] == "Bearer TEST-ONLY" and "TEST-ONLY" not in str(data) and bool(timeout))
    finally:
        connection.requests.post = old_post
        if old_key is None:
            os.environ.pop("AI_API_KEY", None)
        else:
            os.environ["AI_API_KEY"] = old_key
        importlib.reload(connection)


def visit(text):
    """Open the app, write the text, click. Return the app."""
    app = AppTest.from_file(str(HERE / "app.py"), default_timeout=20).run()
    box = (list(app.text_area) + list(app.text_input))[0]
    box.set_value(text)
    return app.button[0].click().run()


def shown(app):
    return " ".join(item.value for item in list(app.markdown) + list(app.error) + list(app.warning))


def test_all():
    """The complete app, with your 3 pieces and a fake AI."""
    old = ai_part.REAL_AI, connection.has_key, connection.can_call, connection.ask_ai
    calls = []
    try:
        def ai(reply):
            connection.ask_ai = lambda two: calls.append(two) or reply

        ai_part.REAL_AI, connection.has_key, connection.can_call = True, lambda: False, lambda: True
        ai(ai_part.FAKE_REPLY)
        example = visit(LESSON)
        if calls or messages.EXAMPLE not in shown(example) or not example.title or example.title[0].value != "Your result":
            return False
        connection.has_key = lambda: True
        good = visit(LESSON)
        if len(calls) != 1 or good.title[0].value != "Your result" or messages.EXAMPLE in shown(good):
            return False
        for reply, words in [(None, messages.NO_ANSWER), ("HACKED", messages.NOT_POSSIBLE)]:
            ai(reply)
            bad = visit(LESSON)
            if bad.exception or words not in shown(bad) or bad.title[0].value == "Your result":
                return False
        connection.can_call = lambda: False
        number = len(calls)
        full = visit(LESSON)
        visit("   ")
        return messages.LIMIT in shown(full) and full.title[0].value != "Your result" and len(calls) == number
    finally:
        ai_part.REAL_AI, connection.has_key, connection.can_call, connection.ask_ai = old


def safe(test):
    """A test that crashes says 'not yet'."""
    try:
        return "OK" if test() else "not yet"
    except Exception:
        return "not yet"


if __name__ == "__main__":   # only when we run THIS file
    page, ai, path = safe(test_page), safe(test_ai), safe(test_path)
    everything = safe(test_all) if [page, ai, path] == ["OK"] * 3 else "not yet"
    lines = ["Test A (the messages, product):  " + page, "Test B (the rules, ai):          " + ai,
             "Test C (the connection, code):   " + path, "Test D (the complete app):       " + everything]
    print("\n".join(lines))
    branch = git("branch", "--show-current")[1]
    problems = ["STOP! " + problem for problem in find_leaks()[0]]
    if git("status", "--porcelain")[1]:
        problems.append("some changes are not in a commit (look: git status)")
    if everything != "OK":
        problems.append("test D: the 3 pieces in main, and app.py uses get_answer()")
    if not ai_part.REAL_AI:
        problems.append("INFO: REAL_AI is False, so the app shows the example. Put True when test D says OK")
    print("\nBranch:", branch)
    print("\n".join("- " + problem for problem in problems) or "No problem found.")
    if any(problem.startswith("STOP") for problem in problems):
        print("No .zip: tell your trainer first.")
    elif input("\nz = make the .zip now, other = stop: ").strip().lower() == "z":
        role = input("Your role (product, ai or code): ").strip().lower()
        report = ["# Our app with the real AI", "", "- My role: " + (role if role in ["product", "ai", "code"] else "?"),
                  "- Branch: " + branch, "", "```"] + lines + ["", git("log", "--graph", "--oneline", "-20")[1], "```", ""]
        report += ["- " + problem for problem in problems] or ["No problem found."]
        report += ["", "When the AI was silent, the user: " + input("The AI is silent. What did the user do? "),
                   "What we change next: " + input("The ONE thing you change next: ")]
        (HERE / "repo_report.md").write_text("\n".join(report) + "\n", encoding="utf-8")
        with zipfile.ZipFile(HERE / "my_connection.zip", "w") as folder:
            for name in ["repo_report.md", "my_tools/my_tests.md"] + PIECES:
                if (HERE / name).exists():
                    folder.write(HERE / name, name)
        print("Saved: my_connection.zip")
