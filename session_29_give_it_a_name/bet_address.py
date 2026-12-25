# CENIT AI ARCHITECTS - Session 29 - THE BET
# The real bank has the address river-bank.example. Which address belongs to it?
# Vote first. Then run: python bet_address.py
# All these addresses are INVENTED. Do not try to open them.

ADDRESSES = ["https://river-bank.example.secure-login.example/home",
             "https://help.river-bank.example/card",
             "https://river-bank-help.example/card",
             "https://r1ver-bank.example/home"]
REAL = "river-bank.example"


def find_owner(address):
    """Who owns this address? Remove https://, stop at the first /, then keep the last 2 parts."""
    host = address.split("//")[1].split("/")[0]
    return ".".join(host.split(".")[-2:])


for number, address in enumerate(ADDRESSES, 1):
    owner = find_owner(address)
    print(str(number) + ".", address)
    print("   The owner is:", owner, "-> the real bank" if owner == REAL else "-> somebody else!")
    input("   Next: press Enter. ")
print("Read the end first: before the first /, the last 2 parts say who owns the address.")
print("(Some addresses need 3 parts, for example the ones that end with .co.uk)")
print("Our demo: the start is our name, but the end belongs to the hosting website. We are guests.")
