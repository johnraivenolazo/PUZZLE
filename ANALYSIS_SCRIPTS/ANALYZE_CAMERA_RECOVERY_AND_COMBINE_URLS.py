#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ANALYZE CAMERA RECOVERY TAB AND COMBINE URLS
Find the complete submission URL
"""

import openpyxl
import base64
import binascii

print("=" * 80)
print("ANALYZE CAMERA RECOVERY TAB AND COMBINE URLS")
print("=" * 80)

xlsx_file = "Northern Forest Disappearances - 2024.xlsx"

try:
    wb = openpyxl.load_workbook(xlsx_file)
    
    print("\n" + "=" * 80)
    print("CAMERA RECOVERY TAB - FULL ANALYSIS")
    print("=" * 80)
    
    if "Camera Recovery" in wb.sheetnames:
        ws = wb["Camera Recovery"]
        print("\nAll cells in Camera Recovery tab:")
        for row in ws.iter_rows():
            for cell in row:
                if cell.value:
                    coord = cell.coordinate
                    value = str(cell.value)
                    print(f"  {coord}: {value}")
                    
                    # Check if it's hex
                    if len(value) > 10 and all(c in '0123456789ABCDEFabcdef' for c in value):
                        try:
                            decoded = binascii.unhexlify(value).decode('utf-8', errors='ignore')
                            print(f"    → Decoded: {decoded}")
                        except:
                            pass
                    
                    # Check if it's Base64
                    try:
                        decoded_b64 = base64.b64decode(value).decode('utf-8', errors='ignore')
                        if decoded_b64.isprintable():
                            print(f"    → Base64 decoded: {decoded_b64}")
                    except:
                        pass
    
    print("\n" + "=" * 80)
    print("COMBINING URLS FROM ROWS 17 AND 38")
    print("=" * 80)
    
    # Row 17: https://drive.google.com/file/d/1Oea5K
    # Row 38: ou736XNKZdDtek4/view?usp=sharing
    
    url_part1 = "https://drive.google.com/file/d/1Oea5K"
    url_part2 = "ou736XNKZdDtek4/view?usp=sharing"
    
    # Try different combinations
    print(f"\nPart 1 (Row 17): {url_part1}")
    print(f"Part 2 (Row 38): {url_part2}")
    
    # Combination 1: Direct concatenation
    combined1 = url_part1 + url_part2
    print(f"\nCombination 1 (direct): {combined1}")
    
    # Combination 2: With slash
    combined2 = url_part1 + "/" + url_part2
    print(f"Combination 2 (with slash): {combined2}")
    
    # Check if Row 29 (B48) is part of the URL
    ws = wb["List of Disappearances"]
    row29_hex = ws['E29'].value
    if row29_hex:
        try:
            row29_decoded = binascii.unhexlify(str(row29_hex)).decode('utf-8', errors='ignore')
            print(f"\nRow 29 (B48) decoded: {row29_decoded}")
            print(f"  → Could this be part of the file ID?")
        except:
            pass
    
    print("\n" + "=" * 80)
    print("CHECKING FOR SUBMISSION INSTRUCTIONS")
    print("=" * 80)
    
    # Check all tabs for keywords
    keywords = ['submit', 'submission', 'email', 'send', 'solution', 'thedenisopen', 'instruction']
    
    for sheet_name in wb.sheetnames:
        ws = wb[sheet_name]
        print(f"\nChecking '{sheet_name}' for keywords...")
        for row in ws.iter_rows():
            for cell in row:
                if cell.value:
                    cell_value = str(cell.value).lower()
                    for keyword in keywords:
                        if keyword in cell_value:
                            print(f"  ⭐ Found '{keyword}' in {cell.coordinate}: {cell.value}")
    
    wb.close()
    
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()

print("\n" + "=" * 80)

