#!/usr/bin/env python3
"""
COMPLETE ANALYSIS OF ALL SHEETS IN NORTHERN FOREST DISAPPEARANCES
NO STONE UNTURNED - CHECK EVERYTHING
"""

import openpyxl
import binascii
import base64
import re
from urllib.parse import unquote

def decode_hex(hex_str):
    """Try to decode hex string"""
    try:
        # Remove spaces, remove 0x prefix if present
        hex_clean = hex_str.replace(' ', '').replace('0x', '').replace('0X', '')
        # Decode hex to bytes
        decoded = binascii.unhexlify(hex_clean)
        # Try to decode as UTF-8
        return decoded.decode('utf-8', errors='ignore')
    except:
        return None

def decode_base64(b64_str):
    """Try to decode base64 string"""
    try:
        # Add padding if needed
        padding = len(b64_str) % 4
        if padding:
            b64_str += '=' * (4 - padding)
        decoded = binascii.a2b_base64(b64_str)
        return decoded.decode('utf-8', errors='ignore')
    except:
        return None

def is_hex_string(text):
    """Check if text looks like hex"""
    if not isinstance(text, str):
        return False
    # Remove spaces and common prefixes
    cleaned = text.replace(' ', '').replace('0x', '').replace('0X', '')
    # Check if all characters are hex
    return len(cleaned) > 0 and all(c in '0123456789abcdefABCDEF' for c in cleaned) and len(cleaned) % 2 == 0

def is_base64_string(text):
    """Check if text looks like base64"""
    if not isinstance(text, str):
        return False
    # Base64 characters
    base64_chars = set('ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/=')
    cleaned = text.replace(' ', '').replace('\n', '')
    return len(cleaned) > 0 and all(c in base64_chars for c in cleaned) and len(cleaned) > 8

def find_urls(text):
    """Find URLs in text"""
    if not isinstance(text, str):
        return []
    # URL patterns
    url_pattern = r'https?://[^\s<>"{}|\\^`\[\]]+'
    return re.findall(url_pattern, text)

def find_emails(text):
    """Find emails in text"""
    if not isinstance(text, str):
        return []
    email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
    return re.findall(email_pattern, text)

print("=" * 80)
print("COMPLETE ANALYSIS - ALL SHEETS - NO STONE UNTURNED")
print("=" * 80)

wb = openpyxl.load_workbook('Northern Forest Disappearances - 2024 (1).xlsx')

print(f"\n📋 FOUND {len(wb.sheetnames)} SHEETS:")
for i, sheet_name in enumerate(wb.sheetnames, 1):
    print(f"   {i}. {sheet_name}")

all_findings = {
    'urls': [],
    'emails': [],
    'hex_decoded': [],
    'base64_decoded': [],
    'interesting_text': [],
    'all_cells': {}
}

