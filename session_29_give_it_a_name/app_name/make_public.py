# ============================================================
# CENIT AI ARCHITECTS - Session 29 - MAKE THE PUBLIC COPY (ready to use, new version)
# Free: no AI call. It takes ONLY the files of public_files.py, puts them in an empty folder,
# and visits the app like a stranger: python make_public.py
# New: the copy also takes the colours of identity_card.py.
# ============================================================

import ast
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import identity_card
import public_files
from key_inspection import has_secret
from privacy_filter import find_personal

HERE = Path(__file__).resolve().parent
COPY = HERE / "my_tools" / "public_copy"   # git ignores this folder. This program makes it again each time
NEEDED = ["public_app.py", "public_page.py", "public_examples.py"]
OUTSIDE = {"os": "it can read the key", "requests": "it can call the AI", "connection": "it can call the AI",
           "app_tools": "it can call the AI", "history_store": "it keeps things", "app_brain": "it can call the AI"}
BOXES = ["text_input", "text_area", "chat_input", "file_uploader", "camera_input", "audio_input"]
VISIT = """
import sys, logging
logging.disable(logging.WARNING)
from streamlit.testing.v1 import AppTest
from public_examples import EXAMPLES
app = AppTest.from_file(sys.argv[1], default_timeout=30).run()
good = not app.exception and len(app.button) == len(EXAMPLES) > 0
for number in range(len(EXAMPLES)):
    if good:
        app.button[number].click().run()
        good = not app.exception and app.title[0].value == EXAMPLES[number]["title"]
    if good:
        app.button[-1].click().run()
        good = not app.exception and len(app.button) == len(EXAMPLES)
print("VISIT OK" if good else "VISIT PROBLEM " + " ".join(str(item.message) for item in app.exception))
"""


def find_imports(source):
    """The names of the modules that this file imports."""
    names = set()
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, ast.Import):
            names |= {item.name.split(".")[0] for item in node.names}
        elif isinstance(node, ast.ImportFrom) and node.module:
            names.add(node.module.split(".")[0])
    return names


def inspect_files():
    """Read the files that go out. Return the list of problems."""
    problems = []
    for name in public_files.FILES:
        if name not in NEEDED:
            problems.append(name + " goes out, but the public app does not need it")
    for name in NEEDED:
        if name not in public_files.FILES:
            problems.append(name + " is missing in FILES")
            continue
        source = (HERE / name).read_text(encoding="utf-8")
        if has_secret(source):
            problems.append("STOP! a key is in " + name)
        if find_personal(source):
            problems.append(name + ": your filter finds " + " and ".join(find_personal(source)))
        for module in sorted(find_imports(source)):
            if module in OUTSIDE:
                problems.append(name + " imports " + module + ": " + OUTSIDE[module])
            elif (HERE / (module + ".py")).exists():
                if module + ".py" not in public_files.FILES:
                    problems.append(name + " needs " + module + ".py: add it in FILES")
            elif module not in sys.stdlib_module_names and module not in public_files.LIBRARIES:
                problems.append(name + " needs the library " + module + ": add it in LIBRARIES")
        problems += [name + " has a box where a visitor can write: " + box for box in BOXES if "." + box in source]
    return problems


def make_settings():
    """The settings of the public app: no secret, and the colours of the identity card."""
    lines = ["[server]", "headless = true", "", "[browser]", "gatherUsageStats = false", "", "[client]", 'toolbarMode = "minimal"']
    theme = identity_card.make_theme()
    if theme and "TODO" not in theme.values():
        lines += ["", "[theme]"] + [name + ' = "' + colour + '"' for name, colour in theme.items()]
    return "\n".join(lines) + "\n"


def write_copy(folder):
    """Put the public files in this folder, and nothing more."""
    import public_page
    folder.mkdir(parents=True, exist_ok=True)
    for name in public_files.FILES:
        shutil.copy(HERE / name, folder / name)
    (folder / "requirements.txt").write_text("\n".join(public_files.LIBRARIES) + "\n", encoding="utf-8")
    (folder / ".streamlit").mkdir(exist_ok=True)
    (folder / ".streamlit" / "config.toml").write_text(make_settings(), encoding="utf-8")
    (folder / "README.md").write_text("# " + public_page.NAME + "\n\n" + public_page.PROMISE + "\n\n" + public_page.DEMO
                                      + "\n\n" + public_page.CARE + "\n", encoding="utf-8")


def visit():
    """Open the app in an empty folder, without the key. Return "" if it works, or the problem."""
    clean = {name: value for name, value in os.environ.items() if name != "AI_API_KEY"}
    clean["STREAMLIT_BROWSER_GATHER_USAGE_STATS"] = "false"
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as place:
        folder = Path(place) / "stranger"
        write_copy(folder)
        try:
            result = subprocess.run([sys.executable, "-c", VISIT, str(folder / "public_app.py")], cwd=folder, env=clean,
                                    capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=90)
        except subprocess.TimeoutExpired:
            return "the app is too slow"
    if "VISIT OK" in result.stdout:
        return ""
    return (result.stdout + result.stderr).strip().split("\n")[-1] or "the app does not open"


def find_problems():
    """Read the files, then visit the app."""
    problems = inspect_files()
    if not problems:
        trouble = visit()
        if trouble:
            problems.append("in an empty folder, the app does not work: " + trouble)
    return problems


if __name__ == "__main__":   # only when we run THIS file
    print("What goes out:", ", ".join(public_files.FILES) or "nothing yet")
    found = find_problems()
    if found:
        print("The door stays closed:\n" + "\n".join("- " + problem for problem in found))
    else:
        if COPY.exists():
            shutil.rmtree(COPY)
        write_copy(COPY)
        shutil.make_archive(str(HERE / "my_public"), "zip", COPY)
        print("It works in an empty folder, without a key.")
        print("Saved: my_tools/public_copy, and my_public.zip for your trainer. The trainer opens the door, not you.")
