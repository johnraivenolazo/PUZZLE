#!/usr/bin/env python3
"""
Try the original Google Drive file ID as password
The instruction mentions: https://drive.google.com/file/d/1_T0OUKoPKawyzW6deDiVKDr5prK1ORQH/view
"""

import zipfile
import os

zip_path = "Forest Road Incident – DO NOT OPEN.zip"
extract_path = "Forest_Road_Incident_Extracted_Final"

print("=" * 70)
print("TRYING ORIGINAL GOOGLE DRIVE FILE ID AS PASSWORD")
print("=" * 70)

# Original Google Drive file ID from instruction
file_id = "1_T0OUKoPKawyzW6deDiVKDr5prK1ORQH"

candidates = [
    # Full file ID
    file_id,
    file_id.lower(),
    file_id.upper(),
    
    # Without underscore
    file_id.replace("_", ""),
    file_id.replace("_", "").lower(),
    
    # Parts of file ID
    file_id[:20],
    file_id[20:],
    file_id[-20:],
    
    # With reference number
    file_id + "H1D-D17-D29-D38-D3N_",
    "H1D-D17-D29-D38-D3N_" + file_id,
]

print(f"Testing {len(candidates)} Google Drive file ID passwords...")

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
            print(f"  ✗ {pwd}")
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
    print("\n✗ Google Drive file ID didn't work.")
    print("\nPlease check what the underscore links to in the spreadsheet!")

print("\n" + "=" * 70)




