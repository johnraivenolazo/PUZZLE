#!/usr/bin/env python3
"""
CHECK ROW 17 COMPLETE URL - Try all combinations
"""

import openpyxl
import binascii
import re

print("=" * 80)
print("CHECKING ROW 17 COMPLETE URL - ALL COMBINATIONS")
print("=" * 80)

xlsx_file = "Northern Forest Disappearances - 2024.xlsx"
wb = openpyxl.load_workbook(xlsx_file)
ws = wb["List of Disappearances"]

# Get Row 17 hex
row17_e = ws['E17'].value
row17_hex = str(row17_e).strip()

print(f"\nRow 17 hex: {row17_hex}")
decoded17 = binascii.unhexlify(row17_hex).decode('utf-8')
print(f"Decoded: {decoded17}")

# Check if it's a valid Google Drive URL pattern
# Google Drive file IDs are usually 33 characters (alphanumeric)
# Current: https://drive.google.com/file/d/1Oea5K
# Missing: The rest of the file ID

print(f"\n*** URL PATTERN ANALYSIS ***")
print(f"Current URL: {decoded17}")
print(f"Pattern: https://drive.google.com/file/d/[FILE_ID]")
print(f"Current file ID: 1Oea5K (INCOMPLETE)")

# Check Row 18
row18_e = ws['E18'].value
if row18_e:
    row18_hex = str(row18_e).strip()
    print(f"\nRow 18 hex: {row18_hex}")
    
    # Try different combinations
    print(f"\n*** TRYING DIFFERENT COMBINATIONS ***")
    
    # Method 1: Direct append
    try:
        combined = row17_hex + row18_hex
        even_hex = combined[:len(combined)//2*2]
        decoded = binascii.unhexlify(even_hex).decode('utf-8', errors='ignore')
        print(f"\n1. Direct append: {decoded[:150]}")
        
        urls = re.findall(r'https?://[^\s<>"{}|\\^`\[\]]+', decoded, re.IGNORECASE)
        if urls:
            print(f"   *** URL: {urls[0]} ***")
    except:
        pass
    
    # Method 2: Check if Row 18 hex is continuation of file ID
    # Google Drive file IDs are base64url encoded (A-Za-z0-9_-)
    # Try decoding Row 18 as continuation
    try:
        decoded18 = binascii.unhexlify(row18_hex[:len(row18_hex)//2*2]).decode('utf-8', errors='ignore')
        print(f"\n2. Row 18 decoded separately: {decoded18[:100]}")
        
        # Check if it looks like a file ID continuation
        if all(c.isalnum() or c in '-_' for c in decoded18[:20]):
            potential_id = "1Oea5K" + decoded18[:20]
            potential_url = f"https://drive.google.com/file/d/{potential_id}"
            print(f"\n   *** POTENTIAL COMPLETE URL: {potential_url} ***")
    except:
        pass

# Check other rows for continuation
print(f"\n*** CHECKING OTHER ROWS FOR URL CONTINUATION ***")
for row_num in range(17, 25):
    cell = ws[f'E{row_num}']
    if cell.value:
        value = str(cell.value).strip()
        hex_match = re.search(r'([0-9A-Fa-f]{20,})', value)
        if hex_match:
            hex_str = hex_match.group(1)
            try:
                even_hex = hex_str[:len(hex_str)//2*2]
                decoded = binascii.unhexlify(even_hex).decode('utf-8', errors='ignore')
                
                # Check if it contains Google Drive pattern
                if 'drive.google.com' in decoded.lower() or 'file/d/' in decoded.lower():
                    print(f"\nRow {row_num}: {decoded[:150]}")
                    urls = re.findall(r'https?://[^\s<>"{}|\\^`\[\]]+', decoded, re.IGNORECASE)
                    if urls:
                        print(f"   *** URL: {urls[0]} ***")
            except:
                pass

wb.close()

print("\n" + "=" * 80)

