#!/usr/bin/env python3
"""
Try logic-based passwords from spreadsheet analysis
"""

import zipfile
import os

zip_path = "Forest Road Incident – DO NOT OPEN.zip"
extract_path = "Forest_Road_Incident_Extracted_Final"

print("=" * 70)
print("TRYING LOGIC-BASED PASSWORDS")
print("=" * 70)

candidates = [
    # Logic: Notes from D17, D29, D38
    "CheckCameraRecovery",
    "checkcamerarecovery",
    "Check Camera Recovery",
    "check camera recovery",
    
    # Logic: D3 Notes (Row 3)
    "Leftcampsiteearly",
    "Left campsite early",
    "leftcampsiteearly",
    
    # Logic: Combined Notes
    "CheckCameraRecoveryLeftcampsiteearly",
    "CheckCameraRecoveryLeftCampsiteEarly",
    "Check Camera Recovery Left campsite early",
    
    # Logic: H1 (Title) + Notes
    "NorthernForestDisappearances",
    "Northern Forest Disappearances",
    "NorthernForestDisappearances2024",
    "NorthernCheckCameraRecovery",
    
    # Suspicious Decoded Strings (Found in Row 37 & 40)
    "09f3jreoifjlsdfalq23f",
    "ojdfs83f83flfwqdfafs",
    "09f3jreoifjlsdfalq23fojdfs83f83flfwqdfafs", # Combined
    "ojdfs83f83flfwqdfafs09f3jreoifjlsdfalq23f", # Combined Reverse
    
    # Specific Spreadsheet Values
    "facebook.com.com.com",
    "https://youtube.com/",
    "facebook",
    "youtube",
    
    # Names from Key Rows (B47, B48, B49)
    "AveryAlexZoe",
    "PriceCarterRamirez",
    "B47B48B49",
    "Avery K. Price",
    "Alex P. Carter",
    "Zoe L. Ramirez",
    
    # Reference Number variations
    "H1D-D17-D29-D38-D3NO",
    "H1DD17D29D38D3NO",
    "H1D-D17-D29-D38-D3NL",
    "H1DD17D29D38D3NL",
    "Observer",
    "OBSERVER",
    "Hidden",
    "HIDDEN",
    
    # Logic: H1D + D3N
    "HiddenObserver",
    "HIDDENOBSERVER",
    "HeaderNotes",
]

print(f"Testing {len(candidates)} logical passwords...")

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
            # print(f"  ✗ Incorrect: {pwd}")
            pass
        except Exception as e:
            print(f" Error with {pwd}: {e}")

if found:
    print(f"\nFiles extracted to: {extract_path}")
    print("Listing extracted files:")
    for root, dirs, files in os.walk(extract_path):
        for file in files:
            print(f"  - {file}")
else:
    print("\n✗ Logic passwords failed.")
    print("Checking D3 and H1 specific values again...")

print("\n" + "=" * 70)




