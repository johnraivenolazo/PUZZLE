#!/usr/bin/env python3
"""
Analyze Camera Recovery sheet and check H1D1D9D2F3D pattern across all sheets
"""

import openpyxl
from openpyxl import load_workbook
import zipfile
import os

print("=" * 70)
print("ANALYZING CAMERA RECOVERY SHEET AND PATTERN")
print("=" * 70)

wb = load_workbook("Northern Forest Disappearances - 2024.xlsx", data_only=True)

# Check Camera Recovery sheet (matches PDF Page 3)
ws_camera = wb["Camera Recovery"]

print("\n" + "=" * 70)
print("CAMERA RECOVERY SHEET (Matches PDF Page 3)")
print("=" * 70)

print(f"Max row: {ws_camera.max_row}")
print(f"Max column: {ws_camera.max_column}")

# Read all rows
print("\nAll entries:")
for row_idx in range(1, ws_camera.max_row + 1):
    time_cell = ws_camera.cell(row=row_idx, column=1)  # Column A (Time)
    entry_cell = ws_camera.cell(row=row_idx, column=2)   # Column B (Log Entry)
    
    time_val = time_cell.value
    entry_val = entry_cell.value
    
    if time_val or entry_val:
        print(f"\nRow {row_idx}:")
        print(f"  Time: {time_val}")
        print(f"  Log Entry: {entry_val}")

# Check pattern H1D1D9D2F3D
# Maybe it means: H1 (Header row 1), then D1, D9, D2, F3, D from different sheets?
print("\n" + "=" * 70)
print("CHECKING PATTERN H1D1D9D2F3D ACROSS ALL SHEETS")
print("=" * 70)

# H1 might mean Header row 1 from a specific sheet
# Let's check if it refers to extracting letters from specific cells

sheets_to_check = {
    "List of Disappearances": wb["List of Disappearances"],
    "Forest Flora Inventory": wb["Forest Flora Inventory"],
    "Camera Recovery": wb["Camera Recovery"],
    "Den 13 Sighting Report": wb["Den 13 Sighting Report"],
}

# Try interpreting H1D1D9D2F3D as:
# H1 = Column H, Row 1 (but H doesn't exist in main sheet)
# OR H1 = Header row 1
# D1, D9, D2 = Column D, Rows 1, 9, 2
# F3 = Column F, Row 3
# D = Column D

print("\nTrying to extract values from pattern cells:")

# Check if H1 exists in any sheet
for sheet_name, ws in sheets_to_check.items():
    print(f"\n{sheet_name}:")
    # Check Column H, Row 1
    if ws.max_column >= 8:
        h1_cell = ws.cell(row=1, column=8)
        if h1_cell.value:
            print(f"  H1: {h1_cell.value}")
    
    # Check D1, D9, D2, F3, D3
    cells_to_check = [
        ("D1", 4, 1),
        ("D9", 4, 9),
        ("D2", 4, 2),
        ("F3", 6, 3),
        ("D3", 4, 3),
    ]
    
    for name, col, row in cells_to_check:
        if ws.max_column >= col and ws.max_row >= row:
            cell = ws.cell(row=row, column=col)
            if cell.value:
                print(f"  {name}: {cell.value}")

# Maybe the password is in the Camera Recovery sheet entries?
print("\n" + "=" * 70)
print("EXTRACTING POSSIBLE PASSWORDS FROM CAMERA RECOVERY")
print("=" * 70)

password_candidates = []

# Get all log entries
for row_idx in range(2, ws_camera.max_row + 1):  # Skip header
    entry_cell = ws_camera.cell(row=row_idx, column=2)
    entry_val = entry_cell.value
    
    if entry_val:
        # Try the entry as-is
        password_candidates.append(str(entry_val))
        
        # Try without spaces
        if " " in str(entry_val):
            password_candidates.append(str(entry_val).replace(" ", ""))
        
        # Try uppercase
        password_candidates.append(str(entry_val).upper())
        
        # Try lowercase
        password_candidates.append(str(entry_val).lower())

# Remove duplicates
password_candidates = list(set(password_candidates))
password_candidates = [p for p in password_candidates if p and len(p) > 3]

print(f"\nFound {len(password_candidates)} password candidates from Camera Recovery sheet:")
for pwd in password_candidates[:20]:  # Show first 20
    print(f"  - {pwd}")

# Try these as passwords
print("\n" + "=" * 70)
print("TRYING PASSWORDS FROM CAMERA RECOVERY SHEET")
print("=" * 70)

zip_path = "Forest Road Incident – DO NOT OPEN.zip"
extract_path = "Forest_Road_Incident_Extracted_Final"

found = False
with zipfile.ZipFile(zip_path, 'r') as zip_ref:
    for pwd in password_candidates:
        try:
            pwd_bytes = str(pwd).encode('utf-8')
            zip_ref.extractall(extract_path, pwd=pwd_bytes)
            print(f"\n✓✓✓ SUCCESS! PASSWORD FOUND: '{pwd}'")
            found = True
            break
        except (RuntimeError, zipfile.BadZipFile):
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
    print("\n✗ None of the Camera Recovery entries worked as password.")

wb.close()

print("\n" + "=" * 70)




