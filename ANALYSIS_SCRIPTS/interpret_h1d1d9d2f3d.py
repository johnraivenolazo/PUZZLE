#!/usr/bin/env python3
"""
Try interpreting H1D1D9D2F3D as instructions to extract letters from cells
"""

import openpyxl
from openpyxl import load_workbook
import zipfile
import os
import binascii

print("=" * 70)
print("INTERPRETING H1D1D9D2F3D PATTERN AS CELL EXTRACTION")
print("=" * 70)

wb = load_workbook("Northern Forest Disappearances - 2024.xlsx", data_only=True)

# Pattern: H1D1D9D2F3D
# Maybe it means: Extract from H1, D1, D9, D2, F3, D

sheets = {
    "Disappearances": wb["List of Disappearances"],
    "Flora": wb["Forest Flora Inventory"],
    "Camera": wb["Camera Recovery"],
    "Den13": wb["Den 13 Sighting Report"],
}

password_candidates = []

# Try different interpretations
print("\nInterpretation 1: Extract first letters from cells D1, D9, D2, F3, D3")
for sheet_name, ws in sheets.items():
    extracted = ""
    cells = [
        ("D1", 4, 1),
        ("D9", 4, 9),
        ("D2", 4, 2),
        ("F3", 6, 3),
        ("D3", 4, 3),
    ]
    
    for name, col, row in cells:
        if ws.max_column >= col and ws.max_row >= row:
            cell = ws.cell(row=row, column=col)
            if cell.value:
                val_str = str(cell.value)
                if val_str:
                    extracted += val_str[0]  # First letter
    
    if extracted:
        print(f"  {sheet_name}: {extracted}")
        password_candidates.append(extracted)
        password_candidates.append(extracted.lower())
        password_candidates.append(extracted.upper())

print("\nInterpretation 2: Extract values and combine")
for sheet_name, ws in sheets.items():
    values = []
    cells = [
        ("D1", 4, 1),
        ("D9", 4, 9),
        ("D2", 4, 2),
        ("F3", 6, 3),
        ("D3", 4, 3),
    ]
    
    for name, col, row in cells:
        if ws.max_column >= col and ws.max_row >= row:
            cell = ws.cell(row=row, column=col)
            if cell.value:
                values.append(str(cell.value))
    
    if values:
        combined = "".join(values)
        print(f"  {sheet_name}: {combined[:50]}...")
        password_candidates.append(combined)
        password_candidates.append(combined.replace(" ", ""))

print("\nInterpretation 3: H1 might mean Header row 1, then extract from D1, D9, D2, F3, D3")
# Get header from each sheet, then extract from specified cells
for sheet_name, ws in sheets.items():
    # Get header (Row 1)
    header_parts = []
    for col in range(1, min(ws.max_column + 1, 9)):  # A to H
        cell = ws.cell(row=1, column=col)
        if cell.value:
            header_parts.append(str(cell.value))
    
    header = "".join(header_parts)
    
    # Then get values from D1, D9, D2, F3, D3
    cell_values = []
    cells = [
        ("D1", 4, 1),
        ("D9", 4, 9),
        ("D2", 4, 2),
        ("F3", 6, 3),
        ("D3", 4, 3),
    ]
    
    for name, col, row in cells:
        if ws.max_column >= col and ws.max_row >= row:
            cell = ws.cell(row=row, column=col)
            if cell.value:
                cell_values.append(str(cell.value))
    
    if header and cell_values:
        combined = header + "".join(cell_values)
        print(f"  {sheet_name}: {combined[:50]}...")
        password_candidates.append(combined)
        password_candidates.append(combined.replace(" ", ""))

# Check if H1 exists in any sheet (Column H, Row 1)
print("\nInterpretation 4: Check if Column H, Row 1 exists")
for sheet_name, ws in sheets.items():
    if ws.max_column >= 8:  # Column H exists
        h1_cell = ws.cell(row=1, column=8)
        if h1_cell.value:
            h1_val = str(h1_cell.value)
            print(f"  {sheet_name} H1: {h1_val}")
            
            # Combine with D1, D9, D2, F3, D3
            combined = h1_val
            cells = [
                ("D1", 4, 1),
                ("D9", 4, 9),
                ("D2", 4, 2),
                ("F3", 6, 3),
                ("D3", 4, 3),
            ]
            
            for name, col, row in cells:
                if ws.max_column >= col and ws.max_row >= row:
                    cell = ws.cell(row=row, column=col)
                    if cell.value:
                        combined += str(cell.value)
            
            password_candidates.append(combined)
            password_candidates.append(combined.replace(" ", ""))

# Remove duplicates and clean
password_candidates = list(set([p for p in password_candidates if p and len(p) > 0]))
password_candidates = [p[:100] for p in password_candidates]  # Limit length

print(f"\nTotal password candidates: {len(password_candidates)}")
print("\nFirst 20 candidates:")
for i, pwd in enumerate(password_candidates[:20], 1):
    print(f"  {i}. {pwd[:60]}...")

# Try as passwords
print("\n" + "=" * 70)
print("TRYING EXTRACTED PASSWORDS")
print("=" * 70)

zip_path = "Forest Road Incident – DO NOT OPEN.zip"
extract_path = "Forest_Road_Incident_Extracted_Final"

found = False
with zipfile.ZipFile(zip_path, 'r') as zip_ref:
    for i, pwd in enumerate(password_candidates):
        try:
            pwd_bytes = str(pwd).encode('utf-8')
            zip_ref.extractall(extract_path, pwd=pwd_bytes)
            print(f"\n✓✓✓ SUCCESS! PASSWORD FOUND: '{pwd}'")
            found = True
            break
        except (RuntimeError, zipfile.BadZipFile):
            if (i + 1) % 10 == 0:
                print(f"  Tested {i+1}/{len(password_candidates)}...")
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
    print("\n✗ None of the extracted patterns worked.")

wb.close()

print("\n" + "=" * 70)




