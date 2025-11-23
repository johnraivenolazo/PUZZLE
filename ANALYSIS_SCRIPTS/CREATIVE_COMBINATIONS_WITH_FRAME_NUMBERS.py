#!/usr/bin/env python3
"""
Creative Combinations with Frame Numbers and More
Combine with frame numbers (08, 12, 15), hex encoding, etc.
"""

import numpy as np
from PIL import Image
import os
import zipfile
import binascii

output_dir = "DOWNLOADED_FILES/COMBINED_FRAMES_ANALYSIS"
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
print("CREATIVE COMBINATIONS WITH FRAME NUMBERS")
print("=" * 70)

# Animals and frame numbers
animals = ["hawk", "fox", "wolf", "bear", "eagle"]
frame_numbers = ["08", "12", "15"]  # From footage_index.csv

passwords_to_try = []

# Method 1: Animals with frame numbers
print("\n1. ANIMALS WITH FRAME NUMBERS:")
print("-" * 70)

for animal in animals:
    for frame_num in frame_numbers:
        passwords_to_try.extend([
            animal + frame_num,  # hawk08
            animal.upper() + frame_num,  # HAWK08
            animal.title() + frame_num,  # Hawk08
            frame_num + animal,  # 08hawk
            animal + '_' + frame_num,  # hawk_08
            animal + '-' + frame_num,  # hawk-08
        ])

# All animals with frame numbers
for frame_num in frame_numbers:
    passwords_to_try.extend([
        ''.join(animals) + frame_num,  # hawkfoxwolfbeareagle08
        ''.join([a[0].upper() for a in animals]) + frame_num,  # HFWBE08
        frame_num + ''.join(animals),  # 08hawkfoxwolfbeareagle
    ])

# Method 2: Frame numbers as hex
print("\n2. FRAME NUMBERS AS HEX / BINARY:")
print("-" * 70)

frame_hex_variations = [
    '0x08', '0x12', '0x15',
    '08', '12', '15',
    '0812', '1215', '081215',
    '0x0812', '0x1215', '0x081215',
]

passwords_to_try.extend(frame_hex_variations)

# Method 3: Animals as hex encoding
print("\n3. ANIMALS AS HEX ENCODING:")
print("-" * 70)

for animal in animals:
    try:
        # Convert animal name to hex
        hex_encoded = binascii.hexlify(animal.encode('utf-8')).decode('ascii')
        passwords_to_try.extend([
            hex_encoded,
            hex_encoded.upper(),
            '0x' + hex_encoded,
        ])
    except:
        pass

# All animals combined as hex
try:
    all_animals = ''.join(animals)
    hex_all = binascii.hexlify(all_animals.encode('utf-8')).decode('ascii')
    passwords_to_try.extend([hex_all, hex_all.upper(), '0x' + hex_all])
except:
    pass

# Method 4: Initials with frame numbers
print("\n4. INITIALS WITH FRAME NUMBERS:")
print("-" * 70)

initials = ''.join([a[0].upper() for a in animals])  # HFWBE
for frame_num in frame_numbers:
    passwords_to_try.extend([
        initials + frame_num,  # HFWBE08
        frame_num + initials,  # 08HFWBE
        initials.lower() + frame_num,  # hfwbe08
    ])

# Method 5: Frame numbers in different formats
print("\n5. FRAME NUMBERS IN DIFFERENT FORMATS:")
print("-" * 70)

frame_combinations = [
    '081215',
    '08-12-15',
    '08_12_15',
    '0812_15',
    '08_1215',
    '8-12-15',
    '8_12_15',
    'frame08',
    'frame12',
    'frame15',
    'frame081215',
]

passwords_to_try.extend(frame_combinations)

# Method 6: Combine with date (09-13-1987)
print("\n6. COMBINE WITH DATE:")
print("-" * 70)

date_variations = ['1987', '09131987', '09-13-1987', '0913']
for animal in animals:
    for date in date_variations:
        passwords_to_try.extend([
            animal + date,
            date + animal,
            animal + '_' + date,
        ])

# All animals with date
for date in date_variations:
    passwords_to_try.extend([
        ''.join(animals) + date,
        date + ''.join(animals),
        ''.join([a[0].upper() for a in animals]) + date,  # HFWBE1987
    ])

# Method 7: Shadow-related (from incident notes: "shadows moved before sound")
print("\n7. SHADOW-RELATED:")
print("-" * 70)

shadow_passwords = [
    'shadow',
    'shadows',
    'shadow08',
    'shadow12',
    'shadow15',
    'shadows08',
    'shadowmoved',
    'shadowbefore',
]

passwords_to_try.extend(shadow_passwords)

# Method 8: Road-related (incident notes: "Do not follow the road after dark")
print("\n8. ROAD-RELATED:")
print("-" * 70)

road_passwords = [
    'road',
    'road08',
    'road12',
    'road15',
    'road081215',
    'roadafterdark',
    'followroad',
]

passwords_to_try.extend(road_passwords)

# Try all passwords
unique_passwords = list(set(passwords_to_try))
print(f"\n{'='*70}")
print(f"TESTING {len(unique_passwords)} CREATIVE PASSWORDS")
print("=" * 70)

tested = 0
for password in sorted(unique_passwords):
    if 3 <= len(password) <= 50:
        if tested % 50 == 0 and tested > 0:
            print(f"  Progress: {tested}/{len(unique_passwords)}")
        
        if try_password(password, zip_file):
            exit(0)
        
        tested += 1

print(f"\n  Tested {tested} passwords")
print("\n" + "=" * 70)
print("NO PASSWORD FOUND FROM CREATIVE COMBINATIONS")
print("=" * 70)


