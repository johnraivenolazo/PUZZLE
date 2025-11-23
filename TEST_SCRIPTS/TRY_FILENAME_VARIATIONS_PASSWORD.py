#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Try filename variations as password for F89E9HWEFLKJ32.zip
"""

import zipfile
import re

zip_file = "F89E9HWEFLKJ32.zip"
filename = "F89E9HWEFLKJ32"

passwords = []

# Extract patterns from filename
passwords.extend([
    filename,  # Original
    filename.lower(),  # lowercase
    filename.upper(),  # UPPERCASE
    filename[::-1],  # Reversed
    filename.replace("9", ""),  # Remove 9s
    filename.replace("E", ""),  # Remove Es
])

# Split patterns
passwords.extend([
    "F89", "E9", "HWEFLKJ32",
    "F89E9", "HWEFLKJ32",
])

# Letters only variations
letters_only = re.sub(r'[^A-Za-z]', '', filename)
numbers_only = re.sub(r'[^0-9]', '', filename)

passwords.extend([
    letters_only,
    letters_only.lower(),
    numbers_only,
])

# Try combinations
if letters_only and numbers_only:
    passwords.extend([
        f"{letters_only}{numbers_only}",
        f"{numbers_only}{letters_only}",
    ])

# Try removing first/last characters
if len(filename) > 2:
    passwords.extend([
        filename[1:],  # Remove first char
        filename[:-1],  # Remove last char
        filename[1:-1],  # Remove first and last
    ])

# Try every other character
passwords.extend([
    filename[::2],  # Every other from start
    filename[1::2],  # Every other from second
])

print("=" * 80)
print(f"TRYING FILENAME VARIATIONS AS PASSWORD")
print("=" * 80)
print(f"Filename: {filename}")
print(f"Total variations to try: {len(passwords)}\n")

success = False

try:
    with zipfile.ZipFile(zip_file, 'r') as z:
        for i, password in enumerate(passwords, 1):
            try:
                password_bytes = password.encode('utf-8')
                z.extractall("F89E9HWEFLKJ32_EXTRACTED", pwd=password_bytes)
                print(f"✅✅✅ SUCCESS! ✅✅✅")
                print(f"Password is: '{password}'")
                success = True
                break
            except Exception as e:
                if i % 5 == 0:
                    print(f"  Tried {i}/{len(passwords)}...", end='\r')
                continue
        
        if not success:
            print(f"\n❌ None of {len(passwords)} filename variations worked.")
            print(f"\nNeed to check journal or other files for password clue...")

except Exception as e:
    print(f"Error: {e}")

print("\n" + "=" * 80)

