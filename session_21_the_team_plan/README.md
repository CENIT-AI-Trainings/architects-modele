# Session 21 · The team plan

You have a specification and 4 screens. Today you finish the **design folder**: the final screen, and the plan of the team.

## Before you start

Copy these files of your team into this folder:

| File | From |
|---|---|
| `spec.md` | session 19 |
| `my_journey.md` and `screens.png` | session 20 |

No specification? Rename `spec_spare.md` to `spec.md`. No journey or no screens? Take them from your team.

## The files

1. `final_screens.py` (exercise 1): a real reply of the AI on your result screen. Does it fit?
2. `team_plan.py` (exercise 2): who does what, in which order, and who waits for whom.
3. `go_or_no_go.md`: the 3 questions of the client.
4. `check_folder.py`: says what is missing, then makes `design_folder.zip`.
5. `team_tools.py`, `screen_tools.py` and `saved_replies.py`: ready to use, nothing to write.

Run from this folder: `python final_screens.py`, `python team_plan.py`, then `python check_folder.py`. The tests are free. You have 20 calls.

`ModuleNotFoundError: PIL`? Run `python -m pip install pillow`.

## A good plan

- 6 to 8 tasks, 10 to 60 minutes each. A bigger task? Cut it in two.
- Each task has one role. A role is not a name.
- "needs" = the tasks to finish before. No useless needs: they make people wait.
- One task is a test with a user.

## No key?

Choose `h` (a classmate plays the AI) or `s` (a saved plan).

## The rules

- Everybody writes their own code. The team chooses one common plan.
- Invented examples only. No name, no photo, no personal data, no API key in your files.

## Bug hunt (optional, at home, after you hand in)

`python bug_hunt_plan.py`: 3 bugs, no AI call.
