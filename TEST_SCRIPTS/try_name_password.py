#!/usr/bin/env python3
"""
Try the user's name as password
"""

import zipfile
import os

zip_path = "Forest Road Incident – DO NOT OPEN.zip"
extract_path = "Forest_Road_Incident_Extracted"

print("=" * 70)
print("TRYING USER NAME AS PASSWORD")
print("=" * 70)

# Name variations
name = "JOHN RAIVEN OLAZO"
candidates = [
    name,                               # JOHN RAIVEN OLAZO
    name.replace(" ", ""),              # JOHNRAIVENOLAZO
    name.lower(),                       # john raiven olazo
    name.replace(" ", "").lower(),      # johnraivenolazo
    "John Raiven Olazo",                # Title Case
    "JohnRaivenOlazo",                  # TitleCaseNoSpace
    "OLAZO",                            # Last Name
    "Olazo",
    "JOHN",                             # First Name
    "John",
    "RAIVEN",                           # Middle Name
    "Raiven",
    f"SEND {name}",                     # With puzzle prefix
    f"SEND{name.replace(' ', '')}",
]

print(f"Testing {len(candidates)} name variations...")

found = False
with zipfile.ZipFile(zip_path, 'r') as zip_ref:
    for pwd in candidates:
        try:
            pwd_bytes = str(pwd).encode('utf-8')
            zip_ref.extractall(extract_path, pwd=pwd_bytes)
            print(f"\n✓✓✓ SUCCESS! PASSWORD FOUND: '{pwd}'")
            found = True
            break
        except (RuntimeError, zipfile.BadZipFile):
            print(f"  ✗ Incorrect: {pwd}")
            continue
        except Exception as e:
            pass

if found:
    print(f"\nFiles extracted to: {extract_path}")
    print("Listing extracted files:")
    for root, dirs, files in os.walk(extract_path):
        for file in files:
            print(f"  - {file}")
else:
    print("\n✗ Name password failed.")

print("\n" + "=" * 70)




