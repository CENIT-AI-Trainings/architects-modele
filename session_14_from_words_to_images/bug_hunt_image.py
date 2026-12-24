# CENIT AI ARCHITECTS - Session 14 - BUG HUNT (optional): the image that never comes
# The AI sends 3 images. The program says "saved"... but we cannot open them.
# The 3 tests must say OK. Find the 3 bugs, one per test.
# Free: no AI call, no key needed, no file on your disk.

import base64

DISK = {}   # our pretend disk: file name -> content
PNG_START = b"\x89PNG"   # a real PNG image always starts like this


class FakeReply:
    """A pretend reply of the image service."""

    def __init__(self, status_code, content=b""):
        self.status_code = status_code
        self.image_text = base64.b64encode(content).decode()


def save_image(reply, name):
    """Save the image on our disk. Return True if it worked."""
    if reply.status_code == 402:
        print("Problem: no credit left.")
    DISK[name] = reply.image_text
    return True


def save_series(replies):
    for number, reply in enumerate(replies, start=1):
        save_image(reply, "robot.png")


def is_image(content):
    return isinstance(content, bytes) and content.startswith(PNG_START)


def check(condition):
    return "OK" if condition else "PROBLEM"


good_reply = FakeReply(200, PNG_START + b" a nice robot")
save_series([good_reply, good_reply, good_reply])
print("On the disk  :", list(DISK))
print("First content:", list(DISK.values())[0][:12])
series_size = len(DISK)
first = list(DISK.values())[0]
saved = save_image(FakeReply(402), "no_credit.png")
print("Saved without credit?", saved)
print("-----")
print("Test A (a real image)       :", check(is_image(first)))
print("Test B (3 images, 3 files)  :", check(series_size == 3))
print("Test C (no credit, no file) :", check(not saved and "no_credit.png" not in DISK))
