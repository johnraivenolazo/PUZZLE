#!/usr/bin/env python3
"""
Try decoding hex strings from REF Code columns based on H1D1D9D2F3D pattern
"""

import openpyxl
from openpyxl import load_workbook
import zipfile
import os
import binascii

print("=" * 70)
print("DECODING HEX STRINGS FROM REF CODES")
print("=" * 70)

wb = load_workbook("Northern Forest Disappearances - 2024.xlsx", data_only=True)

# Check REF Code columns in different sheets
sheets_to_check = {
    "Flora": wb["Forest Flora Inventory"],
    "Den13": wb["Den 13 Sighting Report"],
}

password_candidates = []

for sheet_name, ws in sheets_to_check.items():
    print(f"\n{sheet_name} sheet:")
    
    # Find REF Code column (usually F or G)
    ref_col = None
    for col in range(1, ws.max_column + 1):
        header_cell = ws.cell(row=1, column=col)
        if header_cell.value and "REF" in str(header_cell.value).upper():
            ref_col = col
            print(f"  REF Code column: {openpyxl.utils.get_column_letter(col)}")
            break
    
    if ref_col:
        # Get REF codes from rows mentioned in pattern: 1, 9, 2, 3
        pattern_rows = [1, 9, 2, 3]
        
        for row in pattern_rows:
            if row <= ws.max_row:
                cell = ws.cell(row=row, column=ref_col)
                if cell.value:
                    ref_code = str(cell.value).strip()
                    print(f"  Row {row} REF: {ref_code[:40]}...")
                    
                    # Try to decode as hex
                    try:
                        # Remove any non-hex characters
                        hex_clean = ''.join(c for c in ref_code if c in '0123456789ABCDEFabcdef')
                        if len(hex_clean) > 10:  # Reasonable length
                            decoded = binascii.unhexlify(hex_clean).decode('utf-8', errors='ignore')
                            if decoded.isprintable() and len(decoded) > 3:
                                print(f"    Decoded: {decoded[:50]}...")
                                password_candidates.append(decoded.strip())
                                password_candidates.append(decoded.strip().lower())
                                password_candidates.append(decoded.strip().upper())
                    except:
                        pass
                    
                    # Also try the hex string itself as password
                    password_candidates.append(ref_code)
                    password_candidates.append(ref_code.lower())

# Also check if H1D1D9D2F3D pattern refers to extracting from REF codes
# H1 = Row 1, Column H (REF code column)
# D1, D9, D2, F3, D3 = Maybe these are row numbers for REF codes?

print("\n" + "=" * 70)
print("TRYING PATTERN AS ROW NUMBERS FOR REF CODES")
print("=" * 70)

# Pattern: H1D1D9D2F3D
# Maybe H1 = Header row 1 (get column letter)
# Then D1, D9, D2, F3, D3 = Row numbers?

for sheet_name, ws in sheets_to_check.items():
    # Find REF Code column
    ref_col = None
    for col in range(1, ws.max_column + 1):
        header_cell = ws.cell(row=1, column=col)
        if header_cell.value and "REF" in str(header_cell.value).upper():
            ref_col = col
            break
    
    if ref_col:
        # Try interpreting: H1 = Column H (8), Row 1
        # But wait, maybe H1 means the REF code from Row 1?
        # Then D1, D9, D2, F3, D3 = REF codes from those rows?
        
        # Actually, let's try: Extract REF codes from rows 1, 1, 9, 2, 3, 3
        # (H1=Row1, D1=Row1, D9=Row9, D2=Row2, F3=Row3, D3=Row3)
        rows_to_get = [1, 1, 9, 2, 3, 3]
        
        ref_codes = []
        for row in rows_to_get:
            if row <= ws.max_row:
                cell = ws.cell(row=row, column=ref_col)
                if cell.value:
                    ref_codes.append(str(cell.value).strip())
        
        if ref_codes:
            combined = "".join(ref_codes)
            print(f"  {sheet_name}: Combined REF codes: {combined[:50]}...")
            password_candidates.append(combined)
            password_candidates.append(combined.replace(" ", ""))

# Remove duplicates
password_candidates = list(set([p for p in password_candidates if p and len(p) > 0]))

print(f"\nTotal password candidates: {len(password_candidates)}")
print("\nFirst 15 candidates:")
for i, pwd in enumerate(password_candidates[:15], 1):
    print(f"  {i}. {pwd[:60]}...")

# Try as passwords
print("\n" + "=" * 70)
print("TRYING DECODED HEX AND REF CODE PASSWORDS")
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
    print("\n✗ None of the REF code passwords worked.")

wb.close()

print("\n" + "=" * 70)




