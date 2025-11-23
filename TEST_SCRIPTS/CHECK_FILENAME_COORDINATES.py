#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CHECK FILENAME NUMBERS AS SPREADSHEET COORDINATES
u8x31u98x11xx12 - might be Row 8 Col 31, Row 98 Col 11, Row 12?
"""

import openpyxl
import re
import binascii

print("=" * 80)
print("CHECKING FILENAME NUMBERS AS SPREADSHEET COORDINATES")
print("=" * 80)

filename = "u8x31u98x11xx12"
numbers = re.findall(r'\d+', filename)
print(f"\nFilename: {filename}")
print(f"Numbers extracted: {numbers}")

# Try as coordinates: Row 8 Col 31, Row 98 Col 11, Row 12
print("\n" + "=" * 80)
print("INTERPRETATION 1: Row 8 Col 31, Row 98 Col 11, Row 12")
print("=" * 80)

xlsx_file = "Northern Forest Disappearances - 2024.xlsx"
wb = openpyxl.load_workbook(xlsx_file)

# Check all sheets
for sheet_name in wb.sheetnames:
    print(f"\nSheet: {sheet_name}")
    ws = wb[sheet_name]
    
    # Check Row 8, Col 31 (if exists)
    if ws.max_column >= 31:
        cell = ws.cell(row=8, column=31)
        if cell.value:
            print(f"  Row 8, Col 31 ({cell.coordinate}): {str(cell.value)[:100]}")
    
    # Check Row 98, Col 11
    if ws.max_row >= 98 and ws.max_column >= 11:
        cell = ws.cell(row=98, column=11)
        if cell.value:
            print(f"  Row 98, Col 11 ({cell.coordinate}): {str(cell.value)[:100]}")
    
    # Check Row 12
    for col in range(1, min(ws.max_column + 1, 50)):
        cell = ws.cell(row=12, column=col)
        if cell.value:
            value_str = str(cell.value)
            # Check if it's hex or contains URL/email
            if 'http' in value_str.lower() or '@' in value_str or re.match(r'^[0-9A-Fa-f]{20,}$', value_str):
                print(f"  Row 12, Col {col} ({cell.coordinate}): {value_str[:100]}")

print("\n" + "=" * 80)
print("INTERPRETATION 2: Row 8, Row 31, Row 98, Row 11, Row 12")
print("=" * 80)

# Check as row numbers
rows_to_check = [8, 31, 98, 11, 12]

for sheet_name in wb.sheetnames:
    print(f"\nSheet: {sheet_name}")
    ws = wb[sheet_name]
    
    for row_num in rows_to_check:
        if ws.max_row >= row_num:
            # Check all columns in these rows
            for col in range(1, min(ws.max_column + 1, 50)):
                cell = ws.cell(row=row_num, column=col)
                if cell.value:
                    value_str = str(cell.value)
                    # Look for interesting content
                    if any(keyword in value_str.lower() for keyword in ['http', '@', 'submit', 'email', 'send', 'road', 'leads']):
                        print(f"  Row {row_num}, Col {col} ({cell.coordinate}): {value_str[:150]}")
                    
                    # Check if hex
                    hex_match = re.match(r'^([0-9A-Fa-f]{20,})$', value_str)
                    if hex_match:
                        hex_str = hex_match.group(1)
                        even_hex = hex_str[:len(hex_str)//2*2]
                        try:
                            decoded = binascii.unhexlify(even_hex).decode('utf-8', errors='ignore')
                            if 'http' in decoded.lower() or '@' in decoded.lower():
                                print(f"  Row {row_num}, Col {col} ({cell.coordinate}) HEX DECODED: {decoded[:150]}")
                        except:
                            pass

print("\n" + "=" * 80)
print("INTERPRETATION 3: Animal Order Positions")
print("=" * 80)

print("""
If numbers refer to animal order:
- 8 = ? (8th animal doesn't exist)
- 31 = ? 
- 98 = ?
- 11 = K (11th letter)
- 12 = L (12th letter)

Maybe: Extract letters at these positions from something?
""")

wb.close()

print("\n" + "=" * 80)

