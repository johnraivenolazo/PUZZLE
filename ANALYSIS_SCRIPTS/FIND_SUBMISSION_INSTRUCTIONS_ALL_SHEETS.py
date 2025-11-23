#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
FIND SUBMISSION INSTRUCTIONS IN ALL SHEETS
Check for keywords, emails, URLs, submission instructions
"""

import openpyxl
import binascii
import re

def decode_hex(hex_str):
    try:
        hex_clean = hex_str.replace(' ', '').replace('0x', '').replace('0X', '').replace('\n', '').replace('\t', '')
        decoded = binascii.unhexlify(hex_clean)
        return decoded.decode('utf-8', errors='ignore')
    except:
        return None

def find_keywords(text):
    keywords = ['submit', 'submission', 'instruction', 'email', 'contact', 'send', 
                'thedenisopen', 'elquilatan', 'neu.edu.ph', 'reference', 
                'form', 'google', 'drive', 'docs', 'road', 'leads', 'where']
    found = []
    if isinstance(text, str):
        text_lower = text.lower()
        for keyword in keywords:
            if keyword in text_lower:
                found.append(keyword)
    return found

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
print("FIND SUBMISSION INSTRUCTIONS - ALL SHEETS")
print("=" * 80)

wb = openpyxl.load_workbook('Northern Forest Disappearances - 2024 (1).xlsx')

all_findings = []

for sheet_name in wb.sheetnames:
    print(f"\n{'=' * 80}")
    print(f"SHEET: {sheet_name}")
    print(f"{'=' * 80}\n")
    
    ws = wb[sheet_name]
    
    for row_idx in range(1, ws.max_row + 1):
        for col_idx in range(1, ws.max_column + 1):
            cell = ws.cell(row=row_idx, column=col_idx)
            
            if cell.value is None:
                continue
            
            cell_value = str(cell.value).strip()
            cell_coord = cell.coordinate
            
            # Check raw text
            keywords = find_keywords(cell_value)
            urls = find_urls(cell_value)
            emails = find_emails(cell_value)
            
            # Try hex decode
            hex_clean = cell_value.replace(' ', '').replace('0x', '').replace('0X', '').replace('\n', '').replace('\t', '')
            hex_decoded = None
            if len(hex_clean) > 4 and all(c in '0123456789abcdefABCDEF' for c in hex_clean) and len(hex_clean) % 2 == 0:
                hex_decoded = decode_hex(cell_value)
                if hex_decoded:
                    keywords.extend(find_keywords(hex_decoded))
                    urls.extend(find_urls(hex_decoded))
                    emails.extend(find_emails(hex_decoded))
            
            if keywords or urls or emails:
                info = {
                    'sheet': sheet_name,
                    'cell': cell_coord,
                    'value': cell_value[:100],
                    'hex_decoded': hex_decoded[:100] if hex_decoded else None,
                    'keywords': keywords,
                    'urls': urls,
                    'emails': emails
                }
                all_findings.append(info)
                
                print(f"[FOUND] {cell_coord}:")
                try:
                    print(f"  Value: {cell_value[:100]}")
                except:
                    print(f"  Value: [Contains special characters]")
                if hex_decoded:
                    try:
                        print(f"  Hex decoded: {hex_decoded[:100]}")
                    except:
                        print(f"  Hex decoded: [Contains special characters]")
                if keywords:
                    print(f"  Keywords: {', '.join(set(keywords))}")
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

print(f"\nFound {len(all_findings)} cells with keywords/URLs/emails:\n")

for item in all_findings:
    print(f"{item['sheet']} - {item['cell']}:")
    if item['keywords']:
        print(f"  Keywords: {', '.join(set(item['keywords']))}")
    if item['urls']:
        for url in item['urls']:
            print(f"  URL: {url}")
    if item['emails']:
        for email in item['emails']:
            print(f"  EMAIL: {email}")
    print()

# Check Camera Recovery sheet specifically
print("=" * 80)
print("CAMERA RECOVERY SHEET - DETAILED CHECK")
print("=" * 80)

if "Camera Recovery" in wb.sheetnames:
    ws = wb["Camera Recovery"]
    print("\nAll cells in Camera Recovery:\n")
    for row_idx in range(1, ws.max_row + 1):
        for col_idx in range(1, ws.max_column + 1):
            cell = ws.cell(row=row_idx, column=col_idx)
            if cell.value:
                cell_value = str(cell.value).strip()
                print(f"  {cell.coordinate}: {cell_value[:150]}")

print("\n" + "=" * 80)
print("ANALYSIS COMPLETE!")
print("=" * 80)

