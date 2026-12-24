# Our product

Written by the role **product**, on the branch `product`. Write after each ":".

- Name of the product:
- For who, and when:
- The main need:
- What version 1 does:
- What is NOT in version 1:

## Find your way

| Question | File |
|---|---|
| What does the AI receive, and what does it return? | `docs/ai_contract.md` |
| Who does what, and when? | `docs/plan.md` |
| What do the screens look like? | the folder `design` |

## The rules of the team

1. Nobody works on `main`. Each role has a branch: `product`, `ai`, `code`.
2. One small change = one commit. The message says what, and why.
3. No key, no password, no personal data. Roles, never names.

## How to work

```
git switch -c product            (your role: product, ai or code)
git add README.md
python my_tools/commit_helper.py
git push -u origin product
python check_repo.py
```
