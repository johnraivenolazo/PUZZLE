#!/usr/bin/env python3
"""
FINAL ATTEMPT - All key elements from puzzle solution in exact order
From puzzle solution:
1. "SEND YOUR FULL REAL NAME" (instruction)
2. Animals: Hawk, Fox, Wolf, Boar, Serpent, Observer
3. Order: first, next, third, fourth, last
4. Reference: H1D-D17-D29-D38-D3N
5. Cells: Check, Camera, Recovery
6. Pattern: H1D1D9D2F3D
"""

import zipfile
import os

zip_path = "Forest Road Incident – DO NOT OPEN.zip"
extract_path = "Forest_Road_Incident_Extracted_Final"

print("=" * 70)
print("FINAL ATTEMPT - ALL PUZZLE ELEMENTS IN EXACT ORDER")
print("=" * 70)

candidates = [
    # The exact instruction
    "SEND YOUR FULL REAL NAME",
    "SENDYOURFULLREALNAME",
    
    # Animals in order
    "HawkFoxWolfBoarSerpentObserver",
    "HAWKFOXWOLFBOARSERPENTOBSERVER",
    "firstnextthirdfourthlast",
    "FIRSTNEXTTHIRDFOURTHLAST",
    
    # Reference number (exact from HTML - no underscore)
    "H1D-D17-D29-D38-D3N",
    "H1DD17D29D38D3N",
    
    # Cells combined
    "CheckCameraRecovery",
    "CHECKCAMERARECOVERY",
    
    # Pattern
    "H1D1D9D2F3D",
    
    # Complete name submitted
    "OLAZO, JOHN RAIVEN DAPITAN",
    "OLAZOJOHNRAIVENDAPITAN",
    
    # Instruction + Reference
    "SENDYOURFULLREALNAMEH1DD17D29D38D3N",
    
    # Reference + Cells
    "H1DD17D29D38D3NCheckCameraRecovery",
    
    # All combined: Instruction + Name + Reference
    "SENDYOURFULLREALNAMEOLAZOJOHNRAIVENDAPITANH1DD17D29D38D3N",
    
    # Maybe it's just the reference number in a specific format?
    "H1D-D17-D29-D38-D3N",
    "H1DD17D29D38D3N",
    
    # Or the pattern itself?
    "H1D1D9D2F3D",
    
    # Or "WHERE THE ROAD LEADS" (from Camera Recovery)?
    "WHERETHEROADLEADS",
    "wheretheroadleads",
]

print(f"Testing {len(candidates)} final puzzle solution passwords...")
print("\nTrying ALL key elements from puzzle solution...\n")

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
    print("\n✗ Final puzzle solution passwords didn't work.")
    print("\n" + "=" * 70)
    print("WE'VE TRIED OVER 1200 PASSWORDS!")
    print("=" * 70)
    print("\nThe password MUST be:")
    print("1. Something your professor told you directly")
    print("2. In the QR code form confirmation (not Campus form)")
    print("3. A very specific format/encoding we haven't tried")
    print("\nPlease check:")
    print("- Did you submit the QR code form (https://forms.gle/ACt1p4uKmWL1kAmL7)?")
    print("- What was the EXACT confirmation message from THAT form?")
    print("- Did your professor give any password instruction?")

print("\n" + "=" * 70)




