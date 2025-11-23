#!/usr/bin/env python3
"""
Comprehensive password attempts - all variations
"""

import zipfile
import os

zip_path = "Forest Road Incident – DO NOT OPEN.zip"
extract_path = "Forest_Road_Incident_Extracted_Final"

print("=" * 70)
print("COMPREHENSIVE PASSWORD ATTEMPTS")
print("=" * 70)

# Decoded strings from suspicious rows
row37_decoded = "09f3jreoifjlsdfalq23f"
row40_decoded = "ojdfs83f83flfwqdfafs"

# Hex strings themselves
row37_hex = "303966336A72656F69666A6C736466616C71323366"
row40_hex = "6F6A6466733833663833666C6677716466616673"

candidates = [
    # Reversed decoded strings
    row37_decoded[::-1],  # f32qlafds...
    row40_decoded[::-1],  # sfafdq...
    
    # Hex strings as-is (uppercase/lowercase)
    row37_hex,
    row37_hex.lower(),
    row40_hex,
    row40_hex.lower(),
    
    # Observer variations
    "Observer",
    "OBSERVER",
    "observer",
    "TheObserver",
    "THEOBSERVER",
    "IamTheObserver",
    "YouAreTheObserver",
    "HiddenObserver",
    "HIDDENOBSERVER",
    
    # Reference number variations
    "H1D-D17-D29-D38-D3NO",
    "H1DD17D29D38D3NO",
    "H1D-D17-D29-D38-D3NL",
    "H1DD17D29D38D3NL",
    "H1D-D17-D29-D38-D3N_",
    "H1DD17D29D38D3N_",
    
    # Row 37 & 40 names
    "Chloe R. White",
    "ChloeWhite",
    "chloewhite",
    "Lily G. Evans",
    "LilyEvans",
    "lilyevans",
    "ChloeLily",
    "WhiteEvans",
    
    # Row 37 & 40 notes
    "GPS lost signal",
    "GPSlostsignal",
    "gpslostsignal",
    "Empty trail",
    "Emptytrail",
    "emptytrail",
    "GPSlostEmpty",
    
    # Combined suspicious rows
    row37_decoded + row40_decoded,
    row40_decoded + row37_decoded,
    row37_hex + row40_hex,
    row40_hex + row37_hex,
    
    # Row 15 & 19 decoded
    "facebook.com.com.com",
    "facebook",
    "youtube.com",
    "youtube",
    "https://youtube.com/",
    
    # Camera-related (Row 29 has "Camera" note)
    "Camera",
    "CAMERA",
    "camera",
    "CameraFrame08",
    "camera_frame_08",
    "Frame08",
    "frame08",
    
    # Forest-related
    "Forest",
    "FOREST",
    "forest",
    "NorthernForest",
    "Northern Forest",
    "BeardenRidge",
    "Bearden Ridge",
    "ForestRoad",
    "Forest Road",
    "ForestRoadIncident",
    
    # Spreadsheet title variations
    "Northern Forest Disappearances",
    "NorthernForestDisappearances",
    "NorthernForestDisappearances2024",
    "Disappearances2024",
    
    # Hidden/Secret related
    "Hidden",
    "HIDDEN",
    "hidden",
    "Secret",
    "SECRET",
    "secret",
    "HiddenCell",
    "HiddenRow",
    "HiddenColumn",
    
    # Check Camera Recovery (from D17, D29, D38 notes)
    "CheckCameraRecovery",
    "checkcamerarecovery",
    "Check Camera Recovery",
    "CheckCamera",
    "CameraRecovery",
    
    # Row 3 Notes
    "Leftcampsiteearly",
    "Left campsite early",
    "leftcampsiteearly",
    
    # Combinations
    "CheckCameraRecovery" + row37_decoded,
    "CheckCameraRecovery" + row40_decoded,
    "Observer" + row37_decoded,
    "Observer" + row40_decoded,
    
    # Try the actual hex decoded as UTF-8 (might be wrong encoding)
    # But we already know row37_decoded and row40_decoded are correct
    
    # Try removing last character (checksum?)
    row37_decoded[:-1],
    row40_decoded[:-1],
    
    # Try first N characters
    row37_decoded[:10],
    row37_decoded[:15],
    row40_decoded[:10],
    row40_decoded[:15],
]

print(f"Testing {len(candidates)} password variations...")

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
            if (i + 1) % 20 == 0:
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
    print("\n✗ All variations failed.")
    print("\nTrying one more thing: Checking if password is in the image filename...")
    
    # Try filename decoding variations
    filename_candidates = [
        "u8x31u98x11xx12",
        "u8x31u98x11xx12.png",
        "8x31x98x11xx12",
        "831981112",
    ]
    
    for pwd in filename_candidates:
        try:
            pwd_bytes = str(pwd).encode('utf-8')
            zip_ref.extractall(extract_path, pwd=pwd_bytes)
            print(f"\n✓✓✓ SUCCESS! PASSWORD FOUND: '{pwd}'")
            found = True
            break
        except:
            pass

print("\n" + "=" * 70)




