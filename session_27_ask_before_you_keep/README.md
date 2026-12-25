# Session 27 · Ask before you keep

Today your app asks the user before it keeps something. Then you check your own app.

You work in the **repository of your team**, not in this folder.

## The files

1. `bet_personal.py`: the bet of the start.
2. `consent_card.md`: a good question, and the law in 6 ideas.
3. `app_consent/`: your trainer puts it in the repository of your team. Do not work in it here.
4. `bug_hunt_consent.py`: optional, at home.

## Exercise 1: build the question

`git switch main`, then `git pull`. Each role writes its piece:

| Role | Branch | Files | Test |
|---|---|---|---|
| product | `consent-page` | `consent_page.py` | A |
| AI | `privacy-filter` | `privacy_filter.py` | B |
| code | `consent-store` | `consent_store.py`, then `app.py` | C |

Check: `python check_app.py`. It is free.

At the start, the history stays empty: no answer = we keep nothing. It is normal.

**Role code, in `app.py`:** four small changes.

1. At the top, with the other imports:

```python
from consent_page import show_consent
from consent_store import ask_again, has_answered, set_choice
from privacy_filter import WARNING, find_personal
```

2. In `send()`, above the line `with st.spinner(WAIT):`, add:

```python
    found = find_personal(text)
    if found:   # personal data never goes to the AI
        st.warning(WARNING)
        st.caption("We found: " + ", ".join(found))
        return
```

3. Above the line `if "history" in st.session_state:`, add this function:

```python
def show_consent_page():
    """Ask first. Then remember the choice of the user."""
    choice = show_consent()
    if choice is not None:
        set_choice(choice)
        st.rerun()
```

4. Replace the end of the file, from `if "history" in st.session_state:`, with:

```python
if not has_answered():
    show_consent_page()
elif "history" in st.session_state:
    show_history_page()
elif "reply" in st.session_state:
    show_result_page()
else:
    user_text = show_start_page()
    if st.button("My history"):
        st.session_state["history"] = True
        st.rerun()
    if st.button("My choice"):
        ask_again()
        st.rerun()
    if user_text is not None:
        send(user_text)
```

Commit, push, and open a merge request. A teammate reads it with the 4 questions of session 24.

## Exercise 2: audit our own app

1. The 3 pieces are in `main`: `git switch main`, `git pull`, `python check_app.py`. Test D says OK?
2. `python compare_filters.py`: our filter or the AI? 5 invented sentences. The real AI costs 1 call.
3. `python audit_app.py`: the facts, then 7 questions, with a proof for each one.
4. Repair **one** thing on a branch. Then do the audit again.

## The test: the user says no

A teammate uses the app. The team does not speak.

1. They say **no**, and send a text. Does the app work? Is the history empty?
2. They click on **My choice**, say **yes**, and send a text. Is it in the history?
3. They click on **My choice** again, and say **no**. Is everything deleted?

## Hand in

On `main`: `git pull`, then `python check_app.py`, and choose z.

## The rules

- Invented texts only: no name, no personal data.
- We check **our own** app only.
- We never write "our app respects the law": only a specialist can say it.
- 20 calls maximum for each person.

## Bug hunt (optional, at home, after you hand in)

`python bug_hunt_consent.py`: 3 bugs, no AI call.
