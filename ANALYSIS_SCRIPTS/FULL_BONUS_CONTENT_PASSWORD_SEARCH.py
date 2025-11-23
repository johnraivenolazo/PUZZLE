#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
FULL BONUS CONTENT PASSWORD SEARCH
Comprehensive search for F89E9HWEFLKJ32.zip password
"""

import binascii
import base64
import openpyxl
import zipfile
import os
import re

print("=" * 80)
print("FULL BONUS CONTENT PASSWORD SEARCH")
print("=" * 80)

zip_file = "F89E9HWEFLKJ32.zip"

if not os.path.exists(zip_file):
    print(f"❌ {zip_file} not found!")
    exit()

print(f"\n✅ Found: {zip_file}")

# ============================================================================
# 1. DECODE FILENAME ITSELF
# ============================================================================
print("\n" + "=" * 80)
print("1. DECODING FILENAME: F89E9HWEFLKJ32")
print("=" * 80)

filename = "F89E9HWEFLKJ32"

# Try as hex
try:
    if len(filename) % 2 == 0:
        decoded_hex = binascii.unhexlify(filename).decode('utf-8', errors='ignore')
        print(f"   As hex: {decoded_hex}")
except:
    pass

# Try as Base64
try:
    decoded_b64 = base64.b64decode(filename + "==").decode('utf-8', errors='ignore')
    print(f"   As Base64: {decoded_b64}")
except:
    pass

# Try alphabet positions
alphabet_positions = []
for char in filename:
    if char.isalpha():
        pos = ord(char.upper()) - ord('A') + 1
        alphabet_positions.append(str(pos))
print(f"   Alphabet positions: {''.join(alphabet_positions)}")

# ============================================================================
# 2. CHECK CAMERA RECOVERY TAB FOR CLUES
# ============================================================================
print("\n" + "=" * 80)
print("2. CHECKING CAMERA RECOVERY TAB")
print("=" * 80)

xlsx_file = "Northern Forest Disappearances - 2024.xlsx"

try:
    wb = openpyxl.load_workbook(xlsx_file)
    
    if "Camera Recovery" in wb.sheetnames:
        ws = wb["Camera Recovery"]
        
        print("\nAll Camera Recovery entries:")
        for row in ws.iter_rows():
            row_data = []
            for cell in row:
                if cell.value:
                    row_data.append(str(cell.value))
            if any(row_data):
                print(f"  {' | '.join(row_data)}")
        
        # Check B6: H1D1D9D2F3D
        b6_value = ws['B6'].value
        if b6_value:
            print(f"\nB6 (H1D1D9D2F3D): {b6_value}")
            # This looks like it could be a password pattern
        
        # Check B7: thisisnotthepassword
        b7_value = ws['B7'].value
        if b7_value:
            print(f"B7: {b7_value}")
            if isinstance(b7_value, str) and all(c in '0123456789ABCDEFabcdef' for c in b7_value):
                try:
                    decoded = binascii.unhexlify(b7_value).decode('utf-8', errors='ignore')
                    print(f"  Decoded: {decoded}")
                except:
                    pass
    
    # ============================================================================
    # 3. CHECK ALL SPREADSHEET TABS FOR PASSWORD CLUES
    # ============================================================================
    print("\n" + "=" * 80)
    print("3. CHECKING ALL SPREADSHEET TABS")
    print("=" * 80)
    
    for sheet_name in wb.sheetnames:
        print(f"\nChecking '{sheet_name}' tab...")
        ws = wb[sheet_name]
        
        # Look for "password", "watts", "1987", "bearden" keywords
        keywords = ['password', 'watts', '1987', 'bearden', 'bear', 'den', 'report', 'final']
        
        for row in ws.iter_rows():
            for cell in row:
                if cell.value:
                    cell_value = str(cell.value).lower()
                    for keyword in keywords:
                        if keyword in cell_value:
                            print(f"  ⭐ Found '{keyword}' in {cell.coordinate}: {cell.value}")
    
    # ============================================================================
    # 4. CHECK DEN 13 SIGHTING REPORT
    # ============================================================================
    print("\n" + "=" * 80)
    print("4. CHECKING DEN 13 SIGHTING REPORT")
    print("=" * 80)
    
    if "Den 13 Sighting Report" in wb.sheetnames:
        ws = wb["Den 13 Sighting Report"]
        print("\nAll cells in Den 13 Sighting Report:")
        for row in ws.iter_rows():
            for cell in row:
                if cell.value:
                    print(f"  {cell.coordinate}: {cell.value}")
    
    wb.close()
    
except Exception as e:
    print(f"Error reading spreadsheet: {e}")

# ============================================================================
# 5. SYSTEMATIC PASSWORD COMBINATIONS
# ============================================================================
print("\n" + "=" * 80)
print("5. SYSTEMATIC PASSWORD COMBINATIONS")
print("=" * 80)

passwords_to_try = []

# From B6: H1D1D9D2F3D
passwords_to_try.extend([
    "H1D1D9D2F3D",
    "H1D1D9D2F3D".lower(),
    "H1D1D9D2F3D".upper(),
])

# From reference number pattern
passwords_to_try.extend([
    "H1D-D17-D29-D38-D3N",
    "H1DD17D29D38D3N",
    "H1D17D29D38D3N",
])

# From Camera Recovery B6
passwords_to_try.extend([
    "H1D1D9D2F3D",
    "H1D1D9D2F3",
    "D1D9D2F3D",
])

# Simple combinations we might have missed
passwords_to_try.extend([
    "wattsj",
    "WATTSJ",
    "WattsJ",
    "watts1987",
    "WATTS1987",
    "Watts1987",
    "bearden1987",
    "BEARDEN1987",
    "finalreport",
    "FINALREPORT",
    "wattsjfinalreport",
    "wattsj1987",
    "bear den",
    "bearden",
    "BEARDEN",
    "09131987",
    "19870913",
    "1987-09-13",
    "09-13-1987",
])

# From filename decoding attempts
if len(filename) % 2 == 0:
    try:
        decoded = binascii.unhexlify(filename).decode('utf-8', errors='ignore')
        passwords_to_try.append(decoded)
    except:
        pass

print(f"\nGenerated {len(passwords_to_try)} password combinations to try")

# ============================================================================
# 6. TRY PASSWORDS
# ============================================================================
print("\n" + "=" * 80)
print("6. TRYING PASSWORDS")
print("=" * 80)

success = False
for i, password in enumerate(passwords_to_try, 1):
    try:
        with zipfile.ZipFile(zip_file, 'r') as zf:
            zf.extractall("F89E9HWEFLKJ32_Extracted", pwd=password.encode('utf-8'))
            print(f"\n✅✅✅ SUCCESS! Password found: '{password}'")
            success = True
            break
    except zipfile.BadZipFile:
        print(f"  {i}. '{password}' - Bad ZIP file")
    except RuntimeError:
        pass  # Wrong password
    except Exception as e:
        print(f"  {i}. '{password}' - Error: {e}")

if not success:
    print("\n❌ None of the passwords worked")
    print("\n💡 Try checking:")
    print("   1. Google Drive folder description")
    print("   2. Folder comments")
    print("   3. Other files in the folder")
    print("   4. Ask your professor for a hint")

print("\n" + "=" * 80)

