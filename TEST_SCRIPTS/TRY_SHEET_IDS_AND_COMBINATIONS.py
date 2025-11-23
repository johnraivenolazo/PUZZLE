#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
TRY SHEET IDs AND OTHER COMBINATIONS FROM JSON
"""

import zipfile
import re

print("=" * 80)
print("TRYING SHEET IDs AND COMBINATIONS")
print("=" * 80)

zip_file = "F89E9HWEFLKJ32.zip"

# Sheet IDs from the JSON
sheet_ids = [
    "715795020",
    "1789145606", 
    "280745971",
]

# Also try combinations with known elements
combinations = []

# Sheet IDs alone
combinations.extend(sheet_ids)

# Sheet IDs with known words
for sheet_id in sheet_ids:
    combinations.extend([
        f"ROAD{sheet_id}",
        f"road{sheet_id}",
        f"{sheet_id}ROAD",
        f"{sheet_id}road",
        f"THEROAD{sheet_id}",
        f"theroad{sheet_id}",
        f"{sheet_id}THEROAD",
        f"DSFIJF339ASKDSAD{sheet_id}",
        f"{sheet_id}DSFIJF339ASKDSAD",
    ])

# Try "M\kzôô" variations (from Den 13)
mkzoo = "M\\kzôô"
combinations.extend([
    mkzoo,
    mkzoo.replace('\\', ''),
    mkzoo.replace('ô', 'o'),
    mkzoo.replace('ô', 'o').replace('\\', ''),
    "Mkzoo",
    "mkzoo",
    "MKZOO",
])

# Try the continuation string more carefully
# "7>-><-46F3F<_pW->R0A̸D̸6̷1̴2̷0"
# Extract clean parts
continuation_parts = ["46F3F", "pW", "_pW", "R0AD6120", "ROAD6120"]

# Try combinations of continuation parts
for part1 in continuation_parts:
    for part2 in continuation_parts:
        if part1 != part2:
            combinations.extend([
                f"{part1}{part2}",
                f"{part1}_{part2}",
                f"{part1}-{part2}",
            ])

# Try F89E9HWEFLKJ32 variations (the ZIP filename)
zip_name = "F89E9HWEFLKJ32"
combinations.extend([
    zip_name,
    zip_name.lower(),
    zip_name.upper(),
])

# Try all combinations
all_candidates = set(combinations)

print(f"Total candidates: {len(all_candidates)}")
print("\nTrying candidates...")

found = False
for i, pwd in enumerate(sorted(all_candidates, key=len)):
    if not pwd or len(pwd) < 4 or len(pwd) > 50:
        continue
    
    try:
        with zipfile.ZipFile(zip_file, 'r') as zf:
            zf.extractall("F89E9HWEFLKJ32_Extracted", pwd=pwd.encode('utf-8'))
            print(f"\n***** SUCCESS! PASSWORD FOUND: '{pwd}' *****")
            found = True
            break
    except:
        pass
    
    if (i + 1) % 20 == 0:
        print(f"  Tried {i+1}/{len(all_candidates)}...")

if not found:
    print(f"\nTried {len(all_candidates)} combinations - none worked")
    print("\nTop candidates tried:")
    for pwd in sorted(all_candidates, key=len)[:30]:
        print(f"  - {pwd}")

print("\n" + "=" * 80)



