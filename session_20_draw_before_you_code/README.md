# Session 20 · Draw before you code

You have one page: the specification. Today you draw the **main screens**, and the **journey** between them.

Bring your `spec.md` from session 19. No page today? Use `spec_spare.md`.

1. `user_journey.py` (exercise 1): 4 screens, the buttons, and where they go. Our code finds the holes.
2. `screen_maker.py` (exercise 2): your words + your journey = one picture, `screens.png`.
3. `silent_test.md`: another person tries your screens. The team does not speak.
4. `team_tools.py` and `screen_tools.py`: ready to use, nothing to write.

Run from this folder: `python user_journey.py`, then `python screen_maker.py`. The tests are free. You have 20 calls.

`ModuleNotFoundError: PIL`? Run `python -m pip install pillow`.

## The 4 screens

| Screen | The question of the user |
|---|---|
| home | What can I do here? |
| waiting | Is it working? |
| result | What did the AI say? What can I do now? |
| problem | What happened? What can I do now? |

## A good "problem" screen

- It says what happened, in simple words. Not "Error 429".
- It gives one button to continue.
- It never says that it is the fault of the user.

## No key?

In `screen_maker.py`, choose `h`: a classmate plays the lost user.

## The rules

- Everybody writes their own code. The team chooses the best screens for one common `screens.png`.
- 4 screens, 2 buttons maximum on one screen.
- Invented examples only. No name, no photo, no personal data, no API key in your files.

## Bug hunt (optional, at home, after you hand in)

`python bug_hunt_journey.py`: 3 bugs, no AI call.
