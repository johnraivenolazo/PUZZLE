#!/usr/bin/env python3
"""
Try the spreadsheet ID as password
The underscore links to: https://docs.google.com/spreadsheets/d/1osKKmlCMDmtANJw8_CQ0dCx_eeE3m4vXy37UsKhWtUw/edit
So the spreadsheet ID is: 1osKKmlCMDmtANJw8_CQ0dCx_eeE3m4vXy37UsKhWtUw
"""

import zipfile
import os

zip_path = "Forest Road Incident – DO NOT OPEN.zip"
extract_path = "Forest_Road_Incident_Extracted_Final"

print("=" * 70)
print("TRYING SPREADSHEET ID AS PASSWORD")
print("=" * 70)

# Spreadsheet ID from the underscore link
spreadsheet_id = "1osKKmlCMDmtANJw8_CQ0dCx_eeE3m4vXy37UsKhWtUw"

candidates = [
    # Full spreadsheet ID
    spreadsheet_id,
    spreadsheet_id.lower(),
    spreadsheet_id.upper(),
    
    # Without underscores
    spreadsheet_id.replace("_", ""),
    spreadsheet_id.replace("_", "").lower(),
    
    # Parts of spreadsheet ID
    spreadsheet_id[:30],
    spreadsheet_id[:25],
    spreadsheet_id[:20],
    spreadsheet_id[-30:],
    spreadsheet_id[-25:],
    spreadsheet_id[-20:],
    
    # With reference number
    spreadsheet_id + "H1D-D17-D29-D38-D3N_",
    "H1D-D17-D29-D38-D3N_" + spreadsheet_id,
    spreadsheet_id + "H1D-D17-D29-D38-D3NO",
    spreadsheet_id + "H1D-D17-D29-D38-D3NL",
    
    # Without dashes in reference
    spreadsheet_id + "H1DD17D29D38D3N_",
    spreadsheet_id + "H1DD17D29D38D3NO",
    spreadsheet_id + "H1DD17D29D38D3NL",
    
    # Combination with name
    spreadsheet_id + "OLAZO,JOHNRAIVEN",
    "OLAZO,JOHNRAIVEN" + spreadsheet_id,
]

print(f"Testing {len(candidates)} spreadsheet ID password variations...")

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
    print("\n✗ Spreadsheet ID didn't work.")
    print("\nMaybe the password is a combination we haven't tried yet,")
    print("or maybe it's in a specific cell that the reference number points to?")

print("\n" + "=" * 70)




