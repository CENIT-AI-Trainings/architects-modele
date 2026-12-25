# Session 26 · The app remembers

Today your app keeps the useful results, shows them, and uses them.

You work in the **repository of your team**, not in this folder.

## The files

1. `bet_memory.py`: the bet of the start.
2. `memory_card.md`: what to keep, what not to keep.
3. `app_memory/`: your trainer puts it in the repository of your team. Do not work in it here.
4. `bug_hunt_history.py`: optional, at home.

## Exercise 1: build the memory

`git switch main`, then `git pull`. Each role writes its piece:

| Role | Branch | Files | Test |
|---|---|---|---|
| product | `history-page` | `history_page.py` | A |
| AI | `memory-rules` | `memory_rules.py` | B |
| code | `history-store` | `history_store.py`, `.gitignore`, then `app.py` | C |

Check: `python check_app.py`. It is free.

**Role code, first:** add this line at the end of `.gitignore`. The history stays on your machine.

```
history*.json
```

**Role code, in `app.py`:** three small changes.

1. At the top, with the other imports:

```python
from history_page import show_history
from history_store import clear_history, load_history
```

2. Above the line `if "reply" in st.session_state:`, add this function:

```python
def show_history_page():
    """Show the history, and do what the user chooses."""
    choice = show_history(load_history())
    if choice == "clear":
        clear_history()
        st.rerun()
    if choice == "back":
        del st.session_state["history"]
        st.rerun()
```

3. Replace the end of the file, from `if "reply" in st.session_state:`, with:

```python
if "history" in st.session_state:
    show_history_page()
elif "reply" in st.session_state:
    show_result_page()
else:
    user_text = show_start_page()
    if st.button("My history"):
        st.session_state["history"] = True
        st.rerun()
    if user_text is not None:
        send(user_text)
```

Commit, push, and open a merge request. A teammate reads it with the 4 questions of session 24.

## Exercise 2: use the memory

1. The 3 pieces are in `main`: `git switch main`, `git pull`, `python check_app.py`. Test D says OK?
2. Open `app_brain.py` and find 2 places: where we **send** the memory, and where we **keep** the reply.
3. `python compare_memory.py`: the same text, without memory and with memory. The real AI costs 3 calls.
4. The memory does not help? On a branch, change `INTRO` in `memory_rules.py`. Then test again.

## The test: the restart test

1. Open the app, send an invented text, look at the history.
2. Stop the app: Ctrl+C in the terminal. Open it again. Is the history still there?
3. `python damage_history.py`, choose d. Open the history: does the app still work?
4. `python damage_history.py`, choose r. **Do it before you send a new text.**
5. Click the button that deletes everything.

## Hand in

On `main`: `git pull`, then `python check_app.py`, and choose z.

## The rules

- Invented texts only: no name, no personal data.
- The history never goes to GitHub.
- One history for everybody who uses this app: it is fine in class, not on the internet.
- 20 calls maximum for each person.

## Bug hunt (optional, at home, after you hand in)

`python bug_hunt_history.py`: 3 bugs, no AI call.
