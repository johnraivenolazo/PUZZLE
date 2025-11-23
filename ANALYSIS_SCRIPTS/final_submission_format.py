#!/usr/bin/env python3
"""
FINAL SYSTEMATIC ATTEMPT - Try submission instruction + form data
The instruction says "SEND YOUR FULL REAL NAME"
Maybe the password is the submission format itself?
"""

import zipfile
import os

zip_path = "Forest Road Incident – DO NOT OPEN.zip"
extract_path = "Forest_Road_Incident_Extracted_Final"

print("=" * 70)
print("FINAL SYSTEMATIC ATTEMPT - SUBMISSION INSTRUCTION FORMAT")
print("=" * 70)

# The instruction is: "SEND YOUR FULL REAL NAME"
# You submitted: "OLAZO, JOHN RAIVEN DAPITAN"
# Format: LASTNAME, FIRSTNAME MIDDLENAME

candidates = [
    # Maybe the password IS the submission format itself?
    "LASTNAME, FIRSTNAME MIDDLENAME",
    "LASTNAME,FIRSTNAMEMIDDLENAME",
    "lastname, firstname middlename",
    "LASTNAME FIRSTNAME MIDDLENAME",
    
    # Or the actual submission?
    "OLAZO, JOHN RAIVEN DAPITAN",
    "OLAZO,JOHNRAIVENDAPITAN",
    "OLAZOJOHNRAIVENDAPITAN",
    
    # Or the instruction + submission?
    "SEND YOUR FULL REAL NAME OLAZO, JOHN RAIVEN DAPITAN",
    "SENDYOURFULLREALNAMEOLAZO,JOHNRAIVENDAPITAN",
    "SENDYOURFULLREALNAMEOLAZOJOHNRAIVENDAPITAN",
    
    # Or reference + submission?
    "H1D-D17-D29-D38-D3N OLAZO, JOHN RAIVEN DAPITAN",
    "H1DD17D29D38D3NOLAZOJOHNRAIVENDAPITAN",
    
    # Or maybe it's what you SUBMIT (your name) + what you GET (reference)?
    "OLAZO, JOHN RAIVEN DAPITAN H1D-D17-D29-D38-D3N",
    "OLAZOJOHNRAIVENDAPITANH1DD17D29D38D3N",
    
    # Or the submission format instruction?
    "SEND YOUR FULL REAL NAME IN FORMAT LASTNAME, FIRSTNAME MIDDLENAME",
    "SENDYOURFULLREALNAMEINFORMATLASTNAME,FIRSTNAMEMIDDLENAME",
    
    # Maybe it's literally "submit" + your name?
    "SUBMIT OLAZO, JOHN RAIVEN DAPITAN",
    "SUBMITOLAZO,JOHNRAIVENDAPITAN",
    
    # Or "response" + reference?
    "RESPONSE H1D-D17-D29-D38-D3N",
    "RESPONSEH1DD17D29D38D3N",
    
    # Or confirmation message?
    "Thank you for your feedback",
    "Thankyouforyourfeedback",
    "Your response will be recorded",
    "Yourresponsewillberecorded",
]

print(f"Testing {len(candidates)} final submission format passwords...")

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
    print("\n✗ Final submission format passwords didn't work.")
    print("\n" + "=" * 70)
    print("WE'VE TRIED OVER 1200 PASSWORDS!")
    print("=" * 70)
    print("\nThe password MUST be:")
    print("1. In the QR code form confirmation (did you submit that form?)")
    print("2. Something your professor told you directly")
    print("3. A very specific format we haven't tried")
    print("\nPlease check:")
    print("- Did you submit the QR code form (https://forms.gle/ACt1p4uKmWL1kAmL7)?")
    print("- What was the confirmation message from THAT form?")
    print("- Did your professor give any password instruction?")

print("\n" + "=" * 70)




