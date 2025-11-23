#!/usr/bin/env python3
"""
ULTIMATE ANALYSIS - FIND SUBMISSION INSTRUCTIONS IN ALL SHEETS
Check every cell, every combination, every pattern
"""

import openpyxl
import binascii
import base64
import re

def decode_hex(hex_str):
    """Try to decode hex string"""
    try:
        hex_clean = hex_str.replace(' ', '').replace('0x', '').replace('0X', '').replace('\n', '').replace('\t', '')
        decoded = binascii.unhexlify(hex_clean)
        return decoded.decode('utf-8', errors='ignore')
    except:
        return None

def decode_base64(b64_str):
    """Try to decode base64 string"""
    try:
        padding = len(b64_str) % 4
        if padding:
            b64_str += '=' * (4 - padding)
        decoded = binascii.a2b_base64(b64_str)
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

def find_submission_keywords(text):
    """Find submission-related keywords"""
    if not isinstance(text, str):
        return []
    keywords = ['submit', 'submission', 'instruction', 'email', 'form', 'contact', 
                'send', 'submission', 'thedenisopen', 'elquilatan', 'neu.edu.ph',
                'reference', 'road', 'leads', 'where']
    found = []
    text_lower = text.lower()
    for keyword in keywords:
        if keyword in text_lower:
            found.append(keyword)
    return found

print("=" * 80)
print("ULTIMATE ANALYSIS - FIND SUBMISSION INSTRUCTIONS")
print("CHECKING ALL SHEETS, ALL CELLS, ALL COMBINATIONS")
print("=" * 80)

wb = openpyxl.load_workbook('Northern Forest Disappearances - 2024 (1).xlsx')

all_findings = []

