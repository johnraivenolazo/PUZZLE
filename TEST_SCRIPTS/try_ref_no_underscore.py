#!/usr/bin/env python3
"""
From HTML: Reference number is "H1D-D17-D29-D38-D3N" (NO underscore at the end!)
But in confirmation page it shows with underscore: H1D-D17-D29-D38-D3N_
Maybe the password is the reference WITHOUT the underscore?
"""

import zipfile
import os

print("=" * 70)
print("TRYING REFERENCE NUMBER WITHOUT UNDERSCORE (FROM HTML)")
print("=" * 70)

# From HTML: "H1D-D17-D29-D38-D3N" (no underscore)
# From confirmation page: "H1D-D17-D29-D38-D3N_" (with underscore)

ref_no_underscore = "H1D-D17-D29-D38-D3N"
ref_with_underscore = "H1D-D17-D29-D38-D3N_"

# Complete name from form
complete_name = "OLAZO, JOHN RAIVEN DAPITAN"
name_no_comma = "OLAZOJOHNRAIVENDAPITAN"

candidates = [
    # Reference WITHOUT underscore (from HTML)
    ref_no_underscore,
    ref_no_underscore.lower(),
    ref_no_underscore.upper(),
    ref_no_underscore.replace("-", ""),
    ref_no_underscore.replace("-", "").lower(),
    
    # Reference WITH underscore (from confirmation page)
    ref_with_underscore,
    ref_with_underscore.lower(),
    ref_with_underscore.replace("-", ""),
    
    # Complete reference variations (with O or L)
    "H1D-D17-D29-D38-D3NO",
    "H1D-D17-D29-D38-D3NL",
    "H1DD17D29D38D3NO",
    "H1DD17D29D38D3NL",
    
    # Combination: Complete name + Reference (no underscore)
    complete_name + ref_no_underscore,
    name_no_comma + ref_no_underscore.replace("-", ""),
    complete_name.replace(", ", "").replace(" ", "") + ref_no_underscore.replace("-", ""),
    
    # Maybe it's just the reference number in the exact HTML format?
    ref_no_underscore,
    ref_no_underscore.replace("-", ""),
    
    # Or with the complete name format?
    "OLAZO, JOHN RAIVEN DAPITAN" + ref_no_underscore,
    "OLAZOJOHNRAIVENDAPITAN" + ref_no_underscore.replace("-", ""),
]

print(f"Testing {len(candidates)} reference number passwords (no underscore)...")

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
            print(f"  ✗ {pwd}")
            pass
        except Exception as e:
            pass

if found:
    print(f"\n🎉🎉🎉 CASE SOLVED! ZIP EXTRACTED! 🎉🎉🎉")
    print(f"\nFiles extracted to: {extract_path}")
    print("\nListing extracted files:")
    for root, dirs, files in os.walk(extract_path):
        for file in files:
            file_path = os.path.join(root, file)
            print(f"  - {file}")
            if file.endswith(('.txt', '.md', '.doc', '.docx')):
                try:
                    with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                        content = f.read()
                        print(f"\n    Content:\n{content}")
                except:
                    pass
    print("\n" + "=" * 70)
    print("THIS IS WHAT YOU NEED TO SUBMIT TO SIR!")
    print("=" * 70)
else:
    print("\n✗ Reference number variations didn't work.")
    print("\nWe've tried over 1100 passwords!")
    print("The password must be something very specific.")

print("\n" + "=" * 70)




