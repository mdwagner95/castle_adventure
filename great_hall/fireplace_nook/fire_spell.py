# fire_spell.py
# Run with:  python3 fire_spell.py

import time, random

_k = "CASTLE"
_d = [6, 12, 17, 17, 30, 19, 6, 8, 31]
_pw = ''.join(chr(c ^ ord(_k[i % len(_k)])) for i, c in enumerate(_d))

print("\nThe fire crackles and roars...")
time.sleep(1)

visions = [
    "a sword made of smoke",
    "a key that melts before you grab it",
    "the face of someone who ate too much confusion sauce",
]
print("You see in the flames:", random.choice(visions))
time.sleep(1)

print("\nOne ember floats down and burns a word into the floor:\n")
time.sleep(1)

print("  +--------------------------+")
print("  |   PASSWORD #2:           |")
print(f"  |     {_pw:<20}  |")
print("  +--------------------------+")
print()
print("Write it down before the smoke clears.")
print("The cat does not react. The cat has seen things.")
