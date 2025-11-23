#!/usr/bin/env python3
"""
Try passwords based on submission instructions
The instruction says: "malalaman nila na nasolve na pag nakita nila yung instructions kung pano ipapasa"
So the password might be the submission instructions themselves!
"""

import zipfile
import os

zip_path = "Forest Road Incident – DO NOT OPEN.zip"
extract_path = "Forest_Road_Incident_Extracted_Final"

print("=" * 70)
print("TRYING SUBMISSION INSTRUCTIONS AS PASSWORD")
print("=" * 70)

# Submission instructions we found:
# 1. "SEND YOUR FULL REAL NAME" (hidden message)
# 2. The reference number from confirmation
# 3. The form submission

candidates = [
    # The hidden instruction message
    "SEND YOUR FULL REAL NAME",
    "SENDYOURFULLREALNAME",
    "sendyourfullrealname",
    "SendYourFullRealName",
    "SEND YOUR FULL REAL NAME",
    
    # Submission related
    "SUBMIT",
    "submit",
    "Submit",
    "SUBMISSION",
    "submission",
    
    # Instructions
    "INSTRUCTIONS",
    "instructions",
    "HOW TO SUBMIT",
    "howtosubmit",
    "HowToSubmit",
    
    # The original instruction text
    "malalaman nila na nasolve na pag nakita nila yung instructions kung pano ipapasa",
    "malalaman nila na nasolve na pag nakita nila yung instructions kung pano ipapasa".replace(" ", ""),
    "malalaman nilanasolve napagnakita nilayung instructions kungpanoipapasa",
    
    # Reference number (from confirmation)
    "H1D-D17-D29-D38-D3N_",
    "H1DD17D29D38D3N_",
    
    # Combination: Instruction + Reference
    "SENDYOURFULLREALNAMEH1D-D17-D29-D38-D3N_",
    "SEND YOUR FULL REAL NAME H1D-D17-D29-D38-D3N_",
    
    # Original Google Drive file ID
    "1_T0OUKoPKawyzW6deDiVKDr5prK1ORQH",
    "1_T0OUKoPKawyzW6deDiVKDr5prK1ORQH".replace("_", ""),
    
    # Image filename
    "u8x31u98x11xx12",
    "u8x31u98x11xx12.png",
    
    # Group/team related (max of 5)
    "GROUP",
    "group",
    "MAX5",
    "max5",
    "GROUPOF5",
]

print(f"Testing {len(candidates)} submission instruction passwords...")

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
    print("\n✗ Submission instructions didn't work.")
    print("\nThe password might be:")
    print("1. What you see when you click the underscore in the confirmation page")
    print("2. A specific instruction from the spreadsheet cell the underscore points to")
    print("3. Something in the original Google Drive link")

print("\n" + "=" * 70)




