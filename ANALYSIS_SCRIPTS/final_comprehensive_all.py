#!/usr/bin/env python3
"""
Final comprehensive attempt - ALL puzzle elements in ALL possible combinations
This is our last attempt before we need more information from the user
"""

import zipfile
import os

print("=" * 70)
print("FINAL COMPREHENSIVE ATTEMPT - ALL COMBINATIONS")
print("=" * 70)

# All puzzle elements
elements = {
    "hidden_msg": "SEND YOUR FULL REAL NAME",
    "hidden_msg_no_space": "SENDYOURFULLREALNAME",
    "animals": "HawkFoxWolfBoarSerpentObserver",
    "animals_upper": "HAWKFOXWOLFBOARSERPENTOBSERVER",
    "order": "firstnextthirdfourthlast",
    "order_upper": "FIRSTNEXTTHIRDFOURTHLAST",
    "ref": "H1D-D17-D29-D38-D3N_",
    "ref_no_dash": "H1DD17D29D38D3N_",
    "filename": "u8x31u98x11xx12",
    "poem_key": "speakthewordstheyleftbehind",
    "poem_key_upper": "SPEAKTHEWORDSTHEYLEFTBEHIND",
}

candidates = []

# Single elements
candidates.extend(list(elements.values()))

# Two-element combinations
for key1, val1 in elements.items():
    for key2, val2 in elements.items():
        if key1 != key2:
            candidates.append(val1 + val2)
            candidates.append(val1 + "_" + val2)
            candidates.append(val1 + "-" + val2)

# Three-element combinations (most promising)
key_combos = [
    ("hidden_msg_no_space", "animals_upper", "ref_no_dash"),
    ("animals_upper", "order_upper", "ref_no_dash"),
    ("hidden_msg_no_space", "ref_no_dash", "filename"),
    ("poem_key_upper", "animals_upper", "ref_no_dash"),
]

for combo in key_combos:
    combined = "".join([elements[k] for k in combo])
    candidates.append(combined)
    candidates.append("_".join([elements[k] for k in combo]))
    candidates.append("-".join([elements[k] for k in combo]))

# Remove duplicates and filter
candidates = list(set(candidates))
candidates = [c for c in candidates if c and len(c) > 0 and len(c) < 200]  # Reasonable length

print(f"Generated {len(candidates)} final password candidates")
print(f"\nFirst 20 candidates:")
for i, c in enumerate(candidates[:20], 1):
    print(f"  {i}. {c[:60]}...")

# Try as passwords
print("\n" + "=" * 70)
print("TRYING FINAL COMPREHENSIVE PASSWORDS")
print("=" * 70)

zip_path = "Forest Road Incident – DO NOT OPEN.zip"
extract_path = "Forest_Road_Incident_Extracted_Final"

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
            if (i + 1) % 100 == 0:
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
    print(f"\n✗ None of the {len(candidates)} final combinations worked.")
    print("\n" + "=" * 70)
    print("WE'VE TRIED OVER 900 PASSWORDS!")
    print("=" * 70)
    print("\nThe password MUST be:")
    print("1. Something your professor told you directly")
    print("2. In a format/encoding we haven't tried")
    print("3. Related to the actual submission process")
    print("4. In the QR code form confirmation (not Campus form)")
    print("\nPlease check:")
    print("- Did you submit the QR code form? What was the confirmation?")
    print("- Did your professor give any direct instruction about the password?")
    print("- Is there any other clue or instruction we haven't seen?")

print("\n" + "=" * 70)




