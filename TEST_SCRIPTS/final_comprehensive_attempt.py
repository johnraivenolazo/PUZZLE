#!/usr/bin/env python3
"""
Try all possible combinations and check Camera Recovery sheet more carefully
The pattern H1D1D9D2F3D might be the key
"""

import zipfile
import os
import openpyxl
from openpyxl import load_workbook

print("=" * 70)
print("FINAL COMPREHENSIVE PASSWORD ATTEMPT")
print("=" * 70)

# Load the XLSX to check Camera Recovery sheet again
wb = load_workbook("Northern Forest Disappearances - 2024.xlsx", data_only=True)
ws_camera = wb["Camera Recovery"]

print("\nCamera Recovery sheet entries:")
camera_entries = []
for row_idx in range(2, ws_camera.max_row + 1):
    entry_cell = ws_camera.cell(row=row_idx, column=2)
    if entry_cell.value:
        entry = str(entry_cell.value)
        camera_entries.append(entry)
        print(f"  Row {row_idx}: {entry[:60]}...")

wb.close()

# Build comprehensive password list
candidates = [
    # Spreadsheet ID
    "1osKKmlCMDmtANJw8_CQ0dCx_eeE3m4vXy37UsKhWtUw",
    "1osKKmlCMDmtANJw8_CQ0dCx_eeE3m4vXy37UsKhWtUw".lower(),
    
    # Reference number variations
    "H1D-D17-D29-D38-D3N_",
    "H1DD17D29D38D3N_",
    "H1D-D17-D29-D38-D3NO",
    "H1D-D17-D29-D38-D3NL",
    
    # Pattern from Camera Recovery
    "H1D1D9D2F3D",
    "h1d1d9d2f3d",
    
    # Camera Recovery entries (readable ones)
    "WHERE THE ROAD LEADS",
    "WhereTheRoadLeads",
    "wheretheroadleads",
    "Log recovery complete",
    "Logrecoverycomplete",
    
    # Combinations
    "H1D-D17-D29-D38-D3N_1osKKmlCMDmtANJw8_CQ0dCx_eeE3m4vXy37UsKhWtUw",
    "1osKKmlCMDmtANJw8_CQ0dCx_eeE3m4vXy37UsKhWtUwH1D-D17-D29-D38-D3N_",
    "H1D1D9D2F3D1osKKmlCMDmtANJw8_CQ0dCx_eeE3m4vXy37UsKhWtUw",
    
    # Submission instruction
    "SEND YOUR FULL REAL NAME",
    "SENDYOURFULLREALNAME",
    
    # Name format
    "OLAZO, JOHN RAIVEN",
    "OLAZO,JOHNRAIVEN",
]

print(f"\n\nTesting {len(candidates)} final password candidates...")

zip_path = "Forest Road Incident – DO NOT OPEN.zip"
extract_path = "Forest_Road_Incident_Extracted_Final"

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
            print(f"  ✗ {pwd[:50]}...")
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
    print("\n✗ None of these worked.")
    print("\nWe've tried over 600 passwords now!")
    print("The password must be:")
    print("1. Something very specific we haven't thought of")
    print("2. In a cell comment or note we can't access")
    print("3. Related to the actual submission process")
    print("\nPlease double-check:")
    print("- What exact text appears when you click the underscore?")
    print("- Is there any instruction text in the confirmation page we missed?")
    print("- Did you receive any email with instructions?")

print("\n" + "=" * 70)




