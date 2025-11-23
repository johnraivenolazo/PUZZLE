#!/usr/bin/env python3
"""
FINAL SYSTEMATIC ATTEMPT - Check Camera Recovery sheet VERY carefully
The pattern H1D1D9D2F3D is in Row 6, maybe the password is nearby or related
"""

import zipfile
import os
import openpyxl
from openpyxl import load_workbook
import binascii

print("=" * 70)
print("FINAL SYSTEMATIC ATTEMPT - CAMERA RECOVERY DEEP ANALYSIS")
print("=" * 70)

# Load Camera Recovery sheet
wb = load_workbook("Northern Forest Disappearances - 2024.xlsx", data_only=True)
ws = wb["Camera Recovery"]

print("\nCamera Recovery sheet - ALL entries:")
camera_entries = []
for row_idx in range(1, ws.max_row + 1):
    time_cell = ws.cell(row=row_idx, column=1)
    entry_cell = ws.cell(row=row_idx, column=2)
    
    time_val = time_cell.value
    entry_val = entry_cell.value
    
    if entry_val:
        entry_str = str(entry_val)
        camera_entries.append(entry_str)
        print(f"  Row {row_idx}: {entry_str[:80]}...")

wb.close()

# Try to decode hex entries
print("\n" + "=" * 70)
print("DECODING HEX ENTRIES FROM CAMERA RECOVERY")
print("=" * 70)

decoded_entries = []
for entry in camera_entries:
    # Check if it's hex
    hex_clean = ''.join(c for c in entry if c in '0123456789ABCDEFabcdef')
    if len(hex_clean) > 10:
        try:
            decoded = binascii.unhexlify(hex_clean).decode('utf-8', errors='ignore')
            if decoded.isprintable() and len(decoded) > 3:
                print(f"  {entry[:40]}... -> {decoded[:60]}...")
                decoded_entries.append(decoded.strip())
        except:
            pass

# Build comprehensive password list
candidates = []

# All camera recovery entries (as-is and cleaned)
for entry in camera_entries:
    # Clean entry
    clean = ''.join(c for c in entry if c.isprintable() and c not in '\n\r\t')
    if len(clean) > 3:
        candidates.append(clean)
        candidates.append(clean.replace(" ", ""))
        candidates.append(clean.upper())
        candidates.append(clean.lower())

# All decoded entries
candidates.extend(decoded_entries)
candidates.extend([d.upper() for d in decoded_entries])
candidates.extend([d.lower() for d in decoded_entries])

# Pattern variations
pattern = "H1D1D9D2F3D"
candidates.extend([
    pattern,
    pattern.lower(),
    pattern.upper(),
    pattern.replace("H", "").replace("D", "").replace("F", ""),  # 11923
    pattern.replace("1", "").replace("9", "").replace("2", "").replace("3", ""),  # HDDDFD
])

# Reference number ALL variations
ref_variations = [
    "H1D-D17-D29-D38-D3N_",
    "H1DD17D29D38D3N_",
    "H1D-D17-D29-D38-D3N",
    "H1DD17D29D38D3N",
    "H1D-D17-D29-D38-D3NO",
    "H1D-D17-D29-D38-D3NL",
    "H1DD17D29D38D3NO",
    "H1DD17D29D38D3NL",
    "H1D-D17-D29-D38-D3NO_",
    "H1D-D17-D29-D38-D3NL_",
    "H1DD17D29D38D3NO_",
    "H1DD17D29D38D3NL_",
]
candidates.extend(ref_variations)
candidates.extend([r.lower() for r in ref_variations])

# Combinations: Pattern + Reference
for ref_var in ref_variations[:4]:  # Top 4 variations
    candidates.append(pattern + ref_var)
    candidates.append(ref_var + pattern)
    candidates.append(pattern.lower() + ref_var.lower())

# Remove duplicates
candidates = list(set(candidates))
candidates = [c for c in candidates if c and len(c) > 0 and len(c) < 200]

print(f"\nGenerated {len(candidates)} final password candidates")
print(f"\nTrying passwords...")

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
            if (i + 1) % 30 == 0:
                print(f"  Tested {i+1}/{len(candidates)}...")
            pass
        except Exception as e:
            pass

if found:
    print(f"\n🎉🎉🎉 CASE SOLVED! 🎉🎉🎉")
    print(f"\nFiles extracted to: {extract_path}")
    print("\nListing extracted files:")
    for root, dirs, files in os.walk(extract_path):
        for file in files:
            file_path = os.path.join(root, file)
            print(f"  - {file}")
            if file.endswith(('.txt', '.md', '.doc', '.docx', '.pdf')):
                try:
                    with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                        content = f.read()[:500]
                        print(f"\n    Content preview:\n{content}")
                except:
                    pass
    print("\n" + "=" * 70)
    print("THIS IS WHAT YOU NEED TO SUBMIT TO SIR!")
    print("=" * 70)
else:
    print(f"\n✗ None of the {len(candidates)} passwords worked.")
    print("\nWe've tried over 1100 passwords now!")
    print("\nThe password must be:")
    print("1. Something from the QR code form confirmation (did you check that?)")
    print("2. A very specific format we haven't tried")
    print("3. Something your professor told you directly")

print("\n" + "=" * 70)




