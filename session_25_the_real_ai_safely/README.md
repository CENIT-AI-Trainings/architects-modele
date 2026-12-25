# Session 25 · The real AI, safely

Today the fake reply becomes the reply of a **real AI**. The key stays behind the counter.

You work in the **repository of your team**, not in this folder.

## The files

1. `bet_key.py`: the bet of the start, with a fake key.
2. `key_card.md`: what to do with a key.
3. `real_ai/`: your trainer puts it in the repository of your team. Do not work in it here.
4. `bug_hunt_connection.py`: optional, at home.

## Exercise 1: connect the real AI

`git switch main`, then `git pull`. Each role writes its piece:

| Role | Branch | Files | Test |
|---|---|---|---|
| product | `messages` | `messages.py` and `test_texts.py` | A |
| AI | `ai-rules` | `ai_rules.py` | B |
| code | `connection` | `connection.py`, then `app.py` | C |

Check: `python check_app.py`. It is free.

**Role code, in `app.py`:** four small changes.

1. Replace `from ai_part import get_reply` with these two lines:

```python
from app_brain import get_answer
from messages import WAIT
```

2. In `send()`, replace `reply = get_reply(text)` with:

```python
    with st.spinner(WAIT):
        good, words = get_answer(text)
```

3. Replace `if reply is None:` and its `st.error(...)` line with:

```python
    if not good:
        st.error(words)
        return
```

4. At the end of `send()`, write `st.session_state["reply"] = words`.

Commit, push, and open a merge request. A teammate reads it with the 4 questions of session 24.

## Exercise 2: test our own app

1. The 3 pieces are in `main`: `git switch main`, `git pull`, `python check_app.py`. Test D says OK?
2. **One person**, on the branch `real-ai-on`: `REAL_AI = True` in `ai_part.py`, and the line "To use the real AI" of `README.md`. Now `REAL_AI = False` is the way to test without paying.
3. `python test_our_app.py`: 5 texts go through your app. The real AI costs 3 calls.
4. Something is wrong? Change **one rule** and **one check in the code**. Then test again.

Work on a branch, as always.

## The test: the key inspection

1. `python key_inspection.py`: is there a key in the files or in the history?
2. `python -m streamlit run broken_app.py`: the AI never answers. Does the user know what to do?

## Hand in

On `main`: `git pull`, then `python check_app.py`, and choose z.

## The rules

- Nobody writes, shows or sends the key.
- We test **our own** app only.
- Invented texts only: no name, no personal data.
- 20 calls maximum for each person.

## Bug hunt (optional, at home, after you hand in)

`python bug_hunt_connection.py`: 3 bugs, no AI call.
