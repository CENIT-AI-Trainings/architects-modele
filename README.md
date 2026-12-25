# CENIT AI Architects · My code space

This repository is your workshop for the rest of the programme: one folder per session.

## Start
1. On this repository's page: **Code > Codespaces > Create codespace on main** (the first time) or open your existing codespace.
2. Wait until the terminal shows a prompt (the first time, about 2 minutes).
3. Run a program: `python session_08_api/first_call.py`

## Your AI key
- Your key is personal: it works only with the CENIT gateway, and it has a limit each day and each month.
- The key lives in a GitHub **secret** called `AI_API_KEY`. Your code reads it with `os.environ["AI_API_KEY"]`.
- **Never** write the key in a file, a commit, a screenshot or a message.
- Keep `"max_tokens": 200` in your requests: short answers, low cost.

## Something is wrong?
Run the check from the folder of your program:

```
cd session_08_api
python ../outils/diagnostic.py
```

## When you leave
Files save themselves. Then stop your codespace: **Code > Codespaces > ... > Stop codespace** (or it stops alone after 10 minutes).
