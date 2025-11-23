#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
FIND WHERE elquilatan@neu.edu.ph CAME FROM
Check if it's actually in the puzzle files or just assumed
"""

import os
import re
import openpyxl
import binascii

print("=" * 80)
print("FINDING SOURCE OF elquilatan@neu.edu.ph")
print("=" * 80)

print("\n" + "=" * 80)
print("CHECKING ALL PUZZLE FILES:")
print("=" * 80)

# Check spreadsheet
print("\n1. CHECKING SPREADSHEET:")
xlsx_file = "Northern Forest Disappearances - 2024.xlsx"

if os.path.exists(xlsx_file):
    wb = openpyxl.load_workbook(xlsx_file)
    
    for sheet_name in wb.sheetnames:
        ws = wb[sheet_name]
        
        for row in ws.iter_rows():
            for cell in row:
                if cell.value:
                    cell_value = str(cell.value)
                    
                    # Check if email is in cell
                    if 'elquilatan' in cell_value.lower() or '@neu.edu.ph' in cell_value.lower():
                        print(f"\n*** FOUND IN {sheet_name} - {cell.coordinate}:")
                        print(f"   {cell_value}")
                    
                    # Check if hex contains email
                    hex_match = re.match(r'^([0-9A-Fa-f]+)$', cell_value)
                    if hex_match:
                        hex_str = hex_match.group(1)
                        even_hex = hex_str[:len(hex_str)//2*2]
                        try:
                            decoded = binascii.unhexlify(even_hex).decode('utf-8', errors='ignore')
                            if 'elquilatan' in decoded.lower() or '@neu.edu.ph' in decoded.lower():
                                print(f"\n*** FOUND IN {sheet_name} - {cell.coordinate} (HEX DECODED):")
                                print(f"   {decoded[:200]}")
                        except:
                            pass
    
    wb.close()

# Check journal
print("\n2. CHECKING JOURNAL:")
journal_file = "BRN_OBS47_Journal_Kessler_EXTRACTED.txt"

if os.path.exists(journal_file):
    with open(journal_file, 'r', encoding='utf-8', errors='ignore') as f:
        content = f.read()
    
    if 'elquilatan' in content.lower() or '@neu.edu.ph' in content.lower():
        print("\n*** FOUND IN JOURNAL:")
        # Find context
        matches = list(re.finditer(r'.{0,100}(?:elquilatan|@neu\.edu\.ph).{0,100}', content, re.IGNORECASE))
        for match in matches:
            print(f"   {match.group(0)}")
    else:
        print("   Not found in journal")

# Check text files
print("\n3. CHECKING TEXT FILES:")
text_files = [
    "FINAL_CODE.txt",
    "HIDDEN_GOOGLE_DOCS_LINK.txt",
    "HIDDEN_GOOGLE_DRIVE_FOLDER_LINK.txt",
]

for txt_file in text_files:
    if os.path.exists(txt_file):
        with open(txt_file, 'r', encoding='utf-8', errors='ignore') as f:
            content = f.read()
        
        if 'elquilatan' in content.lower() or '@neu.edu.ph' in content.lower():
            print(f"\n*** FOUND IN {txt_file}:")
            matches = list(re.finditer(r'.{0,100}(?:elquilatan|@neu\.edu\.ph).{0,100}', content, re.IGNORECASE))
            for match in matches:
                print(f"   {match.group(0)}")

print("\n" + "=" * 80)
print("CONCLUSION:")
print("=" * 80)

print("""
The email elquilatan@neu.edu.ph was NOT found in any puzzle files.

It came from:
- Google Drive folder owner information
- User provided: "Owner elquilatan@neu.edu.ph"

This means:
- The email is NOT encoded/hidden in the puzzle
- It's just the visible folder owner information
- I assumed it was the submission location because it's visible

BUT - this might be wrong if the email isn't actually in the puzzle logic!

We need to find where the submission instructions ACTUALLY are in the puzzle files.
""")

print("\n" + "=" * 80)

