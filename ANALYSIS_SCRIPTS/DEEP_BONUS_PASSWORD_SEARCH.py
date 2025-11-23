#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
DEEP BONUS PASSWORD SEARCH
Try more advanced decoding methods
"""

import binascii
import base64
import openpyxl
import zipfile
import os
import re

print("=" * 80)
print("DEEP BONUS PASSWORD SEARCH")
print("=" * 80)

zip_file = "F89E9HWEFLKJ32.zip"

# ============================================================================
# 1. DECODE DEN 13 REF CODES
# ============================================================================
print("\n" + "=" * 80)
print("1. DECODING DEN 13 REF CODES")
print("=" * 80)

xlsx_file = "Northern Forest Disappearances - 2024.xlsx"

try:
    wb = openpyxl.load_workbook(xlsx_file)
    
    if "Den 13 Sighting Report" in wb.sheetnames:
        ws = wb["Den 13 Sighting Report"]
        
        ref_codes = []
        for row in ws.iter_rows(min_row=2, max_row=7):
            ref_code = row[6].value  # Column G
            if ref_code:
                ref_codes.append(str(ref_code))
                print(f"\nG{row[0].row}: {ref_code}")
                
                # Try to decode as hex
                if all(c in '0123456789ABCDEFabcdef' for c in ref_code):
                    try:
                        decoded = binascii.unhexlify(ref_code).decode('utf-8', errors='ignore')
                        if decoded.isprintable() and len(decoded) > 3:
                            print(f"  → Decoded: {decoded}")
                            # Try as password
                            try:
                                with zipfile.ZipFile(zip_file, 'r') as zf:
                                    zf.extractall("F89E9HWEFLKJ32_Extracted", pwd=decoded.encode('utf-8'))
                                    print(f"  ✅✅✅ PASSWORD FOUND: '{decoded}'")
                                    exit()
                            except:
                                pass
                    except:
                        pass
    
    # ============================================================================
    # 2. DECODE B6: H1D1D9D2F3D DIFFERENTLY
    # ============================================================================
    print("\n" + "=" * 80)
    print("2. DECODING B6: H1D1D9D2F3D")
    print("=" * 80)
    
    if "Camera Recovery" in wb.sheetnames:
        ws = wb["Camera Recovery"]
        b6_value = ws['B6'].value
        
        print(f"\nB6: {b6_value}")
        
        # Try different interpretations
        interpretations = [
            b6_value,  # As is
            b6_value.lower(),
            b6_value.upper(),
            b6_value.replace('1', 'I').replace('3', 'E'),  # Replace numbers
            b6_value.replace('H', '').replace('D', '').replace('F', ''),  # Remove letters
        ]
        
        for interp in interpretations:
            print(f"  Trying: {interp}")
            try:
                with zipfile.ZipFile(zip_file, 'r') as zf:
                    zf.extractall("F89E9HWEFLKJ32_Extracted", pwd=str(interp).encode('utf-8'))
                    print(f"  ✅✅✅ PASSWORD FOUND: '{interp}'")
                    exit()
            except:
                pass
    
    # ============================================================================
    # 3. CHECK FORWARD AND BACKWARD PATTERNS
    # ============================================================================
    print("\n" + "=" * 80)
    print("3. CHECKING PATTERN VARIATIONS")
    print("=" * 80)
    
    # Reference number: H1D-D17-D29-D38-D3N
    # Extract just the numbers/letters
    ref_patterns = [
        "H1DD17D29D38D3N",
        "H1D17D29D38D3N",
        "1D17D29D38D3N",
        "D17D29D38D3N",
        "172938383N",
        "H1D1D9D2F3D",  # From B6
        "H1D1D9D2F3",
        "1D1D9D2F3D",
        "D1D9D2F3D",
    ]
    
    for pattern in ref_patterns:
        print(f"  Trying: {pattern}")
        try:
            with zipfile.ZipFile(zip_file, 'r') as zf:
                zf.extractall("F89E9HWEFLKJ32_Extracted", pwd=pattern.encode('utf-8'))
                print(f"  ✅✅✅ PASSWORD FOUND: '{pattern}'")
                exit()
        except:
            pass
    
    # ============================================================================
    # 4. CHECK FILENAME DECODING VARIATIONS
    # ============================================================================
    print("\n" + "=" * 80)
    print("4. FILENAME DECODING VARIATIONS")
    print("=" * 80)
    
    filename = "F89E9HWEFLKJ32"
    
    # Try removing numbers
    letters_only = ''.join(c for c in filename if c.isalpha())
    print(f"  Letters only: {letters_only}")
    try:
        with zipfile.ZipFile(zip_file, 'r') as zf:
            zf.extractall("F89E9HWEFLKJ32_Extracted", pwd=letters_only.encode('utf-8'))
            print(f"  ✅✅✅ PASSWORD FOUND: '{letters_only}'")
            exit()
    except:
        pass
    
    # Try numbers only
    numbers_only = ''.join(c for c in filename if c.isdigit())
    print(f"  Numbers only: {numbers_only}")
    try:
        with zipfile.ZipFile(zip_file, 'r') as zf:
            zf.extractall("F89E9HWEFLKJ32_Extracted", pwd=numbers_only.encode('utf-8'))
            print(f"  ✅✅✅ PASSWORD FOUND: '{numbers_only}'")
            exit()
    except:
        pass
    
    # Try reverse
    reversed_filename = filename[::-1]
    print(f"  Reversed: {reversed_filename}")
    try:
        with zipfile.ZipFile(zip_file, 'r') as zf:
            zf.extractall("F89E9HWEFLKJ32_Extracted", pwd=reversed_filename.encode('utf-8'))
            print(f"  ✅✅✅ PASSWORD FOUND: '{reversed_filename}'")
            exit()
    except:
        pass
    
    # ============================================================================
    # 5. CHECK JOURNAL FOR WATTS/BEAR DEN MENTIONS
    # ============================================================================
    print("\n" + "=" * 80)
    print("5. CHECKING JOURNAL FOR CLUES")
    print("=" * 80)
    
    journal_file = "BRN_OBS47_Journal_Kessler_EXTRACTED.txt"
    if os.path.exists(journal_file):
        with open(journal_file, 'r', encoding='utf-8', errors='ignore') as f:
            journal = f.read()
            
            # Look for any mentions that might be password
            patterns = [
                r'watts[^\s]*',
                r'bear[^\s]*den[^\s]*',
                r'1987',
                r'09[-\s]?13[-\s]?1987',
                r'september[^\s]*13',
            ]
            
            for pattern in patterns:
                matches = re.findall(pattern, journal, re.IGNORECASE)
                if matches:
                    print(f"  Found '{pattern}': {matches[:5]}")
                    for match in matches[:10]:
                        try:
                            with zipfile.ZipFile(zip_file, 'r') as zf:
                                zf.extractall("F89E9HWEFLKJ32_Extracted", pwd=match.encode('utf-8'))
                                print(f"  ✅✅✅ PASSWORD FOUND: '{match}'")
                                exit()
                        except:
                            pass
    
    wb.close()
    
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()

print("\n" + "=" * 80)
print("❌ PASSWORD NOT FOUND IN AUTOMATED SEARCH")
print("=" * 80)

print("""
💡 MANUAL CHECKS TO TRY:

1. Google Drive Folder Description:
   - Right-click "Watts J - Final Report for Bear Den 09-13-1987"
   - Click "View details" or "Details"
   - Check the description field

2. Folder Comments:
   - Check if there are any comments on the folder

3. Other Files in Folder:
   - Open the folder and check for other files
   - They might contain the password

4. Very Simple Passwords:
   - Try: watts, 1987, bearden, report, final
   - Try: wattsj, watts1987, bearden1987
   - Try: 09131987, 19870913

5. Ask Your Professor:
   - The password might have been given separately
   - Check assignment instructions or emails
""")

