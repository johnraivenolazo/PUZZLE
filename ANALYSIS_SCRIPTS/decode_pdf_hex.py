#!/usr/bin/env python3
"""
Decode hex strings found in PDF Page 3
"""

import binascii

print("=" * 70)
print("DECODING HEX STRINGS FROM PDF PAGE 3")
print("=" * 70)

# Hex strings found in Page 3
hex_strings = [
    "7468697369736E6F7474686570617373776F72640A",  # "thisisnotthepassword\n"
    "646F20796F75206B6E6F7720776869636820726F6164206C6561",  # "do you know which road lea"
    "H1D1D9D2F3D",  # This looks like a pattern
]

print("\nDecoding hex strings:\n")

for i, hex_str in enumerate(hex_strings, 1):
    print(f"String {i}: {hex_str}")
    
    if hex_str.startswith("H"):
        print(f"  -> This looks like a reference pattern: {hex_str}")
        # Try interpreting as cell references
        # H1D1D9D2F3D -> H1, D1, D9, D2, F3, D?
        print("  -> Could be: H1, D1, D9, D2, F3, D")
    else:
        try:
            decoded = binascii.unhexlify(hex_str).decode('utf-8')
            print(f"  -> Decoded: {decoded}")
        except:
            print(f"  -> Could not decode as hex")

# Also check the text "WHERE THE ROAD LEADS"
print("\n" + "=" * 70)
print("ANALYZING 'WHERE THE ROAD LEADS'")
print("=" * 70)
print("Text found: WHERE THE ROAD LEADS")
print("This might be the password or a clue!")

# Try variations
candidates = [
    "WHERE THE ROAD LEADS",
    "WhereTheRoadLeads",
    "wheretheroadleads",
    "WHERETHEROADLEADS",
    "WhereTheRoad",
    "TheRoadLeads",
]

print("\nPassword candidates:")
for pwd in candidates:
    print(f"  - {pwd}")

print("\n" + "=" * 70)
print("TRYING THESE AS ZIP PASSWORDS")
print("=" * 70)

import zipfile
import os

zip_path = "Forest Road Incident – DO NOT OPEN.zip"
extract_path = "Forest_Road_Incident_Extracted_Final"

# Add the decoded strings to candidates
if len(hex_strings) >= 2:
    try:
        decoded1 = binascii.unhexlify(hex_strings[0]).decode('utf-8').strip()
        decoded2 = binascii.unhexlify(hex_strings[1]).decode('utf-8').strip()
        candidates.extend([decoded1, decoded2])
    except:
        pass

candidates.extend([
    "H1D1D9D2F3D",
    "H1D1D9D2F3D".lower(),
])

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
    print("\n✗ These passwords didn't work.")
    print("But we found important clues in the PDF!")

print("\n" + "=" * 70)




