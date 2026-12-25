# ============================================================
# CENIT AI ARCHITECTS - Session 31 - THE FACTS OF OUR TEAM (ready to use)
# Free: python show_proofs.py - What can we say to the jury, and prove?
# ============================================================

import results
from public_examples import EXAMPLES
from watch_user import collect, load_visits


def make_facts():
    """The facts that are already in the repository. Nothing is invented here."""
    facts = []
    for number, when in [(1, "before the fix"), (2, "after the fix")]:
        visits = load_visits(number)
        if visits:
            facts.append(str(results.count_alone(visits)) + " of " + str(len(visits)) + " user(s) finished alone, " + when)
    first = load_visits(1)
    if first:
        after = [problem["place"] for problem in collect(load_visits(2))]
        now = results.choose(collect(first))[0]
        facts += ["a problem that we worked on: " + item["place"] + (" (a user met it again)" if item["place"] in after else "") for item in now]
    facts.append(str(len([item for item in EXAMPLES if len(item["checked"].split()) >= 3])) + " replies of the demo were checked by a human")
    return facts


if __name__ == "__main__":   # only when we run THIS file
    print("WE CAN PROVE:\n" + "\n".join("- " + fact for fact in make_facts()))
    if not load_visits(1) + load_visits(2):
        print("- no user yet: say it to the jury, do not invent one")
    print("\nA few users show something. They do not prove everything: say the number, not \"everybody\".")
