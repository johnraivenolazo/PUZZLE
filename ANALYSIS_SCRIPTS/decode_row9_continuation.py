#!/usr/bin/env python3
"""
DECODE ROW 9 CONTINUATION - Check ALL nearby rows
Row 9: "do you know which road leads" - incomplete!
Need to find continuation!
"""

import openpyxl
import os
import re
import binascii

print("=" * 80)
print("DECODING ROW 9 CONTINUATION - FIND COMPLETE MESSAGE!")
print("=" * 80)

xlsx_file = "Northern Forest Disappearances - 2024.xlsx"

if not os.path.exists(xlsx_file):
    print(f"ERROR: Spreadsheet not found: {xlsx_file}")
    exit()

wb = openpyxl.load_workbook(xlsx_file)
ws = wb["Camera Recovery"]

print(f"\nChecking Rows 5-15 for continuation...\n")

# Check multiple rows
for row_num in range(5, 16):
    cell = ws[f'B{row_num}']
    if cell.value:
        value = str(cell.value).strip()
        
        print(f"Row {row_num}: {value[:100]}...")
        
        # Check if hex
        hex_match = re.search(r'([0-9A-Fa-f]{20,})', value)
        if hex_match:
            hex_str = hex_match.group(1)
            even_hex = hex_str[:len(hex_str)//2*2]
            
            if len(even_hex) >= 20:
                try:
                    decoded = binascii.unhexlify(even_hex).decode('utf-8', errors='ignore')
                    
                    # Look for submission keywords
                    if any(kw in decoded.lower() for kw in ['submit', 'email', 'http', 'google', 'form', 'send', '@']):
                        print(f"\n*** FOUND IN Row {row_num}:")
                        print(f"   Decoded: {decoded[:300]}")
                        
                        # Extract URLs
                        urls = re.findall(r'https?://[^\s<>"{}|\\^`\[\]]+', decoded, re.IGNORECASE)
                        if urls:
                            print(f"   *** URLS: ***")
                            for url in urls:
                                print(f"      -> {url}")
                        
                        # Extract emails
                        emails = re.findall(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', decoded)
                        if emails:
                            print(f"   *** EMAILS: ***")
                            for email in emails:
                                print(f"      -> {email}")
                    
                    # Check if it completes "which road leads"
                    if 'which road leads' in decoded.lower() or 'road leads' in decoded.lower():
                        print(f"\n*** ROAD LEADS MENTION IN Row {row_num}:")
                        print(f"   Full decoded: {decoded[:300]}")
                
                except Exception as e:
                    pass

# Try combining multiple rows
print(f"\n" + "=" * 80)
print("TRYING TO COMBINE ROWS 9 + 10 + 11 + 12")
print("=" * 80)

combined_hex = ""
for row_num in range(9, 13):
    cell = ws[f'B{row_num}']
    if cell.value:
        value = str(cell.value).strip()
        hex_match = re.search(r'([0-9A-Fa-f]+)', value)
        if hex_match:
            hex_str = hex_match.group(1)
            combined_hex += hex_str
            print(f"Row {row_num} hex added: {len(hex_str)} chars")

if combined_hex:
    even_combined = combined_hex[:len(combined_hex)//2*2]
    if len(even_combined) >= 20:
        try:
            decoded = binascii.unhexlify(even_combined).decode('utf-8', errors='ignore')
            print(f"\n*** COMBINED DECODED:")
            print(f"   {decoded[:500]}")
            
            # Look for URLs/emails
            urls = re.findall(r'https?://[^\s<>"{}|\\^`\[\]]+', decoded, re.IGNORECASE)
            emails = re.findall(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', decoded)
            
            if urls:
                print(f"\n*** URLS IN COMBINED: ***")
                for url in urls:
                    print(f"   -> {url}")
            
            if emails:
                print(f"\n*** EMAILS IN COMBINED: ***")
                for email in emails:
                    print(f"   -> {email}")
            
            # Look for "which road leads to"
            if 'which road leads' in decoded.lower():
                match = re.search(r'which road leads to\s*(.+)', decoded, re.IGNORECASE)
                if match:
                    answer = match.group(1).strip()
                    print(f"\n*** COMPLETE ANSWER: 'which road leads to {answer}' ***")
        except Exception as e:
            print(f"Error decoding combined: {e}")

wb.close()

print("\n" + "=" * 80)

