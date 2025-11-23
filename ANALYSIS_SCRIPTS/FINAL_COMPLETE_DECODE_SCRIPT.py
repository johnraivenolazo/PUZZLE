#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
FINAL COMPLETE DECODE SCRIPT
Check EVERYTHING - spreadsheets, images, files
Decode all hex, base64, LSB, etc.
Find submission instructions!
"""

import os
import re
import binascii
import base64
import openpyxl
from PIL import Image
import numpy as np

print("=" * 80)
print("FINAL COMPLETE DECODE - CHECK EVERYTHING!")
print("=" * 80)

all_findings = []

# ============================================================================
# 1. CHECK SPREADSHEET - ALL SHEETS, ALL CELLS
# ============================================================================
print("\n" + "=" * 80)
print("1. CHECKING SPREADSHEET - ALL SHEETS, ALL CELLS")
print("=" * 80)

xlsx_file = "Northern Forest Disappearances - 2024.xlsx"

if os.path.exists(xlsx_file):
    wb = openpyxl.load_workbook(xlsx_file)
    
    for sheet_name in wb.sheetnames:
        print(f"\nSheet: {sheet_name}")
        ws = wb[sheet_name]
        
        # Check EVERY cell
        for row in ws.iter_rows():
            for cell in row:
                if cell.value:
                    cell_value = str(cell.value)
                    
                    # Check for hex
                    hex_match = re.search(r'([0-9A-Fa-f]{30,})', cell_value)
                    if hex_match:
                        hex_str = hex_match.group(1)
                        even_hex = hex_str[:len(hex_str)//2*2]
                        
                        try:
                            decoded = binascii.unhexlify(even_hex).decode('utf-8', errors='ignore')
                            
                            # Look for submission keywords
                            if any(kw in decoded.lower() for kw in ['submit', 'email', 'send', '@', 'http', 'google', 'form']):
                                print(f"\n*** FOUND IN {sheet_name} - Cell {cell.coordinate}:")
                                print(f"   Decoded: {decoded[:250]}")
                                
                                # Extract URLs/emails
                                urls = re.findall(r'https?://[^\s<>"{}|\\^`\[\]]+', decoded, re.IGNORECASE)
                                emails = re.findall(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', decoded)
                                
                                if urls:
                                    for url in urls:
                                        print(f"   *** URL: {url} ***")
                                        all_findings.append(('url', url, sheet_name, cell.coordinate))
                                
                                if emails:
                                    for email in emails:
                                        print(f"   *** EMAIL: {email} ***")
                                        all_findings.append(('email', email, sheet_name, cell.coordinate))
                            
                            # Check if completes "which road leads"
                            if 'which road leads' in decoded.lower():
                                match = re.search(r'which road leads to\s*(.+)', decoded, re.IGNORECASE)
                                if match:
                                    answer = match.group(1).strip()
                                    print(f"\n*** COMPLETE: 'which road leads to {answer}' ***")
                                    all_findings.append(('answer', answer, sheet_name, cell.coordinate))
                        except:
                            pass
                    
                    # Check for emails/URLs directly in cell
                    emails = re.findall(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', cell_value)
                    urls = re.findall(r'https?://[^\s<>"{}|\\^`\[\]]+', cell_value)
                    
                    if emails:
                        for email in emails:
                            print(f"\n*** EMAIL IN {sheet_name} - Cell {cell.coordinate}: {email} ***")
                            all_findings.append(('email', email, sheet_name, cell.coordinate))
                    
                    if urls:
                        for url in urls:
                            print(f"\n*** URL IN {sheet_name} - Cell {cell.coordinate}: {url} ***")
                            all_findings.append(('url', url, sheet_name, cell.coordinate))

# ============================================================================
# 2. CHECK ORIGINAL IMAGE - DEEP LSB EXTRACTION
# ============================================================================
print("\n" + "=" * 80)
print("2. CHECKING ORIGINAL IMAGE - DEEP LSB EXTRACTION")
print("=" * 80)

image_file = "u8x31u98x11xx12.png"

if os.path.exists(image_file):
    img = Image.open(image_file)
    img_array = np.array(img)
    
    print(f"\nImage: {image_file}, Size: {img_array.shape}")
    
    # Extract LSB from first 1 million bits (much longer!)
    for channel_idx in range(min(3, img_array.shape[2] if len(img_array.shape) == 3 else 1)):
        if len(img_array.shape) == 3:
            channel_data = img_array[:, :, channel_idx]
        else:
            channel_data = img_array
        
        lsb = channel_data & 1
        lsb_string = ''.join(map(str, lsb.flatten()[:1000000]))  # 1 million bits
        
        # Convert to bytes
        bytes_data = []
        for i in range(0, len(lsb_string) - 7, 8):
            byte_str = lsb_string[i:i+8]
            if len(byte_str) == 8:
                byte_val = int(byte_str, 2)
                bytes_data.append(byte_val)
        
        # Extract ASCII text (first 20000 bytes)
        text = ''.join([chr(b) if 32 <= b < 127 else '.' for b in bytes_data[:20000]])
        
        # Look for URLs
        urls = re.findall(r'https?://[^\s<>"{}|\\^`\[\]]{15,}', text, re.IGNORECASE)
        if urls:
            print(f"\n*** URLS IN Channel {channel_idx}: ***")
            for url in set(urls):
                print(f"   -> {url}")
                all_findings.append(('url', url, 'image', f'channel_{channel_idx}'))
        
        # Look for emails
        emails = re.findall(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', text)
        if emails:
            clean_emails = [e for e in set(emails) if e.count('@') == 1 and '.' in e.split('@')[1]]
            if clean_emails:
                print(f"\n*** EMAILS IN Channel {channel_idx}: ***")
                for email in clean_emails:
                    print(f"   -> {email}")
                    all_findings.append(('email', email, 'image', f'channel_{channel_idx}'))

# ============================================================================
# 3. CHECK FILENAME DECODING
# ============================================================================
print("\n" + "=" * 80)
print("3. CHECKING FILENAME DECODING")
print("=" * 80)

filename = "u8x31u98x11xx12"

print(f"\nFilename: {filename}")

# Try multiple decoding methods
# Remove 'u' and 'x' patterns
clean = filename.replace('u', '').replace('x', '')
print(f"Cleaned: {clean}")

if all(c in '0123456789abcdefABCDEF' for c in clean):
    try:
        even_hex = clean[:len(clean)//2*2]
        decoded = binascii.unhexlify(even_hex).decode('utf-8', errors='ignore')
        if any(c.isprintable() for c in decoded):
            print(f"\n*** HEX DECODED: {decoded} ***")
            if 'http' in decoded.lower() or '@' in decoded.lower():
                print(f"   *** MIGHT BE URL/EMAIL! ***")
    except:
        pass

# ============================================================================
# 4. CHECK JOURNAL FOR SUBMISSION KEYWORDS
# ============================================================================
print("\n" + "=" * 80)
print("4. CHECKING JOURNAL FOR SUBMISSION KEYWORDS")
print("=" * 80)

journal_files = [
    "BRN_OBS47_Journal_Kessler_EXTRACTED.txt",
    "BRN_OBS47_Journal_Kessler.docx",
]

for journal_file in journal_files:
    if os.path.exists(journal_file):
        print(f"\n{journal_file}:")
        
        try:
            with open(journal_file, 'r', encoding='utf-8', errors='ignore') as f:
                content = f.read()
            
            # Look for emails/URLs
            urls = re.findall(r'https?://[^\s<>"{}|\\^`\[\]]+', content, re.IGNORECASE)
            emails = re.findall(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', content)
            
            if urls:
                print(f"\n*** URLS IN JOURNAL: ***")
                for url in set(urls):
                    print(f"   -> {url}")
                    all_findings.append(('url', url, 'journal', journal_file))
            
            if emails:
                print(f"\n*** EMAILS IN JOURNAL: ***")
                for email in set(emails):
                    print(f"   -> {email}")
                    all_findings.append(('email', email, 'journal', journal_file))
            
            # Look for submission keywords with context
            submission_keywords = ['submit', 'send', 'email', 'form', 'contact', 'where to', 'how to']
            for keyword in submission_keywords:
                matches = list(re.finditer(rf'.{{0,100}}{re.escape(keyword)}.{{0,100}}', content, re.IGNORECASE))
                for match in matches[:3]:
                    context = match.group(0)
                    if any(kw in context.lower() for kw in ['thedenisopen', 'solution', 'code', 'answer']):
                        print(f"\n*** SUBMISSION KEYWORD '{keyword}' NEAR SOLUTION: ***")
                        print(f"   {context[:200]}")
        
        except Exception as e:
            print(f"Error: {e}")

# ============================================================================
# SUMMARY
# ============================================================================
print("\n" + "=" * 80)
print("SUMMARY - ALL FINDINGS")
print("=" * 80)

if all_findings:
    print(f"\nFound {len(all_findings)} potential submission locations:")
    for i, (type_finding, value, source, location) in enumerate(all_findings, 1):
        print(f"\n{i}. {type_finding.upper()}: {value}")
        print(f"   Source: {source}, Location: {location}")
else:
    print("\nNo URLs or emails found in files")

print("\n" + "=" * 80)
print("NEXT STEPS:")
print("=" * 80)

print("""
1. If URLs/emails found above, try those for submission
2. If nothing found, submit "thedenisopen" to form and check confirmation
3. The instructions should appear once puzzle is solved correctly
""")

print("\n" + "=" * 80)

try:
    wb.close()
except:
    pass

