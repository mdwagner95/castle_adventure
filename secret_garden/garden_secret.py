# garden_secret.py
# Run with:  python3 garden_secret.py

import os

print("\nYou kneel by the old fountain and brush at the ground...\n")

if os.path.isfile("pile_of_leaves.txt"):
    print("  The leaves are still here! You cannot see underneath.")
    print()
    print("  Remove the leaf pile first:  rm pile_of_leaves.txt")
    print("  Then run this script again.")
else:
    print("  The leaves are gone.")
    print("  Underneath, curled in a tiny ball, is a dust bunny.")
    print("  It blinks at you. It has been here a very long time.\n")
    print("  +--------------------------+")
    print("  |   PASSWORD #5:           |")
    print("  |     DUSTBUNNY            |")
    print("  +--------------------------+")
    print()
    print("  You have all 5 passwords!")
    print("  Go to castle_adventure/ and run:")
    print("    python3 check_passwords.py")
