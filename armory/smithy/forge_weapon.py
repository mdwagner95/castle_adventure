# forge_weapon.py
# Run with:  python3 forge_weapon.py

import time

print("\nThe forge roars to life!\n")
name = input("Aldous squints at you. Your name, adventurer? ").strip()
choice = input("What will you forge? (sword / bow / shield): ").strip().lower()

print("\nAldous heats the metal... shapes it... plunges it in water...")
time.sleep(1.5)

weapons = {
    "sword":  f"THE BLADE OF {name.upper()} — never dulls",
    "bow":    f"THE BOW OF {name.upper()} — arrows always find their mark",
    "shield": f"THE SHIELD OF {name.upper()} — deflects blades and bad news",
}
result = weapons.get(choice, f"THE MYSTERY WEAPON OF {name.upper()} — nobody knows what it does")

print(f"\nYOUR WEAPON: {result}")
print("\nRecord it on your map. It is yours now.")
