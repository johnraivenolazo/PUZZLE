#!/usr/bin/env python3
"""
From FINAL_PUZZLE_ANALYSIS.md:
- D17 = "Check"
- D29 = "Camera"  
- D38 = "Recovery"

Combined: "CheckCameraRecovery" or "Check Camera Recovery"
This might be the password!
"""

import zipfile
import os

zip_path = "Forest Road Incident – DO NOT OPEN.zip"
extract_path = "Forest_Road_Incident_Extracted_Final"

print("=" * 70)
print("TRYING CHECK + CAMERA + RECOVERY COMBINATION!")
print("=" * 70)

# From spreadsheet cells D17, D29, D38
check = "Check"
camera = "Camera"
recovery = "Recovery"

candidates = [
    # Combined as one word
    check + camera + recovery,
    check + camera + recovery,
    (check + camera + recovery).lower(),
    (check + camera + recovery).upper(),
    
    # With spaces
    check + " " + camera + " " + recovery,
    (check + " " + camera + " " + recovery).lower(),
    (check + " " + camera + " " + recovery).upper(),
    
    # With dashes
    check + "-" + camera + "-" + recovery,
    (check + "-" + camera + "-" + recovery).lower(),
    
    # With underscores
    check + "_" + camera + "_" + recovery,
    (check + "_" + camera + "_" + recovery).lower(),
    
    # Just "Camera Recovery" (from Camera Recovery sheet)
    camera + " " + recovery,
    camera + recovery,
    (camera + recovery).lower(),
    (camera + recovery).upper(),
    
    # With reference number
    check + camera + recovery + "H1D-D17-D29-D38-D3N",
    check + camera + recovery + "H1DD17D29D38D3N",
    
    # Maybe it's the sheet name?
    "Camera Recovery",
    "CameraRecovery",
    "camerarecovery",
    "CAMERA RECOVERY",
]

print(f"Testing {len(candidates)} Check-Camera-Recovery passwords...")
print("\nKey insight: D17='Check', D29='Camera', D38='Recovery'")
print("Combined = CheckCameraRecovery!\n")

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
            if file.endswith(('.txt', '.md', '.doc', '.docx', '.pdf')):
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
    print("\n✗ Check-Camera-Recovery passwords didn't work.")
    print("\nBut this is a key clue from the puzzle solution!")
    print("The cells D17, D29, D38 contain: Check, Camera, Recovery")
    print("Maybe the password is related to this pattern?")

print("\n" + "=" * 70)




