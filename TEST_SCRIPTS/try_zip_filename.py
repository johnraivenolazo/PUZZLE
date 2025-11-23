#!/usr/bin/env python3
"""
Try the ZIP file name itself as password
File: "Forest Road Incident – DO NOT OPEN.zip"
Maybe the password is the file name or part of it?
"""

import zipfile
import os

zip_path = "Forest Road Incident – DO NOT OPEN.zip"
extract_path = "Forest_Road_Incident_Extracted_Final"

print("=" * 70)
print("TRYING ZIP FILE NAME AS PASSWORD")
print("=" * 70)

candidates = [
    # Full file name (without .zip extension)
    "Forest Road Incident – DO NOT OPEN",
    "ForestRoadIncidentDONOTOPEN",
    "forestroadincidentdonotopen",
    "FORESTROADINCIDENTDONOTOPEN",
    
    # Parts of file name
    "Forest Road Incident",
    "ForestRoadIncident",
    "forestroadincident",
    "FORESTROADINCIDENT",
    
    "DO NOT OPEN",
    "DONOTOPEN",
    "donotopen",
    "DONOTOPEN",
    
    # With reference number
    "ForestRoadIncidentH1D-D17-D29-D38-D3N_",
    "ForestRoadIncidentH1DD17D29D38D3N_",
    
    # Maybe it's related to the spreadsheet title?
    "Northern Forest Disappearances",
    "NorthernForestDisappearances",
    "northernforestdissappearances",
    
    # Or the location from spreadsheet?
    "Bearden Ridge",
    "BeardenRidge",
    "beardenridge",
    "BEARDENRIDGE",
    "Bearden Ridge Forest Rd",
    "BeardenRidgeForestRd",
    
    # Combination: Location + Incident
    "BeardenRidgeForestRoadIncident",
    "BEARDENRIDGEFORESTROADINCIDENT",
]

print(f"Testing {len(candidates)} file name based passwords...")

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
    print("\n" + "=" * 70)
    print("🎉 ZIP FILE EXTRACTED! THIS IS THE END GAME!")
    print("=" * 70)
    print("Check the extracted files above - that's what you need to submit to sir!")
else:
    print("\n✗ File name passwords didn't work.")
    print("\n" + "=" * 70)
    print("SUMMARY:")
    print("=" * 70)
    print("YES - The ZIP file IS the end game!")
    print("\nOnce extracted, it will contain:")
    print("  - What to submit to sir")
    print("  - Proof of completion")
    print("  - Final instructions")
    print("\nBut we still need the password!")
    print("We've tried 900+ passwords - the password must be:")
    print("  1. In the QR code form confirmation (did you check that?)")
    print("  2. Something your professor told you")
    print("  3. A very specific format we haven't tried")

print("\n" + "=" * 70)




