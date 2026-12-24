# My review card

## I review the branch of a teammate

`git fetch`, then `git switch name-of-the-branch`

1. **Does it work when I open it?** I open the app, or I follow the README.
2. **What happens with an empty text, or a very long text?** I try.
3. **Do I understand the names and the messages?** If not, the user will not understand.
4. **Is there a key or personal data?** Then: stop, and tell the trainer.

Then `python review_helper.py`. I answer first, the AI comes after.

## A remark of the AI: 3 possible decisions

| Decision | What I do |
|---|---|
| True | I ask my teammate to repair it, before the merge |
| False | I write how I know: I tried it |
| Not important | I leave it for later |

Not sure? Try it in the app. Do not guess.

## A good comment

- A fact: "I sent 3 spaces and I got a result page."
- About the code, not about the person. Not: "You did it wrong."
- One idea to repair it.

## Version 1 (one person, everybody looks)

`git switch main`, `git pull`, then:

`git tag -a v1.0 -m "Version 1"`

`git push origin v1.0`
