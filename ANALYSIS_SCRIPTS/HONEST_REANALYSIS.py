#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
HONEST RE-ANALYSIS - Find where submission instructions ACTUALLY are
The email was NOT in puzzle files - it was just folder metadata
We need to find the REAL submission location in the puzzle logic
"""

import os
import re
import openpyxl
import binascii

print("=" * 80)
print("HONEST RE-ANALYSIS - FIND REAL SUBMISSION INSTRUCTIONS")
print("=" * 80)

print("""
ADMISSION:
- elquilatan@neu.edu.ph was NOT found in any puzzle files
- It's just Google Drive folder owner metadata
- I assumed it was the answer, but it's NOT in the puzzle logic
- We need to find where submission instructions ACTUALLY are
""")

print("\n" + "=" * 80)
print("RE-CHECKING PUZZLE LOGIC:")
print("=" * 80)

xlsx_file = "Northern Forest Disappearances - 2024.xlsx"
wb = openpyxl.load_workbook(xlsx_file)

# Check Camera Recovery - "WHERE THE ROAD LEADS"
print("\n1. CAMERA RECOVERY - 'WHERE THE ROAD LEADS':")
ws = wb["Camera Recovery"]

print(f"B8: {ws['B8'].value}")
print(f"B9: {str(ws['B9'].value)[:100]}...")

# Decode B9 completely
b9_value = str(ws['B9'].value)
hex_match = re.search(r'^([0-9A-Fa-f]+)', b9_value)
if hex_match:
    hex_str = hex_match.group(1)
    even_hex = hex_str[:len(hex_str)//2*2]
    b9_decoded = binascii.unhexlify(even_hex).decode('utf-8', errors='ignore')
    print(f"B9 decoded: {b9_decoded}")

# Check if there's more in B9 after the hex
print(f"\nB9 full value: {b9_value[:200]}...")

# Check B3 - "THEROAD"
b3_value = str(ws['B3'].value)
b3_hex = b3_value.strip()
even_hex = b3_hex[:len(b3_hex)//2*2]
b3_decoded = binascii.unhexlify(even_hex).decode('utf-8', errors='ignore')
print(f"\nB3 decoded: {b3_decoded[:50]}...")

print("\n" + "=" * 80)
print("2. CHECKING ALL SHEETS FOR SUBMISSION KEYWORDS:")
print("=" * 80)

for sheet_name in wb.sheetnames:
    ws = wb[sheet_name]
    
    for row in ws.iter_rows():
        for cell in row:
            if cell.value:
                cell_value = str(cell.value).lower()
                
                # Look for submission-related keywords
                keywords = ['submit', 'send to', 'email to', 'contact', 'where to', 'how to submit', 
                           'submission', 'send', 'email', 'form', 'link', 'url']
                
                if any(kw in cell_value for kw in keywords):
                    # Check if it's not just a label
                    if len(str(cell.value)) > 10:  # Not just a header
                        print(f"\n*** {sheet_name} - {cell.coordinate}:")
                        print(f"   {str(cell.value)[:200]}")

print("\n" + "=" * 80)
print("3. CHECKING REFERENCE NUMBER PATTERN:")
print("=" * 80)

ref_num = "H1D-D17-D29-D38-D3N_"
print(f"Reference: {ref_num}")

print("\nWe followed:")
print("  D17 → Row 17, E17 → Google Drive URL (ZIP file)")
print("  D29 → Row 29, E29 → Part of URL")
print("  D38 → Row 38, E38 → Part of URL")
print("  D3N → ??? (we haven't checked this!)")

# Check what D3N could mean
print("\nD3N possibilities:")
print("  - Row 3, Column N?")
print("  - D3 + N = Row 3, Column N?")
print("  - Or D3N is a code?")

# Check Row 3, Column N in all sheets
for sheet_name in wb.sheetnames:
    ws = wb[sheet_name]
    if ws.max_column >= 14:  # Column N is 14
        cell = ws.cell(row=3, column=14)
        if cell.value:
            print(f"\n  {sheet_name} - N3: {str(cell.value)[:100]}")
            
            # Check if hex
            hex_match = re.match(r'^([0-9A-Fa-f]+)$', str(cell.value))
            if hex_match:
                hex_str = hex_match.group(1)
                even_hex = hex_str[:len(hex_str)//2*2]
                try:
                    decoded = binascii.unhexlify(even_hex).decode('utf-8', errors='ignore')
                    print(f"    Decoded: {decoded[:100]}")
                    
                    # Look for URLs/emails
                    urls = re.findall(r'https?://[^\s<>"{}|\\^`\[\]]+', decoded, re.IGNORECASE)
                    emails = re.findall(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', decoded)
                    
                    if urls:
                        print(f"    *** URLS: {urls} ***")
                    if emails:
                        print(f"    *** EMAILS: {emails} ***")
                except:
                    pass

print("\n" + "=" * 80)
print("4. CHECKING 'THEROAD' MEANING:")
print("=" * 80)

print("""
B3: "THEROAD" (repeated)
B8: "WHERE THE ROAD LEADS"
B9: "which road leads" (incomplete)

Maybe "THEROAD" needs to be combined with something?
Or maybe "the road" = the path, and we need to find where it leads?

The incomplete question "which road leads" - what's missing?
Maybe the answer is in another cell?
""")

# Check rows around B9
print("\nChecking rows around B9:")
for row_num in range(9, 15):
    cell = ws.cell(row=row_num, column=2)  # Column B
    if cell.value:
        value = str(cell.value)
        print(f"  B{row_num}: {value[:100]}...")
        
        # Check if hex
        hex_match = re.search(r'([0-9A-Fa-f]{20,})', value)
        if hex_match:
            hex_str = hex_match.group(1)
            even_hex = hex_str[:len(hex_str)//2*2]
            try:
                decoded = binascii.unhexlify(even_hex).decode('utf-8', errors='ignore')
                if 'http' in decoded.lower() or '@' in decoded.lower():
                    print(f"    *** DECODED: {decoded[:150]} ***")
            except:
                pass

wb.close()

print("\n" + "=" * 80)
print("HONEST CONCLUSION:")
print("=" * 80)

print("""
The email elquilatan@neu.edu.ph was NOT in the puzzle logic.
It was just folder metadata.

We need to find where submission instructions ACTUALLY are:
1. Maybe in D3N (we haven't fully checked this)
2. Maybe in the incomplete "which road leads" question
3. Maybe "THEROAD" decodes to something
4. Maybe in a cell we haven't checked yet

The puzzle logic should tell us WHERE to submit, not just assume folder owner.
""")

print("\n" + "=" * 80)

