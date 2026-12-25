# Session 30 · The crash test

Today real people use your product. You watch, you stay silent, and you repair what blocks them.

You work in the **repository of your team**, not in this folder.

## The files

1. `bet_praise.py`: the bet of the start.
2. `watch_card.md`: how to watch a user.
3. `app_crash/`: your trainer puts it in the repository of your team. Do not work in it here.
4. `bug_hunt_ranking.py`: optional, at home.

## Exercise 1: watch real users

`git switch main`, then `git pull`. Each role writes its piece:

| Role | Branch | Files | Test |
|---|---|---|---|
| product | `user-mission` | `user_mission.py` | A |
| AI | `fake-user` | `fake_user.py` | B |
| code | `results` | `results.py` | C |

Check: `python check_app.py`. It is free, and it takes some seconds.

**Role product:** give your mission to the role AI first.

**Role AI:** `python ask_fake_user.py`: 1 call. A classmate (h) or a reply written by CENIT (s) is free. For each idea, open the app and look: is this place really there?

Commit, push, merge request, review. When the 3 pieces are in `main`: `git switch main`, then `git pull`.

**Now, the users.** One person makes the branch `git switch -c visits` and types:

1. The user opens the **public demo**: the address, or the copy (see below).
2. `python watch_user.py`: it gives you the words to say.
3. The same for each user. Then commit, push, merge request.

Open the copy: `python make_public.py`, then

```
cd my_tools/public_copy
python -m streamlit run public_app.py
```

Stop it with Ctrl+C, then come back: `cd ../..`

The complete app, with the real AI: only between students, with an invented lesson.

## Exercise 2: fix what blocks

1. On `main`, `git pull`, then `python test_report.py`: what do you fix now, and what waits?
2. **One problem, one branch**: for example `git switch -c fix-way-back`. Change a small thing.
3. `python old_tests.py`: everything still works?
4. Commit, push, merge request. A teammate reads it.
5. On `main`: `git pull`, `python make_public.py`, and give `my_public.zip` to your trainer. **The trainer** updates the demo.

## The second try

A **new** person does the **same** mission: `python watch_user.py`, and choose try 2. Then `python test_report.py`: is it better? READY or NOT YET?

Commit the new visit too (branch `second-try`).

## Hand in

On `main`: `git pull`, then `python check_app.py`, and choose z.

## The rules

- A user is "User 1". No name, no age, no photo, no recording.
- They can stop at any time, and they do not say why.
- We never laugh at a user. If they are lost, our page is not clear.
- 20 calls maximum for each person.

## Bug hunt (optional, at home, after you hand in)

`python bug_hunt_ranking.py`: 3 bugs, no AI call.
