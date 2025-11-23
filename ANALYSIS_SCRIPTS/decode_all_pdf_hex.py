#!/usr/bin/env python3
"""
Decode ALL hex strings from PDF and try as passwords
"""

import binascii
import zipfile
import os

print("=" * 70)
print("DECODING ALL HEX STRINGS FROM PDF")
print("=" * 70)

# All hex strings found in PDF
hex_strings = [
    "F3A2C1B2445346494A4633333941534B44534144",  # Line 52
    "544845524F4144544845524F4144544845524F4144544845524F4144544845524F4144544845524F4144",  # Line 53
    "7468697369736E6F7474686570617373776F72640A",  # Line 57 - "thisisnotthepassword"
    "646F20796F75206B6E6F7720776869636820726F6164206C6561647320",  # Line 59 (partial)
    "77686174277320696E636F6D70726568656E7369626C653F",  # Line 60
]

print("\nDecoding hex strings:\n")

decoded_strings = []
for i, hex_str in enumerate(hex_strings, 1):
    print(f"Hex {i}: {hex_str[:50]}...")
    try:
        decoded = binascii.unhexlify(hex_str).decode('utf-8', errors='ignore')
        print(f"  -> Decoded: {decoded}")
        decoded_strings.append(decoded.strip())
    except Exception as e:
        print(f"  -> Error: {e}")

# Also check the text clues
print("\n" + "=" * 70)
print("TEXT CLUES FROM PDF")
print("=" * 70)
print("Found text: 'WHERE THE ROAD LEADS'")
print("Found text: 'do you know which road leads' (from hex)")
print("Found pattern: 'H1D1D9D2F3D'")

# Build password candidates
candidates = [
    # From hex decodings
    "WHERE THE ROAD LEADS",
    "WhereTheRoadLeads",
    "wheretheroadleads",
    "WHERETHEROADLEADS",
    
    # Complete the question
    "do you know which road leads",
    "doyouknowwhichroadleads",
    "DoYouKnowWhichRoadLeads",
    "DOYOUKNOWWHICHROADLEADS",
    
    # Add decoded strings
] + decoded_strings

# Remove duplicates and empty strings
candidates = list(set([c for c in candidates if c and len(c) > 0]))

print(f"\nTotal password candidates: {len(candidates)}")

print("\n" + "=" * 70)
print("TRYING AS ZIP PASSWORDS")
print("=" * 70)

zip_path = "Forest Road Incident – DO NOT OPEN.zip"
extract_path = "Forest_Road_Incident_Extracted_Final"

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
            print(f"  ✗ Incorrect: {pwd[:50]}...")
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
    print("\n✗ All passwords failed.")
    print("\nLet me check what the other hex strings decode to...")

print("\n" + "=" * 70)




