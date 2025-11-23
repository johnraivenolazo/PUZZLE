#!/usr/bin/env python3
"""
Analyze what should be submitted based on sir's instruction:
"malalaman nila na nasolve na pag nakita nila yung instructions kung pano ipapasa"

This means: "they'll know it's solved when they see the instructions on how to submit it"

So the submission instruction is: "SEND YOUR FULL REAL NAME"

Maybe the password is:
1. What you actually submit (your name)
2. The submission format
3. The reference number you get after submitting
4. A combination of these
"""

import zipfile
import os

print("=" * 70)
print("ANALYZING WHAT TO SUBMIT BASED ON SIR'S INSTRUCTION")
print("=" * 70)

print("\nSir's Instruction:")
print('  "malalaman nila na nasolve na pag nakita nila yung instructions kung pano ipapasa"')
print("  Translation: 'they'll know it's solved when they see the instructions on how to submit it'")
print("\nHidden Message Found:")
print('  "SEND YOUR FULL REAL NAME"')
print("\nSo the submission instruction IS: Send your full real name")
print("\nWhat you submitted:")
print("  Name: JOHN RAIVEN OLAZO")
print("  Format: OLAZO, JOHN RAIVEN (from Campus form)")
print("\nReference Number from Confirmation:")
print("  H1D-D17-D29-D38-D3N_")
print("\n" + "=" * 70)
print("TRYING PASSWORDS BASED ON SUBMISSION")
print("=" * 70)

# What you actually submitted
your_name = "JOHN RAIVEN OLAZO"
your_name_formatted = "OLAZO, JOHN RAIVEN"
your_name_no_space = "JOHNRAIVENOLAZO"
your_name_lower = "john raiven olazo"

# Submission instruction
submission_instruction = "SEND YOUR FULL REAL NAME"
submission_instruction_no_space = "SENDYOURFULLREALNAME"

# Reference number
ref = "H1D-D17-D29-D38-D3N_"
ref_no_dash = "H1DD17D29D38D3N_"

candidates = [
    # What you submitted (your name)
    your_name,
    your_name_formatted,
    your_name_no_space,
    your_name_lower,
    your_name.upper(),
    your_name_formatted.lower(),
    
    # Submission instruction
    submission_instruction,
    submission_instruction_no_space,
    submission_instruction.lower(),
    
    # Reference number (what you got after submitting)
    ref,
    ref_no_dash,
    ref.lower(),
    ref_no_dash.lower(),
    
    # Combination: Your submission + Reference
    your_name_formatted + ref,
    your_name_no_space + ref_no_dash,
    your_name_formatted.lower() + ref.lower(),
    
    # Combination: Instruction + Your name
    submission_instruction_no_space + your_name_no_space,
    submission_instruction_no_space + your_name_formatted.replace(", ", "").replace(" ", ""),
    
    # Combination: Instruction + Reference
    submission_instruction_no_space + ref_no_dash,
    submission_instruction_no_space + ref,
    
    # Maybe the password is what you SUBMIT (your name) + what you GET (reference)
    your_name_formatted + "_" + ref,
    your_name_no_space + "_" + ref_no_dash,
    
    # Or maybe it's the submission format itself?
    "LASTNAME, FIRSTNAME",
    "LASTNAME,FIRSTNAME",
    "lastname, firstname",
    
    # Or the complete submission process?
    submission_instruction_no_space + your_name_formatted + ref_no_dash,
]

print(f"Testing {len(candidates)} submission-based passwords...")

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
    print("\n✗ Submission-based passwords didn't work.")
    print("\nBased on the instruction analysis:")
    print("1. You should SUBMIT: Your full real name (JOHN RAIVEN OLAZO)")
    print("2. You SUBMIT via: The QR code form (https://forms.gle/ACt1p4uKmWL1kAmL7)")
    print("3. After submitting, you GET: Reference number (H1D-D17-D29-D38-D3N_)")
    print("4. The reference number leads to: Spreadsheet → Drive → ZIP file")
    print("\nMaybe the password is:")
    print("- What you see AFTER submitting the QR code form (not Campus form)")
    print("- Something in the QR code form confirmation")
    print("- A specific format of your submission")

print("\n" + "=" * 70)




