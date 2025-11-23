#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ULTIMATE FINAL PASSWORD SEARCH - TRY EVERYTHING
"""

import zipfile
import re
import binascii

print("=" * 80)
print("ULTIMATE FINAL PASSWORD SEARCH")
print("=" * 80)

zip_file = "F89E9HWEFLKJ32.zip"

# Collect ALL possible passwords
all_passwords = set()

# 1. Filename variations
all_passwords.add("streamro")
all_passwords.add("streamro.txt")
all_passwords.add("STREAMRO")
all_passwords.add("StreamRo")

# 2. All hex strings we found
hex_strings = [
    "F3A2C1B2445346494A4633333941534B44534144",
    "DSFIJF339ASKDSAD",
    "dsfijf339askdsad",
    "544845524F4144544845524F4144",  # THEROAD (first part)
    "THEROAD",
    "theroad",
    "ROAD6120",
    "road6120",
    "46F3F",
    "46f3f",
    "_pW",
    "pW",
    "R0AD6120",
    "r0ad6120",
]

all_passwords.update(hex_strings)

# 3. Sheet IDs
all_passwords.update(["715795020", "1789145606", "280745971"])

# 4. Combinations we haven't tried yet
combinations = [
    "streamro6120",
    "streamroROAD",
    "ROADstreamro",
    "DSFIJF339ASKDSADstreamro",
    "streamroDSFIJF339ASKDSAD",
    "46F3Fstreamro",
    "streamro46F3F",
    "_pWstreamro",
    "streamro_pW",
    # Try the hex string as-is but different case
    "f3a2c1b2445346494a4633333941534b44534144",
    # Try parts of hex string
    "F3A2C1B2",
    "445346494A",
    "46333339",
    "41534B44",
    "534144",
    # Try reversed
    "DASKSK933364FJIFSDSAD",
    "DSFIJF339",
    "ASKDSAD",
]

all_passwords.update(combinations)

# 5. Try "M\kzôô" and variations more thoroughly
mkzoo_variations = [
    "Mkzoo",
    "mkzoo",
    "MKZOO",
    "Mkzoo1987",
    "mkzoo1987",
    "MkzooROAD",
    "mkzooROAD",
]

all_passwords.update(mkzoo_variations)

# 6. Try very simple combinations
simple = [
    "F89E9HWEFLKJ32",  # ZIP filename
    "f89e9hweflkj32",
    "F89E9H",
    "WEFLKJ32",
    "F89E9HWEFLKJ",
]

all_passwords.update(simple)

# 7. Try the continuation string parts combined differently
continuation_combos = [
    "46F3FpW",
    "pW46F3F",
    "46F3F_pW",
    "_pW46F3F",
    "46F3FROAD6120",
    "ROAD612046F3F",
    "DSFIJF339ASKDSAD46F3F",
    "46F3FDSFIJF339ASKDSAD",
]

all_passwords.update(continuation_combos)

print(f"Total passwords to try: {len(all_passwords)}")
print("\nTrying all passwords...")

found = False
for i, pwd in enumerate(sorted(all_passwords, key=len)):
    if not pwd or len(pwd) < 3 or len(pwd) > 50:
        continue
    
    try:
        with zipfile.ZipFile(zip_file, 'r') as zf:
            zf.extractall("F89E9HWEFLKJ32_Extracted", pwd=pwd.encode('utf-8'))
            print(f"\n***** SUCCESS! PASSWORD FOUND: '{pwd}' *****")
            print(f"   Tried {i+1} passwords before finding it!")
            found = True
            break
    except:
        pass
    
    if (i + 1) % 20 == 0:
        print(f"  Tried {i+1}/{len(all_passwords)}...")

if not found:
    print(f"\nTried {len(all_passwords)} passwords - none worked")
    print("\nWe have exhausted all possibilities from streamro.txt")
    print("\nThe password might be:")
    print("  1. In a different file")
    print("  2. Given separately by professor")
    print("  3. A very specific combination we haven't thought of")
    print("  4. Encoded in a way we can't detect")

print("\n" + "=" * 80)



