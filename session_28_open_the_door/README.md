# Session 28 · Open the door

Today a stranger can open your product with a web address. You prepare a safe public version: a demo.

You work in the **repository of your team**, not in this folder.

## The files

1. `bet_cost.py`: the bet of the start.
2. `door_card.md`: what goes out, and what stays inside.
3. `app_public/`: your trainer puts it in the repository of your team. Do not work in it here.
4. `bug_hunt_public.py`: optional, at home.

Your complete app does not change. It stays in your codespace, with the real AI.

## Exercise 1: build the public version

`git switch main`, then `git pull`. Each role writes its piece:

| Role | Branch | Files | Test |
|---|---|---|---|
| product | `public-page` | `public_page.py` | A |
| AI | `public-examples` | `public_examples.py` | B |
| code | `public-app` | `public_app.py` and `public_files.py` | C |

Check: `python check_app.py`. It is free.

**Role AI:** write the 3 texts first. Then `python collect_replies.py`: 1 call for each example, or a classmate plays the AI (free). Read each reply **with** its text before you copy it.

**Role code:** try your app with `python -m streamlit run public_app.py`. With the pages of the start it looks empty: it is normal. Your test uses its own pages.

Commit, push, and open a merge request. A teammate reads it with the 4 questions of session 24.

## Exercise 2: open the door

1. The 3 pieces are in `main`: `git switch main`, `git pull`, `python check_app.py`. Test D says OK?
2. `python make_public.py`: it takes only the files of your list, and visits the app in an empty folder, without a key.
3. `python launch_sheet.py`: the facts, 6 questions with a proof, then GO or NOT YET.
4. GO? Show the sheet to your trainer and give them `my_public.zip`. **The trainer** puts the app online.

No internet, or no public address today? Open the copy: `python -m streamlit run my_tools/public_copy/public_app.py`

## The test: a stranger visits

A person from another team opens the app. Your team does not speak, and writes.

1. After 10 seconds: what does the app do, in their words?
2. They open one example, and go back. Where do they stop?
3. Do they know that the replies are saved?

## Hand in

On `main`: `git pull`, then `python check_app.py`, and choose z.

## The rules

- Invented examples only: no name, no photo, no school.
- You do not create an account on the hosting website: it is only for adults. The trainer does it.
- The key never goes out.
- 20 calls maximum for each person.

## Bug hunt (optional, at home, after you hand in)

`python bug_hunt_public.py`: 3 bugs, no AI call.
