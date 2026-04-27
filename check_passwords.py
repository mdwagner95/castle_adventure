#!/usr/bin/env python3
# check_passwords.py
# Run from castle_adventure/:  python3 check_passwords.py
#
# Passwords are checked with SHA-256 hashes — no peeking!

import hashlib

CHALLENGES = [
    ("Password #1 — Gatehouse      ", "291f2a9deb7c4bd80696b43280acf0e2ee1ddb184fba1c74cf29d1cc49eb5455"),
    ("Password #2 — Fireplace      ", "9565041230cd55a6837bb4bd1c0303bd1460d8332e9cc55900c1ea1fb47352e9"),
    ("Password #3 — Supply Closet  ", "27672815d8c2b79e46656e461d027b6d3a9169264ed6d0592c1b9fd563360705"),
    ("Password #4 — Observatory    ", "b6d150bbafc697535c29ec99b215cee8f2e35fd51ee16f20ecae4999188a9ef7"),
    ("Password #5 — Secret Garden  ", "c4d14b35bf22f47d8f49c0f69b4e536eb2280588b8e2827782f55e21ee9c88b1"),
]

def check(guess, expected):
    return hashlib.sha256(guess.strip().upper().encode()).hexdigest() == expected

print()
print("=" * 50)
print("   CASTLE TERMINALORIA — PASSWORD CHECKER")
print("=" * 50)
print()

score = 0
results = []

for i, (label, h) in enumerate(CHALLENGES, 1):
    guess = input(f"  [{i}/5] {label}: ").strip()
    if check(guess, h):
        print("         Correct!\n")
        score += 1
        results.append((label.strip(), True))
    else:
        print("         Incorrect — keep searching...\n")
        results.append((label.strip(), False))

print("=" * 50)
print(f"  SCORE: {score} / 5\n")
for label, passed in results:
    mark = "OK" if passed else "X "
    print(f"    [{mark}]  {label}")
print()

if score == 5:
    name = input("  ALL 5 CORRECT! Enter your name: ").strip()
    print()
    print("  " + "* " * 18)
    print(f"\n  Congratulations, {name}!\n")
    print("  Commands you used on this adventure:")
    print("    ls   ls -la   cd   pwd   cat   python3")
    print("    open   mkdir   touch   rm   echo")
    print()
    print("  You are hereby declared:")
    print("      MASTER OF THE TERMINAL")
    print()
    print("  The castle bows.")
    print("  Cinders the cat opens both eyes.")
    print("  Oswin cries a little. He says it is allergies.")
    print("\n  " + "* " * 18)
else:
    print("  Keep exploring! Hints:")
    hints = {
        "Password #1 — Gatehouse":     "  -> gatehouse/  use  ls  then  cat  each file",
        "Password #2 — Fireplace":     "  -> great_hall/fireplace_nook/  run  python3 fire_spell.py",
        "Password #3 — Supply Closet": "  -> armory/supply_closet/  mkdir vault, cd vault, touch key.txt, cd .., python3 unlock_vault.py",
        "Password #4 — Observatory":   "  -> tower/mid_floor/  run  open observatory_star_chart.jpg  and read the bottom",
        "Password #5 — Secret Garden": "  -> secret_garden/  rm pile_of_leaves.txt  then  python3 garden_secret.py",
    }
    for label, passed in results:
        if not passed and label in hints:
            print(hints[label])
    print()

print("=" * 50)
print()
