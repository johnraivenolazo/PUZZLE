#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
FIND REAL SUBMISSION LOCATION IN PUZZLE LOGIC
The email was NOT in puzzle - need to find actual instructions
"""

import os
import re
import openpyxl
import binascii

print("=" * 80)
print("FINDING REAL SUBMISSION LOCATION IN PUZZLE")
print("=" * 80)

xlsx_file = "Northern Forest Disappearances - 2024.xlsx"
wb = openpyxl.load_workbook(xlsx_file)

# Check D3N - Row 3, Column N in all sheets
print("\n" + "=" * 80)
print("1. CHECKING D3N - Row 3, Column N:")
print("=" * 80)

for sheet_name in wb.sheetnames:
    ws = wb[sheet_name]
    if ws.max_column >= 14:  # Column N is 14
        cell = ws.cell(row=3, column=14)
        if cell.value:
            value = str(cell.value)
            print(f"\n{sheet_name} - N3: {value[:100]}")
            
            # Check if hex
            hex_match = re.match(r'^([0-9A-Fa-f]+)$', value)
            if hex_match:
                hex_str = hex_match.group(1)
                even_hex = hex_str[:len(hex_str)//2*2]
                try:
                    decoded = binascii.unhexlify(even_hex).decode('utf-8', errors='ignore')
                    print(f"  Decoded: {decoded[:200]}")
                    
                    urls = re.findall(r'https?://[^\s<>"{}|\\^`\[\]]+', decoded, re.IGNORECASE)
                    emails = re.findall(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', decoded)
                    
                    if urls:
                        print(f"  *** URLS: {urls} ***")
                    if emails:
                        print(f"  *** EMAILS: {emails} ***")
                except:
                    pass

# Check Camera Recovery B9 continuation
print("\n" + "=" * 80)
print("2. CHECKING CAMERA RECOVERY B9 CONTINUATION:")
print("=" * 80)

ws = wb["Camera Recovery"]

# Get B9 and check if there's more after the hex
b9_value = str(ws['B9'].value)
print(f"B9 full: {b9_value[:300]}...")

# Extract hex part
hex_match = re.search(r'^([0-9A-Fa-f]+)', b9_value)
if hex_match:
    hex_str = hex_match.group(1)
    even_hex = hex_str[:len(hex_str)//2*2]
    b9_decoded = binascii.unhexlify(even_hex).decode('utf-8', errors='ignore')
    print(f"\nB9 hex decoded: {b9_decoded}")
    
    # Check what comes after hex in B9
    after_hex = b9_value[len(hex_str):]
    print(f"\nAfter hex in B9: {after_hex[:200]}...")
    
    # Check if there's more hex or data
    more_hex = re.search(r'([0-9A-Fa-f]{20,})', after_hex)
    if more_hex:
        more_hex_str = more_hex.group(1)
        even_more = more_hex_str[:len(more_hex_str)//2*2]
        try:
            more_decoded = binascii.unhexlify(even_more).decode('utf-8', errors='ignore')
            print(f"\nMore hex decoded: {more_decoded[:200]}")
            
            urls = re.findall(r'https?://[^\s<>"{}|\\^`\[\]]+', more_decoded, re.IGNORECASE)
            emails = re.findall(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', more_decoded)
            
            if urls:
                print(f"  *** URLS: {urls} ***")
            if emails:
                print(f"  *** EMAILS: {emails} ***")
        except:
            pass

# Check rows after B9
print("\n" + "=" * 80)
print("3. CHECKING ROWS AFTER B9:")
print("=" * 80)

for row_num in range(10, 20):
    cell = ws.cell(row=row_num, column=2)
    if cell.value:
        value = str(cell.value)
        print(f"\nB{row_num}: {value[:100]}...")
        
        # Check if hex
        hex_match = re.search(r'([0-9A-Fa-f]{20,})', value)
        if hex_match:
            hex_str = hex_match.group(1)
            even_hex = hex_str[:len(hex_str)//2*2]
            try:
                decoded = binascii.unhexlify(even_hex).decode('utf-8', errors='ignore')
                
                # Look for submission keywords
                if any(kw in decoded.lower() for kw in ['submit', 'send', 'email', 'contact', 'where', 'how']):
                    print(f"  *** DECODED: {decoded[:200]} ***")
                    
                    urls = re.findall(r'https?://[^\s<>"{}|\\^`\[\]]+', decoded, re.IGNORECASE)
                    emails = re.findall(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', decoded)
                    
                    if urls:
                        print(f"  *** URLS: {urls} ***")
                    if emails:
                        print(f"  *** EMAILS: {emails} ***")
            except:
                pass

# Check if "THEROAD" combined with something gives submission location
print("\n" + "=" * 80)
print("4. CHECKING IF 'THEROAD' + SOLUTION = SUBMISSION LOCATION:")
print("=" * 80)

theroad = "THEROAD"
solution = "thedenisopen"

print(f"\nTHEROAD: {theroad}")
print(f"Solution: {solution}")

# Try combinations
print(f"\nPossible combinations:")
print(f"  - {theroad.lower()}@neu.edu.ph")
print(f"  - {solution}@{theroad.lower()}.neu.edu.ph")
print(f"  - {theroad.lower()}{solution}@neu.edu.ph")

# Check if "THEROAD" decodes to something else
print(f"\nChecking if THEROAD is a code:")
# Try as hex
if all(c in '0123456789abcdefABCDEF' for c in theroad):
    print("  THEROAD is hex!")
    try:
        decoded = binascii.unhexlify(theroad).decode('utf-8', errors='ignore')
        print(f"  Decoded: {decoded}")
    except:
        pass
else:
    print("  THEROAD is not hex")

wb.close()

print("\n" + "=" * 80)
print("SUMMARY:")
print("=" * 80)

print("""
We need to find where submission instructions ACTUALLY are in puzzle logic.
Checked:
- D3N (Row 3, Column N)
- B9 continuation
- Rows after B9
- THEROAD combinations

If nothing found, maybe instructions are:
- In the form itself (after submitting correctly)
- Or need to be decoded with "thedenisopen" as key
- Or in a location we haven't thought of yet
""")

print("\n" + "=" * 80)

