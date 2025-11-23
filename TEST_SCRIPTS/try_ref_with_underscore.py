#!/usr/bin/env python3
"""
Try the reference number with underscore as password
The confirmation page shows: H1D-D17-D29-D38-D3N_
And the underscore is a link to the spreadsheet
"""

import zipfile
import os

zip_path = "Forest Road Incident – DO NOT OPEN.zip"
extract_path = "Forest_Road_Incident_Extracted_Final"

print("=" * 70)
print("TRYING REFERENCE NUMBER WITH UNDERSCORE AS PASSWORD")
print("=" * 70)

# Reference number from confirmation page
ref_with_underscore = "H1D-D17-D29-D38-D3N_"

candidates = [
    # Exact reference number from confirmation page
    ref_with_underscore,
    ref_with_underscore.lower(),
    ref_with_underscore.upper(),
    
    # Without dashes
    ref_with_underscore.replace("-", ""),
    ref_with_underscore.replace("-", "").lower(),
    
    # Just the underscore (if it's the link itself)
    "_",
    
    # Reference number variations we tried before, but now with underscore
    "H1D-D17-D29-D38-D3NO_",  # With O
    "H1D-D17-D29-D38-D3NL_",  # With L
    "H1DD17D29D38D3N_",
    "H1DD17D29D38D3NO_",
    "H1DD17D29D38D3NL_",
    
    # Maybe the password is the reference number itself (we tried before but let's try again with underscore)
    ref_with_underscore,
    
    # Combination with other clues
    ref_with_underscore + "WHERE THE ROAD LEADS",
    ref_with_underscore + "H1D1D9D2F3D",
]

print(f"Testing {len(candidates)} password variations with underscore...")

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
            print(f"  ✗ {pwd}")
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
    print("\n✗ Reference number with underscore didn't work.")
    print("\nSince the underscore is a link to the spreadsheet,")
    print("maybe the password is in the cell that the underscore points to?")
    print("Or maybe clicking the underscore reveals something?")

print("\n" + "=" * 70)




