#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
DECODE ALL HEX STRINGS IN SPREADSHEET
Find submission instructions
"""

import binascii
import csv
import openpyxl

print("=" * 80)
print("DECODE ALL HEX STRINGS IN SPREADSHEET")
print("=" * 80)

# Read CSV file
csv_file = "Northern Forest Disappearances - 2024 - List of Disappearances.csv"

print(f"\nReading CSV: {csv_file}")
print("=" * 80)

decoded_findings = []

with open(csv_file, 'r', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    for row_num, row in enumerate(reader, start=2):
        name = row['Name']
        ref_no = row['Reference No.']
        notes = row['Notes']
        
        # Try to decode as hex
        try:
            # Remove any whitespace
            hex_str = ref_no.strip()
            
            # Check if it looks like hex (only hex characters)
            if all(c in '0123456789ABCDEFabcdef' for c in hex_str):
                decoded = binascii.unhexlify(hex_str).decode('utf-8', errors='ignore')
                decoded_findings.append({
                    'row': row_num,
                    'name': name,
                    'hex': hex_str,
                    'decoded': decoded,
                    'notes': notes
                })
                print(f"\nRow {row_num}: {name}")
                print(f"  Notes: {notes}")
                print(f"  Hex: {hex_str[:50]}...")
                print(f"  Decoded: {decoded}")
        except (binascii.Error, ValueError):
            pass

print("\n" + "=" * 80)
print("CHECKING XLSX FILE FOR OTHER TABS")
print("=" * 80)

xlsx_file = "Northern Forest Disappearances - 2024.xlsx"

try:
    wb = openpyxl.load_workbook(xlsx_file)
    print(f"\nFound {len(wb.sheetnames)} tabs:")
    for sheet_name in wb.sheetnames:
        print(f"  - {sheet_name}")
        
        ws = wb[sheet_name]
        print(f"\n  Analyzing '{sheet_name}' sheet...")
        
        # Check all cells for hex strings or URLs
        for row in ws.iter_rows():
            for cell in row:
                if cell.value:
                    cell_value = str(cell.value)
                    # Check if it's a hex string
                    if len(cell_value) > 10 and all(c in '0123456789ABCDEFabcdef' for c in cell_value):
                        try:
                            decoded = binascii.unhexlify(cell_value).decode('utf-8', errors='ignore')
                            print(f"    Cell {cell.coordinate}: {decoded}")
                        except:
                            pass
                    # Check for URLs
                    if 'http' in cell_value.lower() or 'drive.google.com' in cell_value.lower():
                        print(f"    Cell {cell.coordinate}: {cell_value}")
    
    wb.close()
except Exception as e:
    print(f"Error reading XLSX: {e}")

print("\n" + "=" * 80)
print("SUMMARY OF DECODED FINDINGS")
print("=" * 80)

for finding in decoded_findings:
    print(f"\nRow {finding['row']}: {finding['name']}")
    print(f"  Decoded: {finding['decoded']}")
    if 'http' in finding['decoded'].lower() or 'drive' in finding['decoded'].lower():
        print(f"  ⭐⭐⭐ URL FOUND: {finding['decoded']}")

print("\n" + "=" * 80)

