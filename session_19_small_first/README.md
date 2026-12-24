# Session 19 · Small first

You have a project. Today you decide what the **first version** does, and what it does **not** do.

Bring your `project_card.md` from session 18. No card today? Use `project_card_spare.md`.

1. `mvp_picker.py` (exercise 1): 6 features, 10 coins, 3 features maximum. NOW, LATER or NEVER?
2. `ai_contract.py` (exercise 2): 5 lines for the job of the AI, then 5 success tests.
3. `spec.md`: one page for the team. `python check_spec.py` looks for empty lines and vague words.
4. `team_tools.py`: ready to use, nothing to write. It calls the AI and counts your calls.

Run from this folder: `python mvp_picker.py`, then `python ai_contract.py`. The tests are free. You have 30 calls.

## The contract of the AI

1. It **receives**: what, exactly?
2. It **returns**: in what form?
3. It **always**...
4. It **never**...
5. If it **does not know**, it says...

## Exact words

| Vague | Exact |
|---|---|
| short | 60 words maximum |
| some questions | 3 questions, one per line |
| for everybody | for a student, the evening before an exam |

## No key?

In `ai_contract.py`, choose `h`: a classmate plays the AI and reads the contract.

## The rules

- Everybody writes their own code. The team writes one `spec.md`.
- Invented examples only. No name, no personal data, no API key in your files.

## Bug hunt (optional, at home, after you hand in)

`python bug_hunt_shop.py`: 3 bugs, no AI call.
