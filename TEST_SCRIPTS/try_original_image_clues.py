#!/usr/bin/env python3
"""
Try passwords based on the original puzzle image:
- Animals: Hawk, Fox, Wolf, Boar, Serpent, Observer
- Poem order: first, next, third, fourth, last
- Hidden message: SEND YOUR FULL REAL NAME
- QR code led to form
"""

import zipfile
import os

zip_path = "Forest Road Incident – DO NOT OPEN.zip"
extract_path = "Forest_Road_Incident_Extracted_Final"

print("=" * 70)
print("TRYING PASSWORDS FROM ORIGINAL PUZZLE IMAGE")
print("=" * 70)

candidates = [
    # Animals
    "Hawk",
    "HAWK",
    "hawk",
    "Fox",
    "FOX",
    "fox",
    "Wolf",
    "WOLF",
    "wolf",
    "Boar",
    "BOAR",
    "boar",
    "Serpent",
    "SERPENT",
    "serpent",
    "Observer",
    "OBSERVER",
    "observer",
    
    # Animal order
    "HawkFoxWolfBoarSerpent",
    "HAWKFOXWOLFBOARSERPENT",
    "hawkfoxwolfboarserpent",
    "HawkFoxWolfBoarSerpentObserver",
    "HAWKFOXWOLFBOARSERPENTOBSERVER",
    
    # Order words from poem
    "firstnextthirdfourthlast",
    "FIRSTNEXTTHIRDFOURTHLAST",
    "FirstNextThirdFourthLast",
    
    # Poem key phrases
    "perched high above",
    "grinning with false love",
    "circling the weak",
    "dreaming what we seek",
    "wings broken bleak",
    "speak the words they left behind",
    "remain lost forever in their design",
    
    # Combined: Animals + Order
    "HawkFirstFoxNextWolfThirdBoarFourthSerpentLast",
    "HAWKFIRSTFOXNEXTWOLFTHIRDBOARFOURTHSERPENTLAST",
    
    # Hidden message variations
    "SEND YOUR FULL REAL NAME",
    "SENDYOURFULLREALNAME",
    "sendyourfullrealname",
    
    # Image filename
    "u8x31u98x11xx12",
    "u8x31u98x11xx12.png",
    
    # Combination: Hidden message + Animals
    "SENDYOURFULLREALNAMEHawkFoxWolfBoarSerpent",
    "SENDYOURFULLREALNAMEHAWKFOXWOLFBOARSERPENT",
    
    # Combination: Reference + Animals
    "H1D-D17-D29-D38-D3N_HawkFoxWolfBoarSerpent",
    "H1DD17D29D38D3N_HAWKFOXWOLFBOARSERPENT",
    
    # Maybe the password is the animal sequence itself?
    "HawkFoxWolfBoarSerpentObserver",
    "HAWKFOXWOLFBOARSERPENTOBSERVER",
]

print(f"Testing {len(candidates)} animal/poem-based passwords...")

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
            if (i + 1) % 10 == 0:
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
    print("\n✗ Animal/poem passwords didn't work.")
    print("\nLet me try combinations with the reference number...")

print("\n" + "=" * 70)




