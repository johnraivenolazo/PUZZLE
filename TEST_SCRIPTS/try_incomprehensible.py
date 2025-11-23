#!/usr/bin/env python3
"""
Try "incomprehensible" and H1D1D9D2F3D pattern as passwords
"""

import zipfile
import os

zip_path = "Forest Road Incident – DO NOT OPEN.zip"
extract_path = "Forest_Road_Incident_Extracted_Final"

print("=" * 70)
print("TRYING 'INCOMPREHENSIBLE' AND PATTERN-BASED PASSWORDS")
print("=" * 70)

candidates = [
    # From the question "what's incomprehensible?"
    "incomprehensible",
    "INCOMPREHENSIBLE",
    "Incomprehensible",
    "what's incomprehensible",
    "whats incomprehensible",
    "whatsincomprehensible",
    
    # H1D1D9D2F3D pattern
    "H1D1D9D2F3D",
    "h1d1d9d2f3d",
    "H1D1D9D2F3D".replace("H1", "").replace("D1", "").replace("D9", "").replace("D2", "").replace("F3", "").replace("D", ""),
    
    # Try interpreting H1D1D9D2F3D as cell references
    # D1 = "Notes", D9 = "Not responding to calls", D2 = "No trace after sunset"
    # Extract first letters?
    "NotesNotrespondingtocallsNotraceaftersunset",
    "NotesNotresponding",
    "Notrespondingtocalls",
    
    # Or maybe extract from Reference Numbers in those cells?
    # But we'd need to check the spreadsheet again
    
    # "THEROAD" repeated
    "THEROAD",
    "theroad",
    "TheRoad",
    "THEROADTHEROAD",  # First part of the repeated string
    
    # Combination
    "THEROADLEADS",
    "theroadleads",
    "TheRoadLeads",
]

print(f"Testing {len(candidates)} password variations...")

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
            if (i + 1) % 5 == 0:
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
    print("\n✗ These didn't work either.")
    print("\nLet me check the H1D1D9D2F3D pattern more carefully...")
    print("Maybe it refers to extracting letters from specific cells?")

print("\n" + "=" * 70)




