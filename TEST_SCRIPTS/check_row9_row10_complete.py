#!/usr/bin/env python3
"""
CHECK ROW 9 + ROW 10 TOGETHER
The incomplete "which road leads to" should be completed!
"""

import openpyxl
import os
import re
import binascii

print("=" * 80)
print("CHECKING ROW 9 + ROW 10 - FIND COMPLETE MESSAGE!")
print("=" * 80)

xlsx_file = "Northern Forest Disappearances - 2024.xlsx"

if not os.path.exists(xlsx_file):
    print(f"ERROR: Spreadsheet not found: {xlsx_file}")
    exit()

wb = openpyxl.load_workbook(xlsx_file)
ws = wb["Camera Recovery"]

# Get Row 9
row9_cell = ws['B9']
row9_value = str(row9_cell.value) if row9_cell.value else ""

# Get Row 10
row10_cell = ws['B10']
row10_value = str(row10_cell.value) if row10_cell.value else ""

print(f"\nRow 8: WHERE THE ROAD LEADS")
print(f"Row 9: {row9_value[:100]}...")
print(f"Row 10: {row10_value[:100]}...")

# Decode Row 9
print(f"\n" + "=" * 80)
print("DECODING ROW 9")
print("=" * 80)

# Extract hex from Row 9 (before corruption)
hex_match = re.search(r'^([0-9A-Fa-f]+)', row9_value)
if hex_match:
    hex_part = hex_match.group(1)
    # Make even length
    even_hex = hex_part[:len(hex_part)//2*2]
    
    if len(even_hex) >= 2:
        try:
            decoded9 = binascii.unhexlify(even_hex).decode('utf-8', errors='ignore')
            print(f"Decoded Row 9: {decoded9[:200]}")
            
            if 'which road leads to' in decoded9.lower():
                print(f"\n*** FOUND: 'which road leads to' ***")
                # Extract what comes after "to"
                match = re.search(r'which road leads to\s*(.+)', decoded9, re.IGNORECASE)
                if match:
                    after = match.group(1).strip()
                    print(f"\nAfter 'to': {after}")
                    if after:
                        print(f"*** THIS MIGHT BE SUBMISSION LOCATION! ***")
        except Exception as e:
            print(f"Error decoding Row 9: {e}")

# Check Row 10
print(f"\n" + "=" * 80)
print("CHECKING ROW 10")
print("=" * 80)

print(f"Row 10 value: {row10_value}")

# Check if Row 10 continues Row 9
hex_match10 = re.search(r'([0-9A-Fa-f]+)', row10_value)
if hex_match10:
    hex_part10 = hex_match10.group(1)
    even_hex10 = hex_part10[:len(hex_part10)//2*2]
    
    if len(even_hex10) >= 2:
        try:
            decoded10 = binascii.unhexlify(even_hex10).decode('utf-8', errors='ignore')
            print(f"Decoded Row 10: {decoded10[:200]}")
            
            # Check if it's URL/email
            if 'http' in decoded10.lower() or '@' in decoded10.lower():
                print(f"\n*** URL/EMAIL FOUND IN ROW 10! ***")
                print(f"    -> {decoded10}")
        except Exception as e:
            print(f"Error decoding Row 10: {e}")

# Try combining Row 9 + Row 10 hex
print(f"\n" + "=" * 80)
print("TRYING ROW 9 + ROW 10 COMBINED")
print("=" * 80)

hex_match9 = re.search(r'^([0-9A-Fa-f]+)', row9_value)
hex_match10 = re.search(r'([0-9A-Fa-f]+)', row10_value)

if hex_match9 and hex_match10:
    hex9 = hex_match9.group(1)
    hex10 = hex_match10.group(1)
    
    combined_hex = hex9 + hex10
    even_combined = combined_hex[:len(combined_hex)//2*2]
    
    if len(even_combined) >= 2:
        try:
            decoded_combined = binascii.unhexlify(even_combined).decode('utf-8', errors='ignore')
            print(f"Combined decoded: {decoded_combined[:300]}")
            
            # Look for URLs
            urls = re.findall(r'https?://[^\s<>"{}|\\^`\[\]]+', decoded_combined, re.IGNORECASE)
            if urls:
                print(f"\n*** URLS FOUND IN COMBINED! ***")
                for url in urls:
                    print(f"    -> {url}")
            
            # Look for emails
            emails = re.findall(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', decoded_combined)
            if emails:
                print(f"\n*** EMAILS FOUND IN COMBINED! ***")
                for email in emails:
                    print(f"    -> {email}")
            
            # Look for "which road leads to" with completion
            if 'which road leads' in decoded_combined.lower():
                print(f"\n*** FOUND 'which road leads' in combined! ***")
                # Extract everything after "which road leads to"
                match = re.search(r'which road leads to\s*(.+)', decoded_combined, re.IGNORECASE)
                if match:
                    answer = match.group(1).strip()
                    print(f"\n*** COMPLETE ANSWER: ***")
                    print(f"    -> {answer[:200]}")
                    if 'http' in answer.lower() or '@' in answer.lower():
                        print(f"    *** THIS IS SUBMISSION LOCATION! ***")
        
        except Exception as e:
            print(f"Error decoding combined: {e}")

# Check other rows too
print(f"\n" + "=" * 80)
print("CHECKING NEARBY ROWS (Row 8-12)")
print("=" * 80)

for row_num in range(8, 13):
    cell = ws[f'B{row_num}']
    if cell.value:
        value = str(cell.value)
        print(f"Row {row_num}: {value[:80]}...")
        
        # Check if it's hex
        hex_match = re.search(r'([0-9A-Fa-f]{20,})', value)
        if hex_match:
            hex_str = hex_match.group(1)
            even_hex = hex_str[:len(hex_str)//2*2]
            try:
                decoded = binascii.unhexlify(even_hex).decode('utf-8', errors='ignore')
                if 'http' in decoded.lower() or '@' in decoded.lower():
                    print(f"  -> DECODED: {decoded[:150]}")
            except:
                pass

wb.close()

print("\n" + "=" * 80)
print("SUMMARY")
print("=" * 80)
print("\nChecked Row 9 + Row 10 together")
print("Look for complete message: 'which road leads to [SUBMISSION LOCATION]'")

