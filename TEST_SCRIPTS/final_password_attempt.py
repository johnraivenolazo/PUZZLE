#!/usr/bin/env python3
"""
Final comprehensive attempt - combining all puzzle elements
"""

import zipfile
import os

zip_path = "Forest Road Incident – DO NOT OPEN.zip"
extract_path = "Forest_Road_Incident_Extracted_Final"

print("=" * 70)
print("FINAL COMPREHENSIVE PASSWORD ATTEMPT")
print("=" * 70)

# All puzzle elements we've found:
# 1. Hidden message: "SEND YOUR FULL REAL NAME"
# 2. QR code link: https://forms.gle/ACt1p4uKmWL1kAmL7
# 3. Reference number: H1D-D17-D29-D38-D3NO (or D3NL)
# 4. Google Drive link: https://drive.google.com/file/d/1Oea5KQbiAuU9cskqGou736XNKZdDtek4/view?usp=sharing
# 5. Spreadsheet: Northern Forest Disappearances - 2024
# 6. B47, B48, B49 pattern
# 7. Notes: Check, Camera, Recovery
# 8. Suspicious decoded strings: 09f3jreoifjlsdfalq23f, ojdfs83f83flfwqdfafs

candidates = [
    # Google Drive file ID
    "1Oea5KQbiAuU9cskqGou736XNKZdDtek4",
    "1Oea5KQbiAuU9cskqGou736XNKZdDtek4".lower(),
    
    # Google Drive file ID parts
    "1Oea5K",
    "QbiAuU9cskqG",
    "ou736XNKZdDtek4",
    
    # Form link ID
    "ACt1p4uKmWL1kAmL7",
    "ACt1p4uKmWL1kAmL7".lower(),
    
    # Reference number variations (all)
    "H1D-D17-D29-D38-D3NO",
    "H1DD17D29D38D3NO",
    "H1D-D17-D29-D38-D3NL",
    "H1DD17D29D38D3NL",
    "H1D-D17-D29-D38-D3N_",
    "H1DD17D29D38D3N_",
    
    # B codes with notes
    "B47Check",
    "B48Camera",
    "B49Recovery",
    "B47B48B49",
    "B47-B48-B49",
    "CheckCameraRecovery",
    
    # Suspicious decoded strings (try variations)
    "09f3jreoifjlsdfalq23f",
    "ojdfs83f83flfwqdfafs",
    "09f3jreoifjlsdfalq23fojdfs83f83flfwqdfafs",
    
    # Row 29 hex decoded (B48 Camera)
    "QbiAuU9cskqG",
    "QbiAuU9cskqG".lower(),
    
    # Camera frame 08
    "CameraFrame08",
    "B48CameraFrame08",
    "CameraB48Frame08",
    
    # Spreadsheet title
    "NorthernForestDisappearances2024",
    "NorthernForestDisappearances",
    
    # Location
    "BeardenRidge",
    "BeardenRidgeForestRd",
    "ForestRd",
    
    # Hidden message
    "SENDYOURFULLREALNAME",
    "SendYourFullRealName",
    
    # Observer
    "Observer",
    "OBSERVER",
    "TheObserver",
    
    # Combination: Reference + B codes
    "H1DD17D29D38D3NOB47B48B49",
    "H1D-D17-D29-D38-D3NO-B47-B48-B49",
    
    # Combination: Notes
    "CheckCameraRecovery",
    "CHECKCAMERARECOVERY",
    
    # Try the actual hex strings as passwords
    "303966336A72656F69666A6C736466616C71323366",  # Row 37
    "6F6A6466733833663833666C6677716466616673",  # Row 40
    "5162694175553963736B7147",  # Row 29
    
    # Try without dashes/spaces
    "H1DD17D29D38D3NO",
    "B47B48B49",
    
    # Try reversed
    "ON3D-83D-92D-71D-D1H",
    "94B84B74B",
]

print(f"Testing {len(candidates)} final password variations...")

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
            if (i + 1) % 15 == 0:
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
    print("\n✗ All final attempts failed.")
    print("\n" + "=" * 70)
    print("SUMMARY:")
    print("=" * 70)
    print("We've tried:")
    print("  - All decoded strings from spreadsheet")
    print("  - All B47-B48-B49 variations")
    print("  - All Notes combinations")
    print("  - All Reference number variations")
    print("  - Google Drive file IDs")
    print("  - Form link IDs")
    print("  - Simple passwords")
    print("  - Hidden-related passwords")
    print("\nThe password is likely in a HIDDEN CELL that we cannot see")
    print("in the CSV/TSV export.")
    print("\nPlease check the spreadsheet in your browser for hidden cells")
    print("(especially in Row 1, Column H or beyond, or hidden rows).")
    print("=" * 70)

print("\n" + "=" * 70)




