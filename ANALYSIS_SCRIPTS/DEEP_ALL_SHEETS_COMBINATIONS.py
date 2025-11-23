#!/usr/bin/env python3
"""
DEEP ANALYSIS - CHECK ALL HEX COMBINATIONS ACROSS ALL SHEETS
Look for patterns, combinations, and hidden URLs
"""

import openpyxl
import binascii
import base64
import re
from urllib.parse import unquote

def decode_hex(hex_str):
    """Try to decode hex string"""
    try:
        hex_clean = hex_str.replace(' ', '').replace('0x', '').replace('0X', '').replace('\n', '').replace('\t', '')
        decoded = binascii.unhexlify(hex_clean)
        return decoded.decode('utf-8', errors='ignore')
    except:
        return None

def find_urls(text):
    """Find URLs in text"""
    if not isinstance(text, str):
        return []
    url_pattern = r'https?://[^\s<>"{}|\\^`\[\]]+'
    return re.findall(url_pattern, text)

def find_emails(text):
    """Find emails in text"""
    if not isinstance(text, str):
        return []
    email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
    return re.findall(email_pattern, text)

print("=" * 80)
print("DEEP ANALYSIS - ALL HEX COMBINATIONS ACROSS ALL SHEETS")
print("=" * 80)

wb = openpyxl.load_workbook('Northern Forest Disappearances - 2024 (1).xlsx')

all_hex_cells = {}
all_hex_decoded = {}

# Collect ALL hex data from ALL sheets
for sheet_name in wb.sheetnames:
    ws = wb[sheet_name]
    all_hex_cells[sheet_name] = []
    all_hex_decoded[sheet_name] = []
    
    print(f"\n📄 SHEET: {sheet_name}")
    print(f"{'─' * 80}")
    
    # Check ALL cells in this sheet
    for row_idx in range(1, ws.max_row + 1):
        for col_idx in range(1, ws.max_column + 1):
            cell = ws.cell(row=row_idx, column=col_idx)
            
            if cell.value is None:
                continue
            
            cell_value = str(cell.value).strip()
            
            # Check if it looks like hex
            hex_clean = cell_value.replace(' ', '').replace('0x', '').replace('0X', '').replace('\n', '').replace('\t', '')
            if len(hex_clean) > 4 and all(c in '0123456789abcdefABCDEF' for c in hex_clean) and len(hex_clean) % 2 == 0:
                decoded = decode_hex(cell_value)
                if decoded:
                    info = {
                        'cell': cell.coordinate,
                        'hex': cell_value[:100] + '...' if len(cell_value) > 100 else cell_value,
                        'decoded': decoded,
                        'row': row_idx,
                        'col': col_idx
                    }
                    all_hex_cells[sheet_name].append(info)
                    all_hex_decoded[sheet_name].append(info)
                    
                    # Check for URLs/emails
                    urls = find_urls(decoded)
                    emails = find_emails(decoded)
                    
                    if urls or emails:
                        print(f"\n   ⭐ HEX WITH URL/EMAIL FOUND:")
                        print(f"      Cell: {cell.coordinate}")
                        print(f"      Hex: {cell_value[:80]}...")
                        print(f"      Decoded: {decoded}")
                        if urls:
                            for url in urls:
                                print(f"      URL: {url}")
                        if emails:
                            for email in emails:
                                print(f"      Email: {email}")

# Now try combining hex from different cells
print(f"\n{'=' * 80}")
print("🔗 TRYING HEX COMBINATIONS")
print(f"{'=' * 80}")

# Known pattern: E17 + E29 + E38 from List of Disappearances
if "List of Disappearances" in all_hex_cells:
    print(f"\n📋 List of Disappearances - Known combinations:")
    
    hex_data = {}
    for info in all_hex_decoded["List of Disappearances"]:
        hex_data[info['cell']] = info
    
    # E17, E29, E38
    cells_to_check = ['E17', 'E29', 'E38']
    combined = ""
    for cell in cells_to_check:
        if cell in hex_data:
            combined += hex_data[cell]['decoded']
            print(f"   {cell}: {hex_data[cell]['decoded']}")
    
    if combined:
        print(f"\n   Combined: {combined}")
        urls = find_urls(combined)
        if urls:
            print(f"   ✅ URL FOUND IN COMBINED: {urls[0]}")
        emails = find_emails(combined)
        if emails:
            print(f"   ✅ EMAIL FOUND IN COMBINED: {emails[0]}")

# Try ALL combinations of hex in List of Disappearances column E
print(f"\n{'─' * 80}")
print("🔍 CHECKING ALL COLUMN E HEX VALUES IN LIST OF DISAPPEARANCES:")
print(f"{'─' * 80}")

if "List of Disappearances" in wb.sheetnames:
    ws = wb["List of Disappearances"]
    
    e_column_hex = []
    for row in range(1, ws.max_row + 1):
        cell = ws[f'E{row}']
        if cell.value:
            cell_value = str(cell.value).strip()
            hex_clean = cell_value.replace(' ', '').replace('0x', '').replace('0X', '')
            if len(hex_clean) > 4 and all(c in '0123456789abcdefABCDEF' for c in hex_clean) and len(hex_clean) % 2 == 0:
                decoded = decode_hex(cell_value)
                if decoded:
                    e_column_hex.append({
                        'cell': f'E{row}',
                        'row': row,
                        'hex': cell_value[:50],
                        'decoded': decoded
                    })
    
    print(f"\nFound {len(e_column_hex)} hex values in column E:")
    for item in e_column_hex:
        print(f"   {item['cell']} (Row {item['row']}): {item['decoded'][:80]}...")
        
        # Check each one for URLs
        urls = find_urls(item['decoded'])
        emails = find_emails(item['decoded'])
        if urls:
            print(f"      ✅ URL: {urls[0]}")
        if emails:
            print(f"      ✅ Email: {emails[0]}")

