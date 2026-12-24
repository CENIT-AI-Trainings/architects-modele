# My merge request card

GitHub says **pull request**. Other tools say **merge request**. It is the same thing: "Please read my work, then put it in `main`."

## I open it (author)

1. On GitHub, open the repository of the team. Open the tab **Pull requests**, then **New pull request**.
2. **base** = `main`. **compare** = my branch.
3. Read the green and red lines. Is it only my work? Then **Create pull request**.
4. Title: what changes. Description: why, and how to test it.

## I read it (a teammate, never the author)

1. Open the tab **Files changed**. Read every line.
2. Ask ONE real question in the tab **Conversation**.
3. Is it code? Get the branch and open the app: reading is not enough.

`git fetch`, then `git switch name-of-the-branch`

4. The answer is good? **Merge pull request**, then **Confirm merge**.

## After each merge (everybody)

`git switch main`, then `git pull`

## A good question

- "What happens if the text is empty?"
- "Why 150 words, and not 300?"
- Not useful: "Is it OK?"
