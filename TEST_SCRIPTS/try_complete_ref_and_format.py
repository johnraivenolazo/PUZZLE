#!/usr/bin/env python3
"""
Try complete reference numbers with O and L since we had ambiguity
Also try the form submission format since that might be the submission instruction
"""

import zipfile
import os

zip_path = "Forest Road Incident – DO NOT OPEN.zip"
extract_path = "Forest_Road_Incident_Extracted_Final"

print("=" * 70)
print("TRYING COMPLETE REFERENCE NUMBERS AND SUBMISSION FORMATS")
print("=" * 70)

candidates = [
    # Complete reference numbers (with O and L)
    "H1D-D17-D29-D38-D3NO",
    "H1D-D17-D29-D38-D3NL",
    "H1DD17D29D38D3NO",
    "H1DD17D29D38D3NL",
    
    # With underscore
    "H1D-D17-D29-D38-D3NO_",
    "H1D-D17-D29-D38-D3NL_",
    "H1DD17D29D38D3NO_",
    "H1DD17D29D38D3NL_",
    
    # Form submission format (LASTNAME, FIRSTNAME)
    "OLAZO, JOHN RAIVEN",
    "OLAZO,JOHNRAIVEN",
    "olazo, john raiven",
    
    # Maybe the password is the submission format itself?
    "LASTNAME, FIRSTNAME",
    "LASTNAME,FIRSTNAME",
    "lastname, firstname",
    
    # Or the instruction format
    "SEND YOUR FULL REAL NAME",
    "SENDYOURFULLREALNAME",
    
    # Combination: Reference + Name
    "H1D-D17-D29-D38-D3NO_OLAZO,JOHNRAIVEN",
    "H1D-D17-D29-D38-D3NL_OLAZO,JOHNRAIVEN",
]

print(f"Testing {len(candidates)} passwords...")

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
    print("\n✗ None of these worked.")
    print("\nI really need to know what the underscore links to!")
    print("Please click the underscore and tell me what you see.")

print("\n" + "=" * 70)




