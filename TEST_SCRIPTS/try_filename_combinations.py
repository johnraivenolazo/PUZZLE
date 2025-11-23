#!/usr/bin/env python3
"""
Try passwords based on filename decoding and combinations with animals/reference
Filename: u8x31u98x11xx12.png
We decoded: HETKL, AEUSL, TOTHG, KFOAA (from different methods)
"""

import zipfile
import os

zip_path = "Forest Road Incident – DO NOT OPEN.zip"
extract_path = "Forest_Road_Incident_Extracted_Final"

print("=" * 70)
print("TRYING FILENAME DECODING + ANIMALS + REFERENCE COMBINATIONS")
print("=" * 70)

# Filename decoding results we got before
filename_decoded = [
    "HETKL",
    "AEUSL", 
    "TOTHG",
    "KFOAA",
    "u8x31u98x11xx12",
]

# Animals
animals = "HawkFoxWolfBoarSerpentObserver"
animals_upper = "HAWKFOXWOLFBOARSERPENTOBSERVER"

# Reference number
ref = "H1D-D17-D29-D38-D3N_"
ref_no_dash = "H1DD17D29D38D3N_"

candidates = [
    # Filename decoded variations
    "HETKL",
    "hetkl",
    "HETKL",
    "AEUSL",
    "TOTHG",
    "KFOAA",
    "u8x31u98x11xx12",
    
    # Filename + Animals
    "HETKLHawkFoxWolfBoarSerpentObserver",
    "HETKLHAWKFOXWOLFBOARSERPENTOBSERVER",
    "u8x31u98x11xx12HawkFoxWolfBoarSerpentObserver",
    
    # Filename + Reference
    "HETKLH1D-D17-D29-D38-D3N_",
    "HETKLH1DD17D29D38D3N_",
    "u8x31u98x11xx12H1D-D17-D29-D38-D3N_",
    
    # Filename + Animals + Reference
    "HETKLHawkFoxWolfBoarSerpentObserverH1D-D17-D29-D38-D3N_",
    "u8x31u98x11xx12HAWKFOXWOLFBOARSERPENTOBSERVERH1DD17D29D38D3N_",
    
    # Maybe the password is extracting letters from animals based on filename numbers?
    # u8x31u98x11xx12 -> extract positions?
    # u=21st letter, 8=H, x=24th, 3=C, 1=A, etc.
    # This is getting complex, let me try simpler combinations first
    
    # QR code form ID
    "ACt1p4uKmWL1kAmL7",
    "ACt1p4uKmWL1kAmL7".lower(),
    
    # Form ID + Animals
    "ACt1p4uKmWL1kAmL7HawkFoxWolfBoarSerpentObserver",
    
    # Form ID + Reference
    "ACt1p4uKmWL1kAmL7H1D-D17-D29-D38-D3N_",
    
    # All combined
    "ACt1p4uKmWL1kAmL7HawkFoxWolfBoarSerpentObserverH1D-D17-D29-D38-D3N_",
]

print(f"Testing {len(candidates)} filename/animal/reference combinations...")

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
    print("\n✗ Filename combinations didn't work.")
    print("\nWe've tried over 700 passwords now!")
    print("The password must be something very specific.")
    print("\nMaybe it's:")
    print("1. A specific combination we haven't thought of")
    print("2. Related to how you actually submit the puzzle")
    print("3. In the QR code form confirmation (not the Campus form)")

print("\n" + "=" * 70)




