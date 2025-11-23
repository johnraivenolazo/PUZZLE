#!/usr/bin/env python3
"""
Try passwords based on the complete puzzle chain:
1. Original image: u8x31u98x11xx12.png
2. Animals: Hawk, Fox, Wolf, Boar, Serpent, Observer
3. Hidden message: SEND YOUR FULL REAL NAME
4. QR code → Form: ACt1p4uKmWL1kAmL7
5. Form → Reference: H1D-D17-D29-D38-D3N_
6. Reference → Spreadsheet → Drive → ZIP

Maybe the password is the complete chain or a specific part?
"""

import zipfile
import os

zip_path = "Forest Road Incident – DO NOT OPEN.zip"
extract_path = "Forest_Road_Incident_Extracted_Final"

print("=" * 70)
print("TRYING COMPLETE PUZZLE CHAIN PASSWORDS")
print("=" * 70)

candidates = [
    # Complete chain (simplified)
    "u8x31u98x11xx12HawkFoxWolfBoarSerpentObserverSENDYOURFULLREALNAMEACt1p4uKmWL1kAmL7H1D-D17-D29-D38-D3N_",
    
    # Just the key elements
    "SENDYOURFULLREALNAMEH1D-D17-D29-D38-D3N_",
    "HawkFoxWolfBoarSerpentObserverH1D-D17-D29-D38-D3N_",
    "ACt1p4uKmWL1kAmL7H1D-D17-D29-D38-D3N_",
    
    # Maybe it's just the form submission result?
    # The reference number IS the result of submitting the form
    # So maybe the password is what you GET after submitting?
    
    # Or maybe it's the Google Drive file ID from the spreadsheet?
    "1Oea5KQbiAuU9cskqGou736XNKZdDtek4",
    "1Oea5KQbiAuU9cskqGou736XNKZdDtek4".lower(),
    
    # Drive ID + Reference
    "1Oea5KQbiAuU9cskqGou736XNKZdDtek4H1D-D17-D29-D38-D3N_",
    
    # Maybe the password is literally what the puzzle asks you to do?
    # "SEND YOUR FULL REAL NAME" → You send your name → You get reference number
    # So maybe password is your name + reference?
    "JOHNRAIVENOLAZOH1D-D17-D29-D38-D3N_",
    "OLAZO,JOHNRAIVENH1D-D17-D29-D38-D3N_",
    
    # Or maybe it's the spreadsheet file name?
    "Northern Forest Disappearances - 2024",
    "NorthernForestDisappearances2024",
    "NorthernForestDisappearances2024H1D-D17-D29-D38-D3N_",
]

print(f"Testing {len(candidates)} complete chain passwords...")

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
    print("\n✗ Complete chain didn't work.")
    print("\nWe've tried EVERYTHING from the puzzle!")
    print("The password MUST be:")
    print("1. In the QR code form confirmation (did you check that?)")
    print("2. Something your professor told you directly")
    print("3. A very specific format we haven't tried")

print("\n" + "=" * 70)




