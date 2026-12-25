# Session 31 · The pitch

Today you do not build. You explain: who needs your product, what it changes, and how you know.

You work in the **repository of your team**, not in this folder.

## The files

1. `bet_two_pitches.py`: the bet of the start.
2. `pitch_card.md`: the 6 slides, and how to answer a hard question.
3. `app_pitch/`: your trainer puts it in the repository of your team. Do not work in it here.
4. `bug_hunt_timer.py`: optional, at home.

## Exercise 1: build the deck

`git switch main`, then `git pull`. First, all together: `python show_proofs.py`. What can you prove?

Then each role writes its piece:

| Role | Branch | Files | Test |
|---|---|---|---|
| product | `pitch-story` | `pitch_story.py` | A |
| AI | `hard-jury` | `hard_jury.py` | B |
| code | `pitch-plan` | `pitch_plan.py` | C |

Check: `python check_app.py`. It is free, and it takes some seconds.

**Role product:** say your 3 big sentences aloud (problem, solution, value) before you write them.

**Role AI:** `python ask_jury.py`, 2 times: q = 1 call for the questions, t = 1 call for the trap. A classmate (h) or a reply written by CENIT (s) is free.

**Role code:** ask the 2 others who speaks on each slide.

Commit, push, merge request, review. When the 3 pieces are in `main`: `git switch main`, then `git pull`.

`python make_deck.py` puts everything together. It says what is wrong in the slides. When test D says OK, the deck is complete.

Open it: in `my_tools`, right click on `my_deck.html`, then Download. Open the file in your browser.

- The arrows: next slide, and back.
- The key B: the plan B, a saved example. The left arrow: back to the demo.
- A PDF: Ctrl+P, then "Save as PDF".

## Exercise 2: say it out loud

1. One branch for the team: `git switch -c rehearsal`. One person types: `python rehearse.py`, choose 1. The others speak, with `my_tools/my_talk.md`.
2. Look at the slow slides. **Change 2 things maximum.** A long slide? Take words out, do not speak faster.
3. `python make_deck.py` again, and download the new deck.
4. The hard questions: a classmate plays the jury and asks. One question for each person.

## The first listener

A person who does not know the project listens: `python rehearse.py`, choose 2. At the end, close the deck and ask the 3 questions. The team stays silent.

They say something different? Change the words, not the listener.

Commit the rehearsals and the changes, push, merge request.

## Hand in

On `main`: `git pull`, then `python check_app.py`, and choose z. Keep `my_deck.html` and the PDF: you need them for the Demo Day.

## The rules

- No name of a person on the slides, and no name of a school.
- No voice recording, no photo, no video. The timer is enough.
- After a rehearsal: one thing that worked, then one thing to change. We speak about the words, not about the person.
- 20 calls maximum for each person.

## Bug hunt (optional, at home, after you hand in)

`python bug_hunt_timer.py`: 3 bugs, no AI call.