# Analyze each sheet
for sheet_name in wb.sheetnames:
    print(f"\n{'=' * 80}")
    print(f"📄 SHEET: {sheet_name}")
    print(f"{'=' * 80}")
    
    ws = wb[sheet_name]
    
    # Get max dimensions
    max_row = ws.max_row
    max_col = ws.max_column
    
    print(f"\nDimensions: {max_row} rows x {max_col} columns")
    
    sheet_findings = {
        'urls': [],
        'emails': [],
        'hex_decoded': [],
        'base64_decoded': [],
        'interesting_text': []
    }
    
    # Check EVERY cell
    print(f"\n🔍 CHECKING ALL CELLS...")
    
    for row_idx in range(1, max_row + 1):
        for col_idx in range(1, max_col + 1):
            cell = ws.cell(row=row_idx, column=col_idx)
            
            # Skip empty cells
            if cell.value is None:
                continue
            
            cell_value = str(cell.value).strip()
            cell_coord = cell.coordinate
            
            # Store all non-empty cells
            if sheet_name not in all_findings['all_cells']:
                all_findings['all_cells'][sheet_name] = []
            all_findings['all_cells'][sheet_name].append({
                'cell': cell_coord,
                'value': cell_value
            })
            
            # Check for URLs
            urls = find_urls(cell_value)
            if urls:
                for url in urls:
                    finding = {
                        'sheet': sheet_name,
                        'cell': cell_coord,
                        'value': cell_value,
                        'url': url
                    }
                    sheet_findings['urls'].append(finding)
                    all_findings['urls'].append(finding)
                    print(f"\n   🌐 URL FOUND:")
                    print(f"      Sheet: {sheet_name}")
                    print(f"      Cell: {cell_coord}")
                    print(f"      Value: {cell_value[:100]}...")
                    print(f"      URL: {url}")
            
            # Check for emails
            emails = find_emails(cell_value)
            if emails:
                for email in emails:
                    finding = {
                        'sheet': sheet_name,
                        'cell': cell_coord,
                        'value': cell_value,
                        'email': email
                    }
                    sheet_findings['emails'].append(finding)
                    all_findings['emails'].append(finding)
                    print(f"\n   📧 EMAIL FOUND:")
                    print(f"      Sheet: {sheet_name}")
                    print(f"      Cell: {cell_coord}")
                    print(f"      Value: {cell_value[:100]}...")
                    print(f"      Email: {email}")
            
            # Check if it's hex
            if is_hex_string(cell_value):
                decoded = decode_hex(cell_value)
                if decoded:
                    finding = {
                        'sheet': sheet_name,
                        'cell': cell_coord,
                        'hex': cell_value[:50] + '...' if len(cell_value) > 50 else cell_value,
                        'decoded': decoded
                    }
                    sheet_findings['hex_decoded'].append(finding)
                    all_findings['hex_decoded'].append(finding)
                    
                    # Check decoded for URLs/emails
                    decoded_urls = find_urls(decoded)
                    decoded_emails = find_emails(decoded)
                    
                    if decoded_urls or decoded_emails:
                        print(f"\n   🔓 HEX DECODED (IMPORTANT!):")
                        print(f"      Sheet: {sheet_name}")
                        print(f"      Cell: {cell_coord}")
                        print(f"      Hex: {cell_value[:50]}...")
                        print(f"      Decoded: {decoded}")
                        if decoded_urls:
                            print(f"      URLs in decoded: {decoded_urls}")
                        if decoded_emails:
                            print(f"      Emails in decoded: {decoded_emails}")
                    else:
                        print(f"\n   🔓 HEX DECODED:")
                        print(f"      Sheet: {sheet_name}, Cell: {cell_coord}")
                        print(f"      Decoded: {decoded[:100]}...")
            
            # Check if it's base64
            if is_base64_string(cell_value):
                decoded = decode_base64(cell_value)
                if decoded:
                    finding = {
                        'sheet': sheet_name,
                        'cell': cell_coord,
                        'base64': cell_value[:50] + '...' if len(cell_value) > 50 else cell_value,
                        'decoded': decoded
                    }
                    sheet_findings['base64_decoded'].append(finding)
                    all_findings['base64_decoded'].append(finding)
                    print(f"\n   🔓 BASE64 DECODED:")
                    print(f"      Sheet: {sheet_name}, Cell: {cell_coord}")
                    print(f"      Decoded: {decoded[:100]}...")
            
            # Check for interesting keywords
            keywords = ['submit', 'instruction', 'email', 'form', 'google', 'drive', 'docs', 
                       'thedenisopen', 'reference', 'password', 'road', 'leads', 'contact']
            if any(keyword.lower() in cell_value.lower() for keyword in keywords):
                finding = {
                    'sheet': sheet_name,
                    'cell': cell_coord,
                    'value': cell_value
                }
                sheet_findings['interesting_text'].append(finding)
                all_findings['interesting_text'].append(finding)
                print(f"\n   ⚠️  INTERESTING TEXT:")
                print(f"      Sheet: {sheet_name}, Cell: {cell_coord}")
                print(f"      Value: {cell_value[:150]}...")
    
    # Print summary for this sheet
    print(f"\n{'─' * 80}")
    print(f"📊 SUMMARY FOR {sheet_name}:")
    print(f"   URLs: {len(sheet_findings['urls'])}")
    print(f"   Emails: {len(sheet_findings['emails'])}")
    print(f"   Hex decoded: {len(sheet_findings['hex_decoded'])}")
    print(f"   Base64 decoded: {len(sheet_findings['base64_decoded'])}")
    print(f"   Interesting text: {len(sheet_findings['interesting_text'])}")

