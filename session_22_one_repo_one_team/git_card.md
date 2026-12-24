# My Git card

| I want to... | I write |
|---|---|
| see what changed | `git status` |
| see the history | `git log --oneline` |
| see one commit | `git show <id>` |
| choose what goes in the commit | `git add name_of_the_file` |
| make the commit | `git commit -m "What I changed"` |
| create my branch | `git switch -c name` |
| change branch | `git switch name` |
| bring a branch into this one | `git merge name` |
| send my branch the first time | `git push -u origin name` |
| send the next commits | `git push` |
| get the work of the team | `git pull` |

**The screen is stuck with `:` or `(END)`?** Press `q`.

**A conflict?** Open the file. Keep one version, delete the lines `<<<<<<<`, `=======` and `>>>>>>>`, then `git add` and `git commit`.

**A good message:** a verb and what changed ("Add the warning on the result page"), then why.

**Never in a commit:** a key, a password, a name of a real user, a photo of a person.

**A key in a commit?** Deleting the line is not enough: it stays in the history. Tell your trainer at once.
