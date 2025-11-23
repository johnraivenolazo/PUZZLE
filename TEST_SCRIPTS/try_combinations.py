#!/usr/bin/env python3
"""
Try combinations of H1D1D9D2F3D with Camera Recovery entries
"""

import zipfile
import os

zip_path = "Forest Road Incident – DO NOT OPEN.zip"
extract_path = "Forest_Road_Incident_Extracted_Final"

print("=" * 70)
print("TRYING COMBINATIONS OF H1D1D9D2F3D WITH TEXT ENTRIES")
print("=" * 70)

# Base pattern
pattern = "H1D1D9D2F3D"

# Text entries from Camera Recovery
texts = [
    "WHERE THE ROAD LEADS",
    "WhereTheRoadLeads",
    "wheretheroadleads",
    "WHERETHEROADLEADS",
    "Log recovery complete",
    "Logrecoverycomplete",
    "LOG RECOVERY COMPLETE",
    "L0g f1l3 c0rrupt3d",
    "L0gf1l3c0rrupt3d",
]

candidates = [
    # Pattern alone (already tried, but try variations)
    pattern,
    pattern.lower(),
    pattern.upper(),
    pattern.replace("1", "I").replace("D", "D"),
    
    # Pattern + text combinations
    pattern + texts[0],
    pattern + texts[1],
    pattern + texts[2],
    texts[0] + pattern,
    texts[1] + pattern,
    
    # Pattern with separators
    f"{pattern}-{texts[1]}",
    f"{texts[1]}-{pattern}",
    f"{pattern}_{texts[1]}",
    
    # Maybe the pattern needs to be interpreted differently
    # H1D1D9D2F3D -> remove numbers? -> HDDDDFD
    "HDDDDFD",
    "hddddfd",
    "HDDDDFD" + texts[1],
    
    # Or extract just letters/numbers
    "H1D1D9D2F3D".replace("H", "").replace("D", "").replace("F", ""),  # 11923
    "11923",
    "11923" + texts[1],
]

print(f"Testing {len(candidates)} combination passwords...")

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
            print(f"  ✗ {pwd[:50]}...")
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
    print("\n✗ None of the combinations worked.")
    print("\nWe've exhausted all possibilities from the XLSX file.")
    print("The password might be:")
    print("1. In the form submission confirmation")
    print("2. Derived from a pattern we haven't figured out")
    print("3. Related to your actual name (JOHN RAIVEN OLAZO) in some way")
    print("4. In the original puzzle image metadata")

print("\n" + "=" * 70)




