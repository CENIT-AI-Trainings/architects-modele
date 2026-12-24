# Session 23 · The first page

Today, the work of the team comes together in `main`. Then you build the **skeleton** of your app: very simple, but it works from the first page to the result.

You work in the **repository of your team**, not in this folder.

## The files

1. `merge_card.md`: how to open, read and accept a merge request.
2. `app_start/`: the start of the app. Your trainer puts it in the repository of your team. Do not work in it here.
3. `spare_docs/`: your branch of session 22 is not ready? Start from these files.
4. `bug_hunt_app.py`: optional, at home.

## Exercise 1: the first merge requests

One merge request for each branch of session 22: `product`, `ai`, `code`. A teammate reads it, asks one question, and accepts it. Then everybody: `git switch main`, `git pull`.

## Exercise 2: the skeleton

In the repository of the team:

1. `python -m pip install -r requirements.txt` (one time, about one minute)
2. Create your branch from `main`: `git switch -c start-page`

| Role | Branch | File | Test |
|---|---|---|---|
| product | `start-page` | `start_page.py` | A |
| AI | `ai-part` | `ai_part.py` | B |
| code | `app-path` | `app.py` | C |

3. Finish the 3 steps of your file. Check: `python check_app.py`
4. Commit, `git push -u origin start-page`, then a merge request.
5. The 3 pieces are in `main`? `git switch main`, `git pull`, then test D.

Open the app: `python -m streamlit run app.py`, then click **Open in Browser**. To stop it: `Ctrl` + `C`.

The page stays on "Please wait"? Stop it, then:
`python -m streamlit run app.py --server.enableCORS false --server.enableXsrfProtection false`
Only for this private page, never for a public app.

## The real AI

In `ai_part.py`, `REAL_AI = True` uses the real AI: 1 call for each click, 20 calls maximum. The pages do not change. Put `False` again before you commit.

## The rules

- Nobody works on `main`. Nobody accepts their own merge request.
- The port of the app stays **Private**.
- Invented texts only. No name, no personal data, no key in the files.

## Bug hunt (optional, at home, after you hand in)

`python bug_hunt_app.py`: 3 bugs, no AI call.
