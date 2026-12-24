# Session 22 · One repo, one team

From today, your team has one repository. Everybody works on their own **branch**, and each **commit** says what changed, and why.

## The files

1. `git_training.py` (exercise 1): makes a training repository only for you. 4 missions with real git commands.
2. `commit_helper.py` (exercise 2): your helper. It refuses a vague message and it stops a secret.
3. `git_card.md`: all the commands of today on one page.
4. `team_tools.py`: ready to use, nothing to write.
5. `team_repo/`: the start of the repository of your team. Your trainer puts it on GitHub. Do not work in it here.

Run from this folder: `python git_training.py`, then `python commit_helper.py`. The tests are free. You have 20 calls.

## Exercise 1: two terminals

- Terminal 1, in this folder: `python git_training.py`. It gives a mission and checks it.
- Terminal 2, in your training folder: you write the git commands.

You want to start again? `python git_training.py new` makes a new training folder.

## Exercise 2: your helper, then your team

1. Finish `commit_helper.py` here. Try it on your training repository.
2. Open the codespace of the **team repository**. Copy `commit_helper.py` and `team_tools.py` into its folder `my_tools`.
3. Follow the README of the team repository.

## No key?

In `commit_helper.py`, choose `h` (a classmate), `s` (a saved example), or write the message yourself.

## Bug hunt (optional, at home, after you hand in)

`python bug_hunt_helper.py`: 3 bugs, no AI call.
