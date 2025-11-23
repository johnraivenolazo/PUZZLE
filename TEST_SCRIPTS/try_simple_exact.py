#!/usr/bin/env python3
"""
Try very simple and exact passwords we might have missed
Maybe it's something simple we're overthinking
"""

import zipfile
import os

zip_path = "Forest Road Incident – DO NOT OPEN.zip"
extract_path = "Forest_Road_Incident_Extracted_Final"

print("=" * 70)
print("TRYING SIMPLE AND EXACT PASSWORDS")
print("=" * 70)

candidates = [
    # Very simple ones
    "password",
    "PASSWORD",
    "Password",
    "123456",
    "12345678",
    
    # Exact reference number (case variations)
    "H1D-D17-D29-D38-D3N_",
    "h1d-d17-d29-d38-d3n_",
    "H1d-D17-D29-D38-D3n_",
    
    # Without dashes
    "H1DD17D29D38D3N_",
    "h1dd17d29d38d3n_",
    "H1Dd17D29D38D3N_",
    
    # Pattern exact
    "H1D1D9D2F3D",
    "h1d1d9d2f3d",
    "H1d1D9D2F3D",
    
    # Simple text
    "WHERE THE ROAD LEADS",
    "where the road leads",
    "Where The Road Leads",
    
    # Recovery related
    "Recovery",
    "RECOVERY",
    "recovery",
    "Camera Recovery",
    "CAMERA RECOVERY",
    "camerarecovery",
    
    # Check Camera Recovery (from Notes)
    "Check",
    "CHECK",
    "check",
    "CheckCameraRecovery",
    "CHECKCAMERARECOVERY",
    
    # Maybe it's just the missing symbol?
    "O",
    "L",
    "N",
    "_",
    
    # Or the complete reference with O/L
    "H1D-D17-D29-D38-D3NO",
    "H1D-D17-D29-D38-D3NL",
    "H1DD17D29D38D3NO",
    "H1DD17D29D38D3NL",
]

print(f"Testing {len(candidates)} simple passwords...")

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
    print("\n✗ Even simple passwords didn't work.")
    print("\nWe've tried over 650 passwords!")
    print("The password must be:")
    print("1. Something very specific we haven't thought of")
    print("2. In a format we haven't tried (maybe with special characters?)")
    print("3. Related to the actual submission process we don't know about")
    print("\nPlease check:")
    print("- Is there any other instruction or clue we haven't seen?")
    print("- What exactly do you need to DO to submit the puzzle?")
    print("- Is the password shown somewhere after submission?")

print("\n" + "=" * 70)




