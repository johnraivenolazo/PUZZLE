#!/usr/bin/env python3
"""
From VERIFIED_SOLUTION.md:
- The solution "SEND YOUR FULL REAL NAME" is itself the instruction!
- "malalaman nila na nasolve na pag nakita nila yung instructions kung pano ipapasa"
- Maybe the password IS the instruction itself or variations!
"""

import zipfile
import os

zip_path = "Forest Road Incident – DO NOT OPEN.zip"
extract_path = "Forest_Road_Incident_Extracted_Final"

print("=" * 70)
print("TRYING THE INSTRUCTION ITSELF AS PASSWORD!")
print("=" * 70)

# The instruction from puzzle solution
instruction = "SEND YOUR FULL REAL NAME"
instruction_nospace = "SENDYOURFULLREALNAME"

# Your actual name submitted
name = "OLAZO, JOHN RAIVEN DAPITAN"
name_nospace = "OLAZOJOHNRAIVENDAPITAN"

candidates = [
    # The instruction itself (EXACT)
    instruction,
    instruction_nospace,
    instruction.lower(),
    instruction_nospace.lower(),
    instruction.upper(),
    
    # Instruction + Your Name
    instruction + " " + name,
    instruction_nospace + name_nospace,
    instruction + name,
    instruction_nospace + name_nospace,
    
    # Your Name + Instruction
    name + " " + instruction,
    name_nospace + instruction_nospace,
    
    # Maybe it's the instruction format?
    "SEND YOUR FULL REAL NAME",
    "SENDYOURFULLREALNAME",
    "send your full real name",
    "SEND YOUR FULL REAL NAME IN FORMAT LASTNAME, FIRSTNAME MIDDLENAME",
    "SENDYOURFULLREALNAMEINFORMATLASTNAME,FIRSTNAMEMIDDLENAME",
    
    # Or maybe it's what you DID (sent your name)?
    "SENT YOUR FULL REAL NAME",
    "SENTYOURFULLREALNAME",
    "SENT " + name,
    "SENT" + name_nospace,
    
    # Or the action itself?
    "SEND FULL REAL NAME",
    "SENDFULLREALNAME",
    "FULL REAL NAME",
    "FULLREALNAME",
    
    # Maybe it's the instruction + reference?
    instruction + " H1D-D17-D29-D38-D3N",
    instruction_nospace + "H1DD17D29D38D3N",
]

print(f"Testing {len(candidates)} instruction-based passwords...")
print("\nKey insight: The solution IS the instruction!")
print("Maybe the password IS the instruction itself?\n")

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
    print("\n✗ Instruction-based passwords didn't work.")
    print("\nLet me check if there are other clues in the solution files...")

print("\n" + "=" * 70)




