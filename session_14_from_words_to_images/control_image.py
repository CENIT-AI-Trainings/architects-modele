# ============================================================
# CENIT AI ARCHITECTS - Session 14 - CONTROL YOUR IMAGE
# A vague prompt, a recipe in 5 parts, then ONE change.
# Tests A to E are free: they never call the AI.
# ============================================================

SEED = 7   # the same number for the 3 images: a fair comparison
VAGUE = "A robot in a city"

# STEP 1 - TODO: write the 5 parts of your image
RECIPE = {
    "subject": "",   # who or what? how many? which colour?
    "action": "",    # doing what?
    "place": "",     # where? when?
    "style": "",     # photo, flat poster, watercolour... which colours?
    "framing": "",   # close-up, wide view, from above... where is the empty space?
}


def build_prompt(recipe):
    """{'subject': 'a cat', 'place': 'on a boat'} -> 'a cat, on a boat'"""
    # STEP 2 - TODO: put all the parts in one text, with ", " between them.
    #   Skip a part if it is empty. Tip: recipe.values(), a list, then ", ".join(...)

    return recipe["subject"]


# STEP 3 - TODO: choose ONE part to change, and its new value
CHANGED_PART = "place"
NEW_VALUE = ""

# STEP 4 - TODO: write 3 things that we can check with our eyes
CHECKS = ["", "", ""]   # example: "Are there exactly 3 robots?"


def change_one(recipe, part, value):
    """Return a copy of the recipe with one different part."""
    new_recipe = dict(recipe)
    new_recipe[part] = value
    return new_recipe


def check(condition):
    return "OK" if condition else "not yet"


if __name__ == "__main__":   # only when we run THIS file
    sample = {"subject": "a cat", "action": "sleeping", "place": "on a boat", "style": "photo", "framing": "close-up"}
    print("Test A (5 parts written)  :", check(all(RECIPE.values())))
    print("Test B (all in the prompt):", check(build_prompt(sample) == "a cat, sleeping, on a boat, photo, close-up"))
    print("Test C (skips empty parts):", check(build_prompt(change_one(sample, "action", "")) == "a cat, on a boat, photo, close-up"))
    print("Test D (one real change)  :", check(
        CHANGED_PART in RECIPE and NEW_VALUE != "" and NEW_VALUE != RECIPE[CHANGED_PART]))
    print("Test E (3 checks)         :", check(all(CHECKS)))

    prompts = {
        "1": ("vague", VAGUE),
        "2": ("recipe", build_prompt(RECIPE)),
        "3": ("one_change", build_prompt(change_one(RECIPE, CHANGED_PART, NEW_VALUE))),
    }
    for number, (name, prompt) in prompts.items():
        print(number, "-", name, ":", prompt)

    choice = input("1 image: write 1, 2 or 3. Other = stop: ").strip()
    if choice in prompts:
        from image_tools import make_image, ask_judge
        name, prompt = prompts[choice]
        path = make_image(prompt, name, "1:1", SEED)
        if path and choice != "1" and all(CHECKS):
            print("Open the image, then answer.")
            score = 0
            for question in CHECKS:
                if ask_judge(question):
                    score = score + 1
            print("Respected:", str(score) + "/3")
