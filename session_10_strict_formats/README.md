# Session 10 · One word too many

1. `compare_models.py`: same prompt, 3 models (STEP 1 to 3).
2. `strict_format.py`: free tests first, then measure your prompt (STEP 1 to 3).
3. `prompt_library.md`: keep your 4 best prompts and their score.

Run from this folder: `python compare_models.py`, then `python strict_format.py`.

## Score a prompt that is not JSON (one word, a list of 3)

`strict_format.py` only measures the match JSON. For another format:
change `PROMPT` in `compare_models.py`, run it 5 times, and count by eye
how many answers of each model have exactly the right format (15 calls).
Copy the score into `prompt_library.md`.

## Bug hunt (optional, at home)

`python bug_hunt_format.py`: 3 bugs, no AI call.
