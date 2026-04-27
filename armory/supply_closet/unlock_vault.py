# unlock_vault.py
# Run with:  python3 unlock_vault.py

import os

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
    print("  |     BONECRUSHER          |")
    print("  +--------------------------+")
    print()
    print("  Write it down!")
    print()
    print("  (Oswin named it. He said it sounded 'professional.')")
