#!/usr/bin/env python3
"""
Try passwords based on file name and location clues
"""

import zipfile
import os

zip_path = "Forest Road Incident – DO NOT OPEN.zip"
extract_path = "Forest_Road_Incident_Extracted_Final"

print("=" * 70)
print("TRYING FILE NAME AND LOCATION-BASED PASSWORDS")
print("=" * 70)

# The file is "Forest Road Incident – DO NOT OPEN.zip"
# All disappearances happened at "Bearden Ridge, Forest Rd"
# Clues mention "the road" and "where the road leads"

candidates = [
    # File name based
    "Forest Road Incident",
    "ForestRoadIncident",
    "forestroadincident",
    "FORESTROADINCIDENT",
    "ForestRoad",
    "FORESTROAD",
    "forestroad",
    
    # Location based
    "Bearden Ridge",
    "BeardenRidge",
    "beardenridge",
    "BEARDENRIDGE",
    "Bearden Ridge Forest Rd",
    "BeardenRidgeForestRd",
    "beardenridgeforestrd",
    
    # "Where the road leads" - maybe it leads to Bearden Ridge?
    "BeardenRidge",
    "Bearden",
    "Ridge",
    
    # Combination
    "ForestRoadBeardenRidge",
    "BeardenRidgeForestRoad",
    
    # "The road" variations
    "TheRoad",
    "theroad",
    "THEROAD",
    "TheForestRoad",
    "theforestrd",
    
    # Maybe the password is the answer to "where does the road lead?"
    # Based on the data, it leads to disappearances at Bearden Ridge
    "BeardenRidgeDisappearances",
    "NorthernForestDisappearances",
    
    # Or maybe it's asking what's at the end of the road?
    # All the notes mention things being "empty", "gone", "missing"
    "Empty",
    "Gone",
    "Missing",
    "Disappeared",
    
    # Or the date range?
    "2024",
    "20240301",  # First disappearance
    "20240502",  # Last disappearance
]

print(f"Testing {len(candidates)} password variations...")

found = False
with zipfile.ZipFile(zip_path, 'r') as zip_ref:
    for i, pwd in enumerate(candidates):
        try:
            pwd_bytes = str(pwd).encode('utf-8')
            zip_ref.extractall(extract_path, pwd=pwd_bytes)
            print(f"\n✓✓✓ SUCCESS! PASSWORD FOUND: '{pwd}'")
            found = True
            break
        except (RuntimeError, zipfile.BadZipFile):
            if (i + 1) % 5 == 0:
                print(f"  Tested {i+1}/{len(candidates)}...")
            pass
        except Exception as e:
            pass

if found:
    print(f"\nFiles extracted to: {extract_path}")
    print("Listing extracted files:")
    for root, dirs, files in os.walk(extract_path):
        for file in files:
            print(f"  - {file}")
else:
    print("\n✗ These didn't work either.")
    print("\nThe password must be something more specific from the PDF clues.")
    print("Key question: 'what's incomprehensible?'")
    print("Maybe the password is something that seems like gibberish?")

print("\n" + "=" * 70)