# Try combining adjacent rows
print(f"\n{'─' * 80}")
print("🔗 TRYING ADJACENT ROW COMBINATIONS IN COLUMN E:")
print(f"{'─' * 80}")

if e_column_hex:
    # Try combining rows 17-18-19, 29-30-31, 38-39-40, etc.
    for i in range(len(e_column_hex)):
        if i + 2 < len(e_column_hex):
            combo = e_column_hex[i]['decoded'] + e_column_hex[i+1]['decoded'] + e_column_hex[i+2]['decoded']
            urls = find_urls(combo)
            if urls:
                print(f"\n   ⭐ ADJACENT COMBO FOUND URL:")
                print(f"      Cells: {e_column_hex[i]['cell']} + {e_column_hex[i+1]['cell']} + {e_column_hex[i+2]['cell']}")
                print(f"      URL: {urls[0]}")

# Check column D in List of Disappearances
print(f"\n{'─' * 80}")
print("🔍 CHECKING COLUMN D IN LIST OF DISAPPEARANCES:")
print(f"{'─' * 80}")

if "List of Disappearances" in wb.sheetnames:
    ws = wb["List of Disappearances"]
    
    d_column_hex = []
    for row in range(1, ws.max_row + 1):
        cell = ws[f'D{row}']
        if cell.value:
            cell_value = str(cell.value).strip()
            hex_clean = cell_value.replace(' ', '').replace('0x', '').replace('0X', '')
            if len(hex_clean) > 4 and all(c in '0123456789abcdefABCDEF' for c in hex_clean) and len(hex_clean) % 2 == 0:
                decoded = decode_hex(cell_value)
                if decoded:
                    d_column_hex.append({
                        'cell': f'D{row}',
                        'row': row,
                        'hex': cell_value[:50],
                        'decoded': decoded
                    })
                    print(f"   D{row}: {decoded[:80]}...")
                    
                    urls = find_urls(decoded)
                    emails = find_emails(decoded)
                    if urls:
                        print(f"      ✅ URL: {urls[0]}")
                    if emails:
                        print(f"      ✅ Email: {emails[0]}")

# Check if combining D and E columns works
print(f"\n{'─' * 80}")
print("🔗 TRYING D + E COLUMN COMBINATIONS:")
print(f"{'─' * 80}")

if "List of Disappearances" in wb.sheetnames:
    ws = wb["List of Disappearances"]
    
    for row in range(1, min(ws.max_row + 1, 50)):
        d_cell = ws[f'D{row}']
        e_cell = ws[f'E{row}']
        
        if d_cell.value and e_cell.value:
            d_val = str(d_cell.value).strip()
            e_val = str(e_cell.value).strip()
            
            # Try decoding both as hex and combining
            d_decoded = decode_hex(d_val)
            e_decoded = decode_hex(e_val)
            
            if d_decoded and e_decoded:
                combined = d_decoded + e_decoded
                urls = find_urls(combined)
                emails = find_emails(combined)
                
                if urls or emails:
                    print(f"\n   ⭐ D{row} + E{row} COMBO:")
                    print(f"      Combined: {combined[:100]}...")
                    if urls:
                        print(f"      ✅ URL: {urls[0]}")
                    if emails:
                        print(f"      ✅ Email: {emails[0]}")

# Check other sheets for hex combinations
print(f"\n{'─' * 80}")
print("🔍 CHECKING OTHER SHEETS FOR HEX PATTERNS:")
print(f"{'─' * 80}")

for sheet_name in ["Forest Flora Inventory", "Camera Recovery", "Den 13 Sighting Report"]:
    if sheet_name in wb.sheetnames:
        ws = wb[sheet_name]
        print(f"\n📄 {sheet_name}:")
        
        sheet_hex = []
        for row_idx in range(1, ws.max_row + 1):
            for col_idx in range(1, ws.max_column + 1):
                cell = ws.cell(row=row_idx, column=col_idx)
                if cell.value:
                    cell_value = str(cell.value).strip()
                    hex_clean = cell_value.replace(' ', '').replace('0x', '').replace('0X', '')
                    if len(hex_clean) > 4 and all(c in '0123456789abcdefABCDEF' for c in hex_clean) and len(hex_clean) % 2 == 0:
                        decoded = decode_hex(cell_value)
                        if decoded:
                            sheet_hex.append({
                                'cell': cell.coordinate,
                                'decoded': decoded
                            })
        
        if sheet_hex:
            print(f"   Found {len(sheet_hex)} hex values:")
            for item in sheet_hex:
                print(f"      {item['cell']}: {item['decoded'][:60]}...")
                
                urls = find_urls(item['decoded'])
                emails = find_emails(item['decoded'])
                if urls:
                    print(f"         ✅ URL: {urls[0]}")
                if emails:
                    print(f"         ✅ Email: {emails[0]}")

print(f"\n{'=' * 80}")
print("✅ DEEP ANALYSIS COMPLETE!")
print(f"{'=' * 80}")

