# Session 29 · Give it a name

Today your product gets a real name, and an address that people can remember.

You work in the **repository of your team**, not in this folder.

## The files

1. `bet_address.py`: the bet of the start.
2. `name_card.md`: a good name, and how to read an address.
3. `app_name/`: your trainer puts it in the repository of your team. Do not work in it here.
4. `bug_hunt_name.py`: optional, at home.

## Exercise 1: find the name

`git switch main`, then `git pull`. Each role writes its piece:

| Role | Branch | Files | Test |
|---|---|---|---|
| product | `identity` | `identity_card.py` | A |
| AI | `name-ideas` | `name_ideas.py` | B |
| code | `address-rules` | `address_rules.py` | C |

Check: `python check_app.py`. It is free.

**Role product:** give your card to the role AI first: what the product does, for who, and the 3 feelings. Then choose the colours: `python identity_card.py` gives the contrast.

**Role AI:** write the rules and the 2 functions, then `python find_names.py`: 1 call for the ideas, and 1 call for the trap question. A classmate (h) or a reply written by CENIT (s) is free. Then the team chooses 3 finalists.

Commit, push, and open a merge request. A teammate reads it with the 4 questions of session 24.

## Exercise 2: put the name everywhere

1. The 3 pieces are in `main`: `git switch main`, `git pull`.
2. **Look:** each person takes one finalist, and looks for it with a search engine. Write what you find.
3. **Choose** one name together, with the 5 questions of the card. You can keep the old name, if you say why.
4. **Change:** on one new branch, `git switch -c new-name`. Write the new name in `NAME` (`public_page.py`), then `python find_old_name.py` shows where the old name is left.
5. `python check_app.py`: test D says OK? Commit, push, merge request, then `git switch main` and `git pull`.
6. `python make_public.py`, then `python name_sheet.py`. Show the sheet to your trainer and give them `my_public.zip`. **The trainer** updates the demo and changes the address.

Open the copy with its new colours:

```
cd my_tools/public_copy
python -m streamlit run public_app.py
```

Stop it with Ctrl+C, then come back: `cd ../..`

## The test: say it, find it

A person from another team hears the name **one time**. Your team does not spell it.

1. What do they write?
2. Do they find the app? With no public address: do they choose your name in a list of 5 names?
3. What do they think the app does, before they open it?

## Hand in

On `main`: `git pull`, then `python check_app.py`, and choose z.

## The rules

- No name of a person, no school, no known brand. The name of CENIT: only if CENIT says yes.
- You do not buy a name, and you do not create an account.
- 20 calls maximum for each person.

## Bug hunt (optional, at home, after you hand in)

`python bug_hunt_name.py`: 3 bugs, no AI call.
