#!/usr/bin/env python3
"""
Try passwords based on corrected animal list:
Hawk, Fox, Wolf, Boar, Serpent, Observer
And their order from the poem
"""

import zipfile
import os

zip_path = "Forest Road Incident – DO NOT OPEN.zip"
extract_path = "Forest_Road_Incident_Extracted_Final"

print("=" * 70)
print("TRYING CORRECTED ANIMAL LIST PASSWORDS")
print("=" * 70)

candidates = [
    # Corrected animals (Boar not Bear, Serpent not Eagle)
    "HawkFoxWolfBoarSerpent",
    "HAWKFOXWOLFBOARSERPENT",
    "hawkfoxwolfboarserpent",
    "HawkFoxWolfBoarSerpentObserver",
    "HAWKFOXWOLFBOARSERPENTOBSERVER",
    
    # Animal order from poem
    "HawkFirstFoxNextWolfThirdBoarFourthSerpentLast",
    "HAWKFIRSTFOXNEXTWOLFTHIRDBOARFOURTHSERPENTLAST",
    "HawkFirstFoxNextWolfThirdBoarFourthSerpentLastObserver",
    
    # Just the order numbers
    "FirstNextThirdFourthLast",
    "FIRSTNEXTTHIRDFOURTHLAST",
    "firstnextthirdfourthlast",
    
    # Individual animals
    "Boar",
    "BOAR",
    "boar",
    "Serpent",
    "SERPENT",
    "serpent",
    "Observer",
    "OBSERVER",
    "observer",
    
    # Combination with reference number
    "HawkFoxWolfBoarSerpentObserverH1D-D17-D29-D38-D3N_",
    "HAWKFOXWOLFBOARSERPENTOBSERVERH1DD17D29D38D3N_",
    
    # Combination with hidden message
    "SENDYOURFULLREALNAMEHawkFoxWolfBoarSerpentObserver",
    "SENDYOURFULLREALNAMEHAWKFOXWOLFBOARSERPENTOBSERVER",
    
    # Maybe the password is the animal sequence itself?
    "HawkFoxWolfBoarSerpentObserver",
    "HAWKFOXWOLFBOARSERPENTOBSERVER",
    "hawkfoxwolfboarserpentobserver",
    
    # With order
    "Hawk1Fox2Wolf3Boar4Serpent5Observer6",
    "HAWK1FOX2WOLF3BOAR4SERPENT5OBSERVER6",
    
    # Poem phrases
    "perched high above",
    "grinning with false love",
    "circling the weak",
    "dreaming what we seek",
    "wings broken bleak",
    "speak the words they left behind",
    "remain lost forever in their design",
    
    # Combined poem phrase
    "speakthewordstheyleftbehind",
    "SPEAKTHEWORDSTHEYLEFTBEHIND",
    "remainlostforeverintheirdesign",
    "REMAINLOSTFOREVERINTHEIRDESIGN",
]

print(f"Testing {len(candidates)} corrected animal passwords...")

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
    print("\n✗ Corrected animal passwords didn't work.")
    print("\nLet me try the image filename decoding again...")

print("\n" + "=" * 70)