# Print complete summary
print(f"\n{'=' * 80}")
print("🎯 COMPLETE SUMMARY - ALL SHEETS")
print(f"{'=' * 80}")

print(f"\n📊 TOTAL FINDINGS:")
print(f"   URLs: {len(all_findings['urls'])}")
print(f"   Emails: {len(all_findings['emails'])}")
print(f"   Hex decoded: {len(all_findings['hex_decoded'])}")
print(f"   Base64 decoded: {len(all_findings['base64_decoded'])}")
print(f"   Interesting text: {len(all_findings['interesting_text'])}")

# Print all URLs
if all_findings['urls']:
    print(f"\n{'=' * 80}")
    print("🌐 ALL URLs FOUND:")
    print(f"{'=' * 80}")
    for url_finding in all_findings['urls']:
        print(f"\n   Sheet: {url_finding['sheet']}")
        print(f"   Cell: {url_finding['cell']}")
        print(f"   URL: {url_finding['url']}")

# Print all emails
if all_findings['emails']:
    print(f"\n{'=' * 80}")
    print("📧 ALL EMAILS FOUND:")
    print(f"{'=' * 80}")
    for email_finding in all_findings['emails']:
        print(f"\n   Sheet: {email_finding['sheet']}")
        print(f"   Cell: {email_finding['cell']}")
        print(f"   Email: {email_finding['email']}")

# Print all hex decoded that contain URLs
print(f"\n{'=' * 80}")
print("🔓 HEX DECODED WITH URLs/EMAILS:")
print(f"{'=' * 80}")
for hex_finding in all_findings['hex_decoded']:
    decoded = hex_finding['decoded']
    urls = find_urls(decoded)
    emails = find_emails(decoded)
    if urls or emails:
        print(f"\n   Sheet: {hex_finding['sheet']}")
        print(f"   Cell: {hex_finding['cell']}")
        print(f"   Decoded: {decoded}")
        if urls:
            for url in urls:
                print(f"   URL: {url}")
        if emails:
            for email in emails:
                print(f"   Email: {email}")

# Print interesting text
if all_findings['interesting_text']:
    print(f"\n{'=' * 80}")
    print("⚠️  INTERESTING TEXT (Keywords found):")
    print(f"{'=' * 80}")
    for text_finding in all_findings['interesting_text'][:20]:  # Limit to first 20
        print(f"\n   Sheet: {text_finding['sheet']}")
        print(f"   Cell: {text_finding['cell']}")
        print(f"   Value: {text_finding['value'][:200]}...")

# Now check if we need to combine hex cells (like D17, D29, D38)
print(f"\n{'=' * 80}")
print("🔗 CHECKING FOR HEX COMBINATIONS (Like D17+D29+D38):")
print(f"{'=' * 80}")

# Check List of Disappearances for hex in column D
if "List of Disappearances" in wb.sheetnames:
    ws = wb["List of Disappearances"]
    print(f"\n📄 List of Disappearances - Column D hex values:")
    
    for row in range(1, ws.max_row + 1):
        cell = ws[f'D{row}']
        if cell.value and is_hex_string(str(cell.value)):
            hex_val = str(cell.value).replace(' ', '')
            decoded = decode_hex(hex_val)
            if decoded:
                print(f"   D{row}: {decoded}")

print(f"\n{'=' * 80}")
print("✅ COMPLETE ANALYSIS FINISHED - NO STONE UNTURNED!")
print(f"{'=' * 80}")

