#!/usr/bin/env python3
"""
Try all readable text entries from Camera Recovery sheet as passwords
"""

import openpyxl
from openpyxl import load_workbook
import zipfile
import os
import binascii
import re

print("=" * 70)
print("TRYING ALL READABLE TEXT FROM CAMERA RECOVERY")
print("=" * 70)

wb = load_workbook("Northern Forest Disappearances - 2024.xlsx", data_only=True)
ws = wb["Camera Recovery"]

password_candidates = []

# Get all log entries
print("\nAll Camera Recovery entries:")
for row_idx in range(2, ws.max_row + 1):  # Skip header
    entry_cell = ws.cell(row=row_idx, column=2)
    entry_val = entry_cell.value
    
    if entry_val:
        entry_str = str(entry_val)
        print(f"\nRow {row_idx}: {entry_str[:80]}...")
        
        # Check if it's hex
        hex_clean = re.sub(r'[^0-9A-Fa-f]', '', entry_str)
        if len(hex_clean) > 10 and all(c in '0123456789ABCDEFabcdef' for c in hex_clean):
            try:
                decoded = binascii.unhexlify(hex_clean).decode('utf-8', errors='ignore')
                if decoded.isprintable() and len(decoded) > 3:
                    print(f"  -> Decodes to: {decoded}")
                    password_candidates.append(decoded.strip())
                    password_candidates.append(decoded.strip().lower())
                    password_candidates.append(decoded.strip().upper())
            except:
                pass
        
        # Add the entry itself (if it's readable text)
        if entry_str.isprintable() and not entry_str.startswith(hex_clean[:10]):
            # Remove special characters that might cause issues
            clean_entry = re.sub(r'[^\w\s-]', '', entry_str)
            if len(clean_entry) > 3:
                password_candidates.append(clean_entry)
                password_candidates.append(clean_entry.replace(" ", ""))
                password_candidates.append(clean_entry.upper())
                password_candidates.append(clean_entry.lower())

# Remove duplicates and empty
password_candidates = list(set([p for p in password_candidates if p and len(p) > 0]))

print(f"\n\nTotal password candidates: {len(password_candidates)}")
print("\nFirst 25 candidates:")
for i, pwd in enumerate(password_candidates[:25], 1):
    print(f"  {i}. {pwd[:70]}...")

# Try as passwords
print("\n" + "=" * 70)
print("TRYING ALL CAMERA RECOVERY PASSWORDS")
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
            if (i + 1) % 20 == 0:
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
    print("\n✗ None of the Camera Recovery entries worked.")
    print("\nLet me check if there's a combination pattern...")

wb.close()

print("\n" + "=" * 70)




