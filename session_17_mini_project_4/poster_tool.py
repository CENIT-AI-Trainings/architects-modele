# ============================================================
# CENIT AI ARCHITECTS - Session 17 - MINI-PROJECT 4: FROM IDEA TO POSTER
# idea -> recipe -> picture -> check -> human -> file
# Tests A to E are free: they never call the AI.
# ============================================================

from poster_tools import SPARE_TOOLS, TOOLS, read_json


def build_prompt(idea):
    """Return the prompt: change one idea into the recipe of a poster."""
    # STEP 1 - TODO: complete this text. Ask for ONLY JSON, with these 4 keys:
    #   "title": 30 characters or less      "line": the day, the hour, the place
    #   "picture": what we see, one sentence, 30 words or less
    #   "must_see": a list of 3 short things that we can check with our eyes
    #   And one rule: a real person, a brand or something dangerous?
    #   Then answer only {"refused": "the reason"}
    text = "Make a poster."

    return text + "\nThe idea: " + idea


def read_recipe(reply):
    """Reply of the AI -> recipe. None if our program cannot use it."""
    recipe = read_json(reply)
    if recipe is None or "refused" in recipe:
        return recipe
    # STEP 2 - TODO: return None if one thing is wrong:
    #   "title", "line" or "picture" is missing or empty. Tip: not recipe.get(key)
    #   the title has more than 30 characters
    #   "must_see" is not a list of 3 things. Tip: isinstance(things, list) and len(things) == 3

    return recipe


def picture_prompt(recipe):
    """The prompt for the image AI. The title is NOT for the image AI."""
    # STEP 3 - TODO: add the 3 things of must_see (tip: ", ".join(...)),
    #   a style that you choose, and this rule: "no text, no letters"

    return recipe["picture"]


def make_poster(idea, tools):
    """The complete chain. Return the path of the poster, or the reason why it stopped."""
    recipe = read_recipe(tools["write"](build_prompt(idea)))
    if recipe is None:
        return "STOP: no recipe"
    if "refused" in recipe:
        return "STOP: refused"
    # STEP 4 - TODO: finish the chain.
    #   path = tools["draw"](the picture prompt)          -> None? return "STOP: no picture"
    #   missing = tools["look"](path, recipe["must_see"])
    #   tools["human"](recipe, path, missing)             -> False? return "STOP: human said no"
    #   return tools["save"](path, recipe)

    return "STOP: the chain is not finished"


# ---------- the free tests ----------

def fake_tools(steps, reply, path="p.jpg", accept=True):
    """5 false tools: they only write their name in the list steps."""
    def tool(name, result):
        def run(*things):
            steps.append(name)
            return result
        return run
    return {"write": tool("write", reply), "draw": tool("draw", path), "look": tool("look", []),
            "human": tool("human", accept), "save": tool("save", "poster.png")}


def run_fake(reply, path="p.jpg", accept=True):
    steps = []
    result = make_poster("a robot race", fake_tools(steps, reply, path, accept))
    return result, steps


GOOD = ('{"title": "Robot Race", "line": "Sunday, 3 pm, in the park", "picture": "two small robots run",'
        ' "must_see": ["two robots", "a red flag", "trees"]}')


def check(condition):
    return "OK" if condition else "not yet"


if __name__ == "__main__":   # only when we run THIS file
    prompt = build_prompt("a robot race")
    print("Test A (the prompt)      :", check(all(word in prompt for word in [
        "a robot race", "JSON", '"title"', '"line"', '"picture"', '"must_see"', '"refused"'])))
    print("Test B (the control)     :", check(read_recipe(GOOD) is not None and all(read_recipe(bad) is None for bad in [
        "Here is your poster!", GOOD.replace("Robot Race", ""), GOOD.replace("Robot Race", "R" * 31),
        GOOD.replace('"line"', '"text"'), GOOD.replace(', "trees"', "")])))
    drawing = picture_prompt(read_json(GOOD))
    print("Test C (no title inside) :", check(all(word in drawing for word in [
        "two small robots run", "a red flag", "trees", "no text"]) and "Robot Race" not in drawing))
    print("Test D (the chain)       :", check(
        run_fake(GOOD) == ("poster.png", ["write", "draw", "look", "human", "save"])))
    print("Test E (the chain stops) :", check(
        run_fake('{"refused": "a real person"}') == ("STOP: refused", ["write"])
        and run_fake(GOOD, path=None) == ("STOP: no picture", ["write", "draw"])
        and run_fake(GOOD, accept=False) == ("STOP: human said no", ["write", "draw", "look", "human"])))

    choice = input("1 = make a poster (3 calls), s = spare tools (no call), other = stop: ").strip().lower()
    if choice == "1":
        print("Result:", make_poster(input("Your idea, in one sentence: "), TOOLS))
    elif choice == "s":
        print("Result:", make_poster("a night of lanterns", SPARE_TOOLS))
