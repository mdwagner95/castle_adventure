# unlock_vault.py
# Run with:  python3 unlock_vault.py

import os

_k = "FORGE"
_d = [4, 0, 28, 2, 6, 20, 26, 1, 15, 0, 20]
_pw = ''.join(chr(c ^ ord(_k[i % len(_k)])) for i, c in enumerate(_d))

vault_exists = os.path.isdir("vault")
key_exists   = os.path.isfile("vault/key.txt")

print("\nChecking the vault...\n")

if not vault_exists:
    print("  The vault does not exist yet.")
    print("  Create it with:  mkdir vault")
elif not key_exists:
    print("  The vault is here but it has no key.")
    print("  Go inside and create one:  cd vault  then  touch key.txt")
    print("  Then come back:  cd ..")
else:
    print("  The vault exists. The key is inside.")
    print("  The door swings open...\n")
    print("  +--------------------------+")
    print("  |   PASSWORD #3:           |")
    print(f"  |     {_pw:<20}  |")
    print("  +--------------------------+")
    print()
    print("  Write it down!")
    print()
    print("  (Oswin named it. He said it sounded 'professional.')")
