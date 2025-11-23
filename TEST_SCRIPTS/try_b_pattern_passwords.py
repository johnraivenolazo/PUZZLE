#!/usr/bin/env python3
"""
Try passwords based on B47-B48-B49 pattern and their Notes
"""

import zipfile
import os

zip_path = "Forest Road Incident – DO NOT OPEN.zip"
extract_path = "Forest_Road_Incident_Extracted_Final"

print("=" * 70)
print("TRYING B47-B48-B49 PATTERN PASSWORDS")
print("=" * 70)

# B47 = Row 17, Notes: "Check"
# B48 = Row 29, Notes: "Camera"  
# B49 = Row 38, Notes: "Recovery"

candidates = [
    # B47-B48-B49 combinations
    "B47B48B49",
    "B47-B48-B49",
    "B47B48B49Camera",
    "B47B48B49CheckCameraRecovery",
    
    # Notes from B rows
    "CheckCameraRecovery",
    "checkcamerarecovery",
    "Check Camera Recovery",
    "CHECKCAMERARECOVERY",
    
    # Individual B codes
    "B47",
    "B48",
    "B49",
    "B47Check",
    "B48Camera",
    "B49Recovery",
    
    # Row 3 (D3N) - Reference No decoded?
    "7C2D1F9E0B8A3C5D6E1F4B7C2A0D8E3F",
    "7c2d1f9e0b8a3c5d6e1f4b7c2a0d8e3f",
    
    # Row 3 Notes
    "Leftcampsiteearly",
    "Left campsite early",
    "leftcampsiteearly",
    
    # Row 3 Name
    "Sarah T. Nguyen",
    "SarahNguyen",
    "sarahnguyen",
    
    # Combinations with B codes
    "B47Check",
    "B48Camera",
    "B49Recovery",
    "CheckB47",
    "CameraB48",
    "RecoveryB49",
    
    # Reference number pattern
    "H1D-D17-D29-D38-D3NO",
    "H1DD17D29D38D3NO",
    "H1D-D17-D29-D38-D3NL",
    "H1DD17D29D38D3NL",
    
    # Row numbers
    "172938",
    "17-29-38",
    "Row17Row29Row38",
    
    # Camera frame 08 (from error message)
    "CameraFrame08",
    "camera_frame_08",
    "Camera08",
    "Frame08",
    "B48Camera08",
    "CameraB48Frame08",
    
    # Try decoded hex from Row 29 (B48)
    "QbiAuU9cskqG",  # Decoded from Row 29 hex
    "QbiAuU9cskqG".lower(),
    
    # Try Row 3 Reference No as password (maybe it decodes to something)
    # Already tried the hex itself above
    
    # Try the suspicious decoded strings again
    "09f3jreoifjlsdfalq23f",
    "ojdfs83f83flfwqdfafs",
    
    # B47 + B48 + B49 names
    "AveryAlexZoe",
    "AveryAlexZoePriceCarterRamirez",
    "PriceCarterRamirez",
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
    print("\n✗ All B-pattern passwords failed.")
    print("\nTrying one more thing: Decoding Row 3 Reference No...")
    
    # Try to decode Row 3 Reference No
    row3_ref = "7C2D1F9E0B8A3C5D6E1F4B7C2A0D8E3F"
    try:
        import binascii
        decoded = binascii.unhexlify(row3_ref).decode('utf-8', errors='ignore')
        print(f"Row 3 Ref decoded: {decoded}")
        
        # Try as password
        try:
            pwd_bytes = decoded.encode('utf-8')
            zip_ref.extractall(extract_path, pwd=pwd_bytes)
            print(f"\n✓✓✓ SUCCESS! PASSWORD FOUND: '{decoded}'")
            found = True
        except:
            print(f"  ✗ Not the password")
    except Exception as e:
        print(f"  Could not decode: {e}")

print("\n" + "=" * 70)