# Analyze each sheet completely
for sheet_name in wb.sheetnames:
    print(f"\n{'=' * 80}")
    print(f"SHEET: {sheet_name}")
    print(f"{'=' * 80}")
    
    ws = wb[sheet_name]
    
            print(f"\nCHECKING ALL CELLS IN {sheet_name}...")
    
    # Check EVERY cell
    for row_idx in range(1, ws.max_row + 1):
        for col_idx in range(1, ws.max_column + 1):
            cell = ws.cell(row=row_idx, column=col_idx)
            
            if cell.value is None:
                continue
            
            cell_value = str(cell.value).strip()
            cell_coord = cell.coordinate
            
            # Check raw value for URLs/emails
            urls = find_urls(cell_value)
            emails = find_emails(cell_value)
            keywords = find_submission_keywords(cell_value)
            
            if urls or emails or keywords:
                finding = {
                    'sheet': sheet_name,
                    'cell': cell_coord,
                    'type': 'raw',
                    'value': cell_value,
                    'urls': urls,
                    'emails': emails,
                    'keywords': keywords
                }
                all_findings.append(finding)
                print(f"\n   [RAW VALUE] {cell_coord}:")
                print(f"      Value: {cell_value[:150]}...")
                if urls:
                    for url in urls:
                        print(f"      ✅ URL: {url}")
                if emails:
                    for email in emails:
                        print(f"      ✅ Email: {email}")
                if keywords:
                    print(f"      ✅ Keywords: {', '.join(keywords)}")
            
            # Try hex decoding
            hex_clean = cell_value.replace(' ', '').replace('0x', '').replace('0X', '').replace('\n', '').replace('\t', '')
            if len(hex_clean) > 4 and all(c in '0123456789abcdefABCDEF' for c in hex_clean) and len(hex_clean) % 2 == 0:
                decoded = decode_hex(cell_value)
                if decoded:
                    decoded_urls = find_urls(decoded)
                    decoded_emails = find_emails(decoded)
                    decoded_keywords = find_submission_keywords(decoded)
                    
                    if decoded_urls or decoded_emails or decoded_keywords:
                        finding = {
                            'sheet': sheet_name,
                            'cell': cell_coord,
                            'type': 'hex',
                            'hex': cell_value[:50] + '...' if len(cell_value) > 50 else cell_value,
                            'decoded': decoded,
                            'urls': decoded_urls,
                            'emails': decoded_emails,
                            'keywords': decoded_keywords
                        }
                        all_findings.append(finding)
                        print(f"\n   [HEX DECODED] {cell_coord}:")
                        print(f"      Hex: {cell_value[:80]}...")
                        print(f"      Decoded: {decoded[:200]}...")
                        if decoded_urls:
                            for url in decoded_urls:
                                print(f"      ✅ URL: {url}")
                        if decoded_emails:
                            for email in decoded_emails:
                                print(f"      ✅ Email: {email}")
                        if decoded_keywords:
                            print(f"      ✅ Keywords: {', '.join(decoded_keywords)}")
            
            # Try base64 decoding
            base64_clean = cell_value.replace(' ', '').replace('\n', '')
            if len(base64_clean) > 8 and all(c in 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/=' for c in base64_clean):
                decoded = decode_base64(cell_value)
                if decoded:
                    decoded_urls = find_urls(decoded)
                    decoded_emails = find_emails(decoded)
                    decoded_keywords = find_submission_keywords(decoded)
                    
                    if decoded_urls or decoded_emails or decoded_keywords:
                        finding = {
                            'sheet': sheet_name,
                            'cell': cell_coord,
                            'type': 'base64',
                            'base64': cell_value[:50] + '...' if len(cell_value) > 50 else cell_value,
                            'decoded': decoded,
                            'urls': decoded_urls,
                            'emails': decoded_emails,
                            'keywords': decoded_keywords
                        }
                        all_findings.append(finding)
                        print(f"\n   [BASE64 DECODED] {cell_coord}:")
                        print(f"      Base64: {cell_value[:80]}...")
                        print(f"      Decoded: {decoded[:200]}...")
                        if decoded_urls:
                            for url in decoded_urls:
                                print(f"      ✅ URL: {url}")
                        if decoded_emails:
                            for email in decoded_emails:
                                print(f"      ✅ Email: {email}")
                        if decoded_keywords:
                            print(f"      ✅ Keywords: {', '.join(decoded_keywords)}")

# Now try combining values across sheets
print(f"\n{'=' * 80}")
print("TRYING CROSS-SHEET COMBINATIONS")
print(f"{'=' * 80}")

# Get all hex decoded values
all_decoded = {}
for sheet_name in wb.sheetnames:
    ws = wb[sheet_name]
    all_decoded[sheet_name] = {}
    
    for row_idx in range(1, ws.max_row + 1):
        for col_idx in range(1, ws.max_column + 1):
            cell = ws.cell(row=row_idx, column=col_idx)
            if cell.value:
                cell_value = str(cell.value).strip()
                hex_clean = cell_value.replace(' ', '').replace('0x', '').replace('0X', '')
                if len(hex_clean) > 4 and all(c in '0123456789abcdefABCDEF' for c in hex_clean) and len(hex_clean) % 2 == 0:
                    decoded = decode_hex(cell_value)
                    if decoded:
                        all_decoded[sheet_name][cell.coordinate] = decoded

# Try combining Camera Recovery + Den 13
if "Camera Recovery" in all_decoded and "Den 13 Sighting Report" in all_decoded:
    print(f"\n📋 Trying Camera Recovery + Den 13 Sighting Report combinations:")
    for cr_cell, cr_decoded in all_decoded["Camera Recovery"].items():
        for den_cell, den_decoded in all_decoded["Den 13 Sighting Report"].items():
            combined = cr_decoded + den_decoded
            urls = find_urls(combined)
            emails = find_emails(combined)
            keywords = find_submission_keywords(combined)
            
            if urls or emails or keywords:
                print(f"\n   [COMBO] {cr_cell} + {den_cell}")
                print(f"      Combined: {combined[:200]}...")
                if urls:
                    for url in urls:
                        print(f"      ✅ URL: {url}")
                if emails:
                    for email in emails:
                        print(f"      ✅ Email: {email}")
                if keywords:
                    print(f"      ✅ Keywords: {', '.join(keywords)}")

# Try combining Forest Flora + Camera Recovery
if "Forest Flora Inventory" in all_decoded and "Camera Recovery" in all_decoded:
    print(f"\n📋 Trying Forest Flora Inventory + Camera Recovery combinations:")
    for ff_cell, ff_decoded in all_decoded["Forest Flora Inventory"].items():
        for cr_cell, cr_decoded in all_decoded["Camera Recovery"].items():
            combined = ff_decoded + cr_decoded
            urls = find_urls(combined)
            emails = find_emails(combined)
            keywords = find_submission_keywords(combined)
            
            if urls or emails or keywords:
                print(f"\n   [COMBO] {ff_cell} + {cr_cell}")
                print(f"      Combined: {combined[:200]}...")
                if urls:
                    for url in urls:
                        print(f"      ✅ URL: {url}")
                if emails:
                    for email in emails:
                        print(f"      ✅ Email: {email}")
                if keywords:
                    print(f"      ✅ Keywords: {', '.join(keywords)}")

# Summary of all important findings
print(f"\n{'=' * 80}")
print("📊 SUMMARY OF ALL IMPORTANT FINDINGS")
print(f"{'=' * 80}")

if all_findings:
    print(f"\n[FOUND] {len(all_findings)} important findings:")
    for i, finding in enumerate(all_findings, 1):
        print(f"\n   {i}. {finding['sheet']} - {finding['cell']} ({finding['type']}):")
        if 'decoded' in finding:
            print(f"      Decoded: {finding['decoded'][:150]}...")
        if finding['urls']:
            for url in finding['urls']:
                print(f"      [URL] {url}")
        if finding['emails']:
            for email in finding['emails']:
                print(f"      [EMAIL] {email}")
        if finding['keywords']:
            print(f"      [KEYWORDS] {', '.join(finding['keywords'])}")
else:
    print("\n[WARNING] No additional submission instructions found beyond what we already know.")

print(f"\n{'=' * 80}")
print("ULTIMATE ANALYSIS COMPLETE!")
print(f"{'=' * 80}")

