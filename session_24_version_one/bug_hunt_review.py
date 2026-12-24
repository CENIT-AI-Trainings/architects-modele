# CENIT AI ARCHITECTS - Session 24 - BUG HUNT (optional): the reviewer that is too fast
# This program helps a team to prepare a version. It decides too fast!
# The 3 tests must say OK. Find the 3 bugs, one per test.
# Free: no AI call, no key needed.


def find_remarks(reply):
    """Cut the reply of the AI into a list of remarks. An empty line is not a remark."""
    remarks = []
    for line in reply.split("\n"):
        remarks.append(line.strip())
    return remarks


def can_merge(remarks):
    """True if ALL the true remarks are repaired. A false remark does not stop the merge."""
    for remark in remarks:
        if remark["true"] and remark["repaired"]:
            return True
    return False


def next_version(version):
    """v1.0 -> v1.1 -> v1.2 ... After v1.9 comes v1.10."""
    number = float(version[1:]) + 0.1
    return "v" + str(round(number, 1))


def check(condition):
    return "OK" if condition else "PROBLEM"


reply = "The empty text is accepted.\n\nThe button has no name.\n"
one_left = [{"true": True, "repaired": True}, {"true": True, "repaired": False}]
only_false = [{"true": False, "repaired": False}]
print("Remarks found:", len(find_remarks(reply)))
print("One true remark is not repaired. Merge?", can_merge(one_left))
print("After v1.9 comes", next_version("v1.9"))
print("-----")
print("Test A (the remarks)   :", check(find_remarks(reply) == ["The empty text is accepted.", "The button has no name."]))
print("Test B (the merge)     :", check(
    not can_merge(one_left) and can_merge(only_false) and can_merge([{"true": True, "repaired": True}])))
print("Test C (the version)   :", check(next_version("v1.0") == "v1.1" and next_version("v1.9") == "v1.10"))
