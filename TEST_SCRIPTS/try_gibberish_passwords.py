#!/usr/bin/env python3
"""
Try the "incomprehensible" gibberish strings from PDF as passwords
"""

import zipfile
import os

zip_path = "Forest Road Incident – DO NOT OPEN.zip"
extract_path = "Forest_Road_Incident_Extracted_Final"

print("=" * 70)
print("TRYING 'INCOMPREHENSIBLE' GIBBERISH STRINGS")
print("=" * 70)

# Gibberish-looking strings from PDF Page 2 Notes column
candidates = [
    # From Page 2 Notes (look incomprehensible)
    "2D8o7mA9inBa0nt",
    "8N7oAt5a4b0le1",
    "AH2ig1h0",
    "9dFe0nsity",
    "CF6oDu5nEd4",
    "oFn",
    "0AFg9Eg8reDs7sive",
    "9FAun8Fg7uEs6",
    "EN8o7",
    "sAi5g4n0ifi1cant",
    "AS2a1m09pFle0",
    
    # From Page 3 hex decodings
    "DSFIJF339ASKDSAD",
    "DSFIJF339ASKDSAD".lower(),
    
    # H1D1D9D2F3D variations
    "H1D1D9D2F3D",
    "h1d1d9d2f3d",
    "H1D-1D-9D-2F-3D",
    "H1D1D9D2F3D".replace("H", "").replace("D", "").replace("F", ""),
    
    # Try extracting just numbers/letters
    "11923",
    "1D1D9D2F3D",
    
    # The actual word "incomprehensible"
    "incomprehensible",
    "INCOMPREHENSIBLE",
    "Incomprehensible",
]

print(f"Testing {len(candidates)} gibberish password variations...")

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
            print(f"  ✗ Incorrect: {pwd}")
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
    print("\n✗ None of these worked.")
    print("\nWe've tried hundreds of passwords. The password must be:")
    print("1. In a hidden cell we can't access via export")
    print("2. Derived from a pattern we haven't figured out yet")
    print("3. Related to the form submission confirmation")
    print("\nPlease check the spreadsheet directly in your browser")
    print("and look for any hidden cells, especially:")
    print("- Column H, Row 1 (H1)")
    print("- Any cells beyond Column E")
    print("- Cell comments/notes")

print("\n" + "=" * 70)




