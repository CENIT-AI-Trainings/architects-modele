# ============================================================
# CENIT AI ARCHITECTS - Session 14 - FIVE IMAGES, ONE INTENTION
# The subject and the style stay the same. The scene changes.
# Tests A to E are free: they never call the AI.
# ============================================================

from image_tools import RATIOS, make_image, ask_judge

# STEP 1 - TODO: what is this series for? For whom?
INTENTION = ""   # example: "5 posters for an invented robot club, to welcome beginners"
SUBJECT = ""     # precise: the same words for the 5 images
STYLE = ""       # precise: technique + 2 or 3 colours
SEED = 7

# STEP 2 - TODO: 5 scenes: a file name (no space), the scene, the format
SCENES = [
    ("scene_1", "", "1:1"),
    ("scene_2", "", "1:1"),
    ("scene_3", "", "1:1"),
    ("scene_4", "", "1:1"),
    ("scene_5", "", "1:1"),
]


def scene_prompt(scene):
    """Subject + scene + style, always in this order."""
    # STEP 3 - TODO: return the 3 texts with ", " between them

    return scene


def make_series(scenes, make):
    """Create each image. Return the list of the paths."""
    paths = []
    # STEP 4 - TODO: for each (name, scene, ratio) of scenes,
    #   call make(scene_prompt(scene), name, ratio, SEED) and keep the path in paths

    return paths


def check(condition):
    return "OK" if condition else "not yet"


if __name__ == "__main__":   # only when we run THIS file
    calls = []

    def fake_make(prompt, name, ratio, seed):
        """No AI: it only writes down what it receives."""
        calls.append((prompt, name, ratio, seed))
        return "images/" + name + ".jpg"

    written = [scene for name, scene, ratio in SCENES if scene != ""]
    names = [name for name, scene, ratio in SCENES]
    print("Test A (intention, subject, style):", check(INTENTION and SUBJECT and STYLE))
    print("Test B (scenes written)           :", check(len(written) == len(SCENES)), "-", len(written), "scenes")
    print("Test C (names and formats)        :", check(
        len(set(names)) == len(names) and all(ratio in RATIOS for name, scene, ratio in SCENES)))
    print("Test D (same subject, same style) :", check(scene_prompt("on the moon") == SUBJECT + ", on the moon, " + STYLE))
    paths = make_series([("a", "x", "1:1"), ("b", "y", "16:9")], fake_make)
    print("Test E (one image for each scene) :", check(
        paths == ["images/a.jpg", "images/b.jpg"] and [call[2] for call in calls] == ["1:1", "16:9"]))

    choice = input("all = the series, 1 to " + str(len(SCENES)) + " = one image, other = stop: ").strip().lower()
    chosen = []
    if choice == "all":
        chosen = SCENES
    elif choice.isdigit() and 1 <= int(choice) <= len(SCENES):
        chosen = [SCENES[int(choice) - 1]]

    for path in make_series(chosen, make_image):
        if path:
            print("\nOpen", path)
            respected = "yes" if ask_judge("Does it respect your intention?") else "no"
            mistake = input("What did the AI get wrong, or choose alone? ").strip()
            with open("gallery.txt", "a", encoding="utf-8") as file:
                file.write(path + " | respected: " + respected + " | " + mistake + "\n")

# BONUS - Keep the same character on the 5 images. Which words help the most?
