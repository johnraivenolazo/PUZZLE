#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Try ALL variations of "thedenisopen" as password
Including different capitalizations, spacing, numbers, etc.
"""

import zipfile
import itertools

zip_file = "F89E9HWEFLKJ32.zip"

base = "thedenisopen"

# Generate all possible variations
passwords = []

# Basic variations
passwords.extend([
    base,
    base.upper(),
    base.capitalize(),
    base.title(),
])

# With spaces
passwords.extend([
    "the den is open",
    "THE DEN IS OPEN",
    "The Den Is Open",
    "TheDenIsOpen",
    "theDenIsOpen",
    "theden isopen",
    "the denisopen",
])

# With underscores
passwords.extend([
    "the_den_is_open",
    "THE_DEN_IS_OPEN",
    "theden_isopen",
    "the_denisopen",
])

# With numbers (Day 67, Day 84, etc.)
passwords.extend([
    f"{base}67",
    f"{base}84",
    f"{base}_67",
    f"{base}_84",
    f"67{base}",
    f"84{base}",
    "den67",
    "den84",
    "den_67",
    "den_84",
])

# Without "the"
passwords.extend([
    "denisopen",
    "DENISOPEN",
    "DenIsOpen",
    "den_is_open",
    "DEN_IS_OPEN",
])

# With filename
filename = "F89E9HWEFLKJ32"
passwords.extend([
    f"{base}F89E9HWEFLKJ32",
    f"F89E9HWEFLKJ32{base}",
    f"{base}_{filename}",
])

# Try all capitalization combinations (limited to first few chars to avoid too many)
# For speed, let's try common patterns
for word in ["the", "den", "is", "open"]:
    passwords.extend([
        base.replace(word, word.upper()),
        base.replace(word, word.capitalize()),
    ])

print("=" * 80)
print(f"TRYING ALL VARIATIONS OF 'thedenisopen' AS PASSWORD")
print("=" * 80)
print(f"Base: {base}")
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
                if i % 10 == 0:
                    print(f"  Tried {i}/{len(passwords)}...", end='\r')
                continue
        
        if not success:
            print(f"\n❌ None of {len(passwords)} variations worked.")
            print(f"\n📋 Tried passwords based on:")
            print(f"   - 'thedenisopen' (all variations)")
            print(f"   - With spaces/underscores")
            print(f"   - With day numbers (67, 84)")
            print(f"   - Different capitalizations")
            print(f"\n💡 Need more clues from journal or other files...")

except Exception as e:
    print(f"Error: {e}")

print("\n" + "=" * 80)

