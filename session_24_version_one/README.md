# Session 24 · Version 1

Today your app becomes **version 1**: a README that a new person can follow, and code that a teammate has read.

You work in the **repository of your team**, not in this folder.

## The files

1. `bet_program.py`: the bet of the start.
2. `review_card.md`: the 4 questions, and how to make version 1.
3. `version_one/`: your trainer puts it in the repository of your team. Do not work in it here.
4. `bug_hunt_review.py`: optional, at home.

## Exercise 1: the README

First, `git switch main` and `git pull`. The team chose ONE change at the end of session 23: the role of this file makes it, on the branch `first-change`. The others start the README.

Then each role writes its part of `README.md`:

| Role | Branch | Part of the README | Test |
|---|---|---|---|
| product | `readme-product` | The top, The product, and the picture | A |
| AI | `readme-ai` | The AI | B |
| code | `readme-code` | Start the app | C |

Check: `python check_readme.py`. Commit, `git push -u origin readme-product`, then open a merge request.

**The picture:** open your app, write an **invented** text, and take a picture of the page only: no tabs, no name, no account. Save it as `screen.png`, then drag it into the folder `docs`.

## Exercise 2: the code review

1. `git fetch`, then `git switch` + the branch of your teammate.
2. `python review_helper.py`: you answer first, then the AI makes 3 remarks (1 call).
3. True, false or not important? Try it before you decide.
4. Your teammate repairs. Then you accept the merge request.
5. Everything is in `main`? One person makes the version: look at `review_card.md`.

## The test: the clean start

`python clean_start.py` makes a new folder with an empty Python. A person follows the README, and nothing else.

## Hand in

On `main`: `git pull`, then `python check_version.py`, and choose z.

## The rules

- Nobody accepts their own merge request.
- No key and no e-mail address in the README. We write the **name** of the secret, never the key.
- Invented examples only.

## Bug hunt (optional, at home, after you hand in)

`python bug_hunt_review.py`: 3 bugs, no AI call.
