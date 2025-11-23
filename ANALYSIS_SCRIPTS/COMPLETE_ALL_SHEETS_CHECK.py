#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
COMPLETE CHECK - ALL SHEETS - NO STONE UNTURNED
Check every cell, every sheet, find submission instructions
"""

import openpyxl
import binascii
import base64
import re

def decode_hex(hex_str):
    try:
        hex_clean = hex_str.replace(' ', '').replace('0x', '').replace('0X', '').replace('\n', '').replace('\t', '')
        decoded = binascii.unhexlify(hex_clean)
        return decoded.decode('utf-8', errors='ignore')
    except:
        return None

def find_urls(text):
    if not isinstance(text, str):
        return []
    url_pattern = r'https?://[^\s<>"{}|\\^`\[\]]+'
    return re.findall(url_pattern, text)

def find_emails(text):
    if not isinstance(text, str):
        return []
    email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
    return re.findall(email_pattern, text)

print("=" * 80)
print("COMPLETE CHECK - ALL SHEETS")
print("=" * 80)

wb = openpyxl.load_workbook('Northern Forest Disappearances - 2024 (1).xlsx')

print(f"\nSHEETS: {wb.sheetnames}\n")

all_important = []

for sheet_name in wb.sheetnames:
    print("=" * 80)
    print(f"SHEET: {sheet_name}")
    print("=" * 80)
    
    ws = wb[sheet_name]
    
    print(f"\nChecking all {ws.max_row} rows x {ws.max_column} columns...\n")
    
    for row_idx in range(1, ws.max_row + 1):
        for col_idx in range(1, ws.max_column + 1):
            cell = ws.cell(row=row_idx, column=col_idx)
            
            if cell.value is None:
                continue
            
            cell_value = str(cell.value).strip()
            cell_coord = cell.coordinate
            
            # Check raw value
            urls = find_urls(cell_value)
            emails = find_emails(cell_value)
            
            # Try hex
            hex_clean = cell_value.replace(' ', '').replace('0x', '').replace('0X', '').replace('\n', '').replace('\t', '')
            hex_decoded = None
            if len(hex_clean) > 4 and all(c in '0123456789abcdefABCDEF' for c in hex_clean) and len(hex_clean) % 2 == 0:
                hex_decoded = decode_hex(cell_value)
                if hex_decoded:
                    urls.extend(find_urls(hex_decoded))
                    emails.extend(find_emails(hex_decoded))
            
            if urls or emails:
                info = {
                    'sheet': sheet_name,
                    'cell': cell_coord,
                    'raw': cell_value[:100],
                    'hex_decoded': hex_decoded[:100] if hex_decoded else None,
                    'urls': urls,
                    'emails': emails
                }
                all_important.append(info)
                
                print(f"[FOUND] {cell_coord}:")
                print(f"  Raw: {cell_value[:80]}...")
                if hex_decoded:
                    print(f"  Hex decoded: {hex_decoded[:80]}...")
                if urls:
                    for url in urls:
                        print(f"  URL: {url}")
                if emails:
                    for email in emails:
                        print(f"  EMAIL: {email}")
                print()

print("=" * 80)
print("SUMMARY OF ALL FINDINGS")
print("=" * 80)

if all_important:
    print(f"\nFound {len(all_important)} cells with URLs/emails:\n")
    for item in all_important:
        print(f"{item['sheet']} - {item['cell']}:")
        if item['urls']:
            for url in item['urls']:
                print(f"  URL: {url}")
        if item['emails']:
            for email in item['emails']:
                print(f"  EMAIL: {email}")
        print()
else:
    print("\nNo URLs or emails found in raw or decoded values.")

# Check known combination: E17 + E29 + E38
print("=" * 80)
print("CHECKING KNOWN COMBINATION: E17 + E29 + E38")
print("=" * 80)

if "List of Disappearances" in wb.sheetnames:
    ws = wb["List of Disappearances"]
    
    e17 = ws['E17'].value
    e29 = ws['E29'].value
    e38 = ws['E38'].value
    
    if e17 and e29 and e38:
        e17_hex = decode_hex(str(e17))
        e29_hex = decode_hex(str(e29))
        e38_hex = decode_hex(str(e38))
        
        if e17_hex and e29_hex and e38_hex:
            combined = e17_hex + e29_hex + e38_hex
            print(f"\nE17: {e17_hex}")
            print(f"E29: {e29_hex}")
            print(f"E38: {e38_hex}")
            print(f"\nCOMBINED: {combined}")
            
            urls = find_urls(combined)
            if urls:
                print(f"\n[COMPLETE URL FOUND]: {urls[0]}")

print("\n" + "=" * 80)
print("CHECKING ALL COLUMNS FOR HEX PATTERNS")
print("=" * 80)

# Check all columns in List of Disappearances
if "List of Disappearances" in wb.sheetnames:
    ws = wb["List of Disappearances"]
    
    for col_letter in ['A', 'B', 'C', 'D', 'E', 'F', 'G']:
        print(f"\nColumn {col_letter} hex values:")
        found_any = False
        for row in range(1, ws.max_row + 1):
            cell = ws[f'{col_letter}{row}']
            if cell.value:
                cell_value = str(cell.value).strip()
                hex_clean = cell_value.replace(' ', '').replace('0x', '').replace('0X', '')
                if len(hex_clean) > 4 and all(c in '0123456789abcdefABCDEF' for c in hex_clean) and len(hex_clean) % 2 == 0:
                    decoded = decode_hex(cell_value)
                    if decoded and len(decoded) > 3:
                        found_any = True
                        urls = find_urls(decoded)
                        emails = find_emails(decoded)
                        print(f"  {col_letter}{row}: {decoded[:60]}...", end='')
                        if urls:
                            print(f" [URL: {urls[0]}]", end='')
                        if emails:
                            print(f" [EMAIL: {emails[0]}]", end='')
                        print()
        if not found_any:
            print("  None found")

print("\n" + "=" * 80)
print("ANALYSIS COMPLETE!")
print("=" * 80)

