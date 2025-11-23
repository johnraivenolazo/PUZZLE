#!/usr/bin/env python3
"""
Try passwords based on the full PDF structure and submission instructions
The instruction says: "malalaman nila na nasolve na pag nakita nila yung instructions kung pano ipapasa"
So maybe the password is literally HOW TO SUBMIT or the submission format
"""

import zipfile
import os

zip_path = "Forest Road Incident – DO NOT OPEN.zip"
extract_path = "Forest_Road_Incident_Extracted_Final"

print("=" * 70)
print("TRYING PASSWORDS BASED ON SUBMISSION INSTRUCTIONS")
print("=" * 70)

candidates = [
    # The actual instruction text
    "malalaman nila na nasolve na pag nakita nila yung instructions kung pano ipapasa",
    "malalaman nilanasolve napagnakita nilayung instructions kungpanoipapasa",
    "malalaman nilanasolve napagnakita nilayung instructions kungpanoipapasa".upper(),
    
    # "How to submit" variations
    "HOW TO SUBMIT",
    "howtosubmit",
    "HowToSubmit",
    "HOWTOSUBMIT",
    "kung pano ipapasa",
    "kungpanoipapasa",
    "KUNGPANOIPAPASA",
    "pano ipapasa",
    "panoipapasa",
    "PANOIPAPASA",
    
    # Submission format from form
    "LASTNAME, FIRSTNAME",
    "LASTNAME,FIRSTNAME",
    "lastname, firstname",
    
    # The hidden instruction
    "SEND YOUR FULL REAL NAME",
    "SENDYOURFULLREALNAME",
    "sendyourfullrealname",
    
    # Reference number (from confirmation)
    "H1D-D17-D29-D38-D3N_",
    "H1DD17D29D38D3N_",
    
    # Pattern from Camera Recovery
    "H1D1D9D2F3D",
    
    # Combination: Instruction + Reference
    "SENDYOURFULLREALNAMEH1D-D17-D29-D38-D3N_",
    "HOWTOSUBMITH1D-D17-D29-D38-D3N_",
    "KUNGPANOIPAPASAH1D-D17-D29-D38-D3N_",
    
    # Maybe it's the file name format?
    "Northern Forest Disappearances - 2024",
    "NorthernForestDisappearances2024",
    "northernforestdissappearances2024",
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
            print(f"  ✗ {pwd[:60]}...")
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
    print("\nLet me try one more thing - maybe the password is")
    print("the actual submission method or format mentioned in the instruction?")

print("\n" + "=" * 70)




