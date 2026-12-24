# ============================================================
# CENIT AI ARCHITECTS - Session 15 - TWO MODELS, ONE REPORT
# A row = (file, truth, answer). We know the truth, so we can measure.
# Tests A to E are free: they never call the AI.
# ============================================================

from classify import LABELS, RULES, classify
from vision_tools import MODELS, ask_vision, grid_text, load_results, load_truth, save_results


def count_good(rows):
    """How many answers are equal to the truth?"""
    good = 0
    # STEP 1 - TODO: for each (name, truth, answer) of rows, add 1 if the answer is the truth

    return good


def find_mistakes(rows):
    """Return {("lamp", "bowl"): 2, ...}: a lamp was called bowl 2 times."""
    mistakes = {}
    # STEP 2 - TODO: for each row where the answer is NOT the truth,
    #   add 1 to mistakes[(truth, answer)]. Tip: mistakes.get(pair, 0) + 1

    return mistakes


def worst_mistake(mistakes):
    """Return the most frequent pair, or None if there is no mistake."""
    # STEP 3 - TODO: if mistakes is empty, return None.
    #   Else return the pair with the biggest number. Tip: max(mistakes, key=mistakes.get)

    return None


# STEP 4 - TODO: AFTER you read the 2 grids, write your decision
BEST_MODEL = ""       # which model, and why? Use a number.
HUMAN_CHECK = ""      # which images must a human check? Why?
LIMIT = ""            # what does this small test NOT prove?


def run_model(model, truths):
    """Classify each image. Return the rows, or None if the AI stopped answering."""
    rows = []
    for name, truth in truths:
        answer = classify(name, model, ask_vision)
        if answer is None:
            return None
        rows.append((name, truth, answer))
    return rows


def model_text(model, rows):
    """The part of the report about one model."""
    lines = ["## " + model, "", "Score: " + str(count_good(rows)) + "/" + str(len(rows)), "",
             "```", grid_text(rows, LABELS), "```", ""]
    for name, truth, answer in rows:
        if answer != truth:
            lines.append("- " + name + ": truth " + truth + ", answer " + answer)
    worst = worst_mistake(find_mistakes(rows))
    if worst:
        lines.append("\nMost frequent mistake: " + worst[0] + " -> " + worst[1])
    return "\n".join(lines) + "\n"


def write_report():
    parts = ["# Classification report\n", "Labels: " + ", ".join(LABELS), "\nRules: " + " ".join(RULES) + "\n"]
    for model in MODELS.values():
        rows = load_results(model)
        if rows:
            parts.append(model_text(model, rows))
    parts.append("## My decision\n\n- Best model: " + BEST_MODEL + "\n- A human must check: " + HUMAN_CHECK
                 + "\n- What this test does not prove: " + LIMIT + "\n")
    with open("report.md", "w", encoding="utf-8") as file:
        file.write("\n".join(parts))
    print("\n".join(parts))
    print("Saved: report.md")


def check(condition):
    return "OK" if condition else "not yet"


if __name__ == "__main__":   # only when we run THIS file
    sample = [("a", "lamp", "lamp"), ("b", "lamp", "bowl"), ("c", "rug", "invalid"),
              ("d", "lamp", "bowl"), ("e", "bowl", "bowl")]
    expected = {("lamp", "bowl"): 2, ("rug", "invalid"): 1}
    print("Test A (count the good ones)  :", check(count_good(sample) == 2))
    print("Test B (count the mistakes)   :", check(find_mistakes(sample) == expected))
    print("Test C (the worst mistake)    :", check(worst_mistake(expected) == ("lamp", "bowl")))
    print("Test D (a perfect AI: no crash):", check(count_good(sample[:1]) == 1 and worst_mistake({}) is None))
    print("Test E (your decision)        :", check(BEST_MODEL and HUMAN_CHECK and LIMIT))

    choice = input("1 or 2 = test this model, r = write the report (free), other = stop: ").strip().lower()
    if choice in MODELS:
        truths = load_truth()
        if input("How many images, 6 or 12? ").strip() != "12":
            truths = truths[:6]
        rows = run_model(MODELS[choice], truths)
        if rows is None:
            print("The test is not finished: nothing is saved.")
        else:
            save_results(MODELS[choice], rows)
            print("\n" + model_text(MODELS[choice], rows))
    elif choice == "r":
        write_report()

# BONUS - Add 2 of your session 14 images to the folder photos and 2 lines to truth.csv.
#   Invented images only: no real person, no photo of someone.
