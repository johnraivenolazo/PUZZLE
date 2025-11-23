#!/usr/bin/env python3
"""
Try animal order as passwords for F89E9HWEFLKJ32.zip
Creative approach - maybe the order matters!
"""

import zipfile
import os

zip_file = "DOWNLOADED_FILES/F89E9HWEFLKJ32.zip"

def try_password(password, zip_file):
    """Try to extract ZIP with password"""
    try:
        with zipfile.ZipFile(zip_file, 'r') as zf:
            zf.extractall("DOWNLOADED_FILES/F89E9HWEFLKJ32_Extracted", pwd=password.encode('utf-8'))
            print(f"\n{'='*70}")
            print(f"*** SUCCESS! PASSWORD FOUND: {password} ***")
            print(f"{'='*70}\n")
            return True
    except:
        return False

print("=" * 70)
print("TRYING ANIMAL ORDER AS PASSWORDS")
print("=" * 70)

# Animals in order: hawk, fox, wolf, bear, eagle
animals = ["hawk", "fox", "wolf", "bear", "eagle"]
animal_initials = [a[0].upper() for a in animals]  # H, F, W, B, E
animal_first_two = [a[:2] for a in animals]  # ha, fo, wo, be, ea

print(f"\nAnimals: {animals}")
print(f"Initials: {animal_initials}")
print(f"First 2 letters: {animal_first_two}")

passwords_to_try = []

# Method 1: Full animal names combined
passwords_to_try.extend([
    ''.join(animals),  # hawkfoxwolfbeareagle
    '_'.join(animals),  # hawk_fox_wolf_bear_eagle
    '-'.join(animals),  # hawk-fox-wolf-bear-eagle
    ' '.join(animals),  # hawk fox wolf bear eagle
    ''.join([a.title() for a in animals]),  # HawkFoxWolfBearEagle
    ''.join([a.upper() for a in animals]),  # HAWKFOXWOLFBEAREAGLE
])

# Method 2: Reversed order
reversed_animals = list(reversed(animals))
passwords_to_try.extend([
    ''.join(reversed_animals),  # eaglebearwolffoxhawk
    '_'.join(reversed_animals),  # eagle_bear_wolf_fox_hawk
    '-'.join(reversed_animals),  # eagle-bear-wolf-fox-hawk
])

# Method 3: First letters
passwords_to_try.extend([
    ''.join(animal_initials),  # HFWBE
    ''.join(animal_initials).lower(),  # hfwbe
    '_'.join(animal_initials),  # H_F_W_B_E
    '-'.join(animal_initials),  # H-F-W-B-E
])

# Method 4: First 2 letters
passwords_to_try.extend([
    ''.join(animal_first_two),  # hafowobea
    '_'.join(animal_first_two),  # ha_fo_wo_be_ea
    '-'.join(animal_first_two),  # ha-fo-wo-be-ea
])

# Method 5: Take first letter of each word: HFWBE -> try variations
hfebe_variations = [
    'HFWBE',
    'hfwbe',
    'H-F-W-B-E',
    'H_F_W_B_E',
    'HFWBE1987',  # Add date
    'HFWBE09',  # Add partial date
    'HFWBE13',  # Add day
]

passwords_to_try.extend(hfebe_variations)

# Method 6: Animal count (5 animals)
passwords_to_try.extend([
    '5hawks', '5foxes', '5wolves', '5bears', '5eagles',
    'hawk5', 'fox5', 'wolf5', 'bear5', 'eagle5',
])

# Method 7: Combine with folder date
passwords_to_try.extend([
    ''.join(animals) + '1987',
    ''.join(animals) + '09131987',
    ''.join(animals) + '0913',
    ''.join(animal_initials) + '1987',
])

# Method 8: Try individual animals as password (maybe one is special?)
for animal in animals:
    passwords_to_try.extend([
        animal,
        animal.upper(),
        animal.title(),
        animal + '1987',
        animal + '09',
        animal + '13',
    ])

# Method 9: Try as coordinates or numbers
# Maybe animals map to numbers?
animal_numbers = {
    'hawk': 1,
    'fox': 2,
    'wolf': 3,
    'bear': 4,
    'eagle': 5
}
passwords_to_try.extend([
    ''.join([str(animal_numbers[a]) for a in animals]),  # 12345
    '-'.join([str(animal_numbers[a]) for a in animals]),  # 1-2-3-4-5
    '_'.join([str(animal_numbers[a]) for a in animals]),  # 1_2_3_4_5
])

# Method 10: Last letters
animal_last_letters = [a[-1] for a in animals]  # k, x, f, r, e
passwords_to_try.extend([
    ''.join(animal_last_letters),  # kxfre
    ''.join(animal_last_letters).upper(),  # KXFRE
])

# Method 11: Every other animal
passwords_to_try.extend([
    ''.join(animals[::2]),  # hawk, wolf, eagle -> hawkwolfeagle
    ''.join(animals[1::2]),  # fox, bear -> foxbear
])

# Method 12: Combine with "den" or "den13" (from journal)
passwords_to_try.extend([
    ''.join(animals) + 'den',
    ''.join(animals) + 'den13',
    ''.join(animal_initials) + 'den',
    ''.join(animal_initials) + 'den13',
])

print(f"\nGenerated {len(set(passwords_to_try))} password candidates")
print(f"\nTrying passwords...\n")

tried = set()
for i, password in enumerate(passwords_to_try, 1):
    if password and password not in tried:
        tried.add(password)
        if 3 <= len(password) <= 50:
            if i % 20 == 0:
                print(f"  Progress: {i}/{len(set(passwords_to_try))}")
            
            if try_password(password, zip_file):
                exit(0)

print(f"\n  Tested {len(tried)} passwords")
print("\n" + "=" * 70)
print("NO PASSWORD FOUND FROM ANIMAL ORDER")
print("=" * 70)
print("\nTop candidates tried:")
print(f"  {'hawkfoxwolfbeareagle'}")
print(f"  {'HFWBE'}")
print(f"  {'eaglebearwolffoxhawk'} (reversed)")
print(f"  {'hawkfoxwolfbeareagle1987'} (with date)")

print("\nNext ideas:")
print("  1. Check if XOR images reveal animal order as text")
print("  2. Combine animals with frame numbers (08, 12, 15)")
print("  3. Try animals as hex encoding")
print("  4. Check combined images for animal patterns")


