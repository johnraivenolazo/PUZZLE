#!/usr/bin/env python3
"""
ULTRA DEEP ANALYSIS - Check EVERYTHING thoroughly
Focus on finding submission instructions!
"""

import os
import re
import binascii
import base64
from PIL import Image
import numpy as np
import openpyxl

print("=" * 80)
print("ULTRA DEEP ANALYSIS - FIND SUBMISSION INSTRUCTIONS!")
print("=" * 80)

# ============================================================================
# 1. DEEP CHECK CAMERA RECOVERY - ALL ROWS
# ============================================================================
print("\n" + "=" * 80)
print("1. DEEP CHECK CAMERA RECOVERY - ALL ROWS")
print("=" * 80)

xlsx_file = "Northern Forest Disappearances - 2024.xlsx"

if os.path.exists(xlsx_file):
    wb = openpyxl.load_workbook(xlsx_file)
    ws = wb["Camera Recovery"]
    
    print(f"\nChecking ALL rows in Camera Recovery sheet...\n")
    
    # Get ALL rows
    all_rows_data = []
    for row in ws.iter_rows(min_row=1, max_row=ws.max_row):
        row_data = []
        for cell in row:
            if cell.value:
                row_data.append(str(cell.value).strip())
        if row_data:
            all_rows_data.append((row[0].row, row_data))
            if row[0].row <= 15:  # Print first 15 rows
                print(f"Row {row[0].row}: {' | '.join(row_data)}")
    
    # Check for hex patterns in ALL rows
    print(f"\n" + "-" * 80)
    print("DECODING ALL HEX IN CAMERA RECOVERY")
    print("-" * 80)
    
    for row_num, row_data in all_rows_data:
        for cell_idx, cell_value in enumerate(row_data):
            # Check if hex
            hex_match = re.search(r'([0-9A-Fa-f]{30,})', cell_value)
            if hex_match:
                hex_str = hex_match.group(1)
                even_hex = hex_str[:len(hex_str)//2*2]
                
                if len(even_hex) >= 20:
                    try:
                        decoded = binascii.unhexlify(even_hex).decode('utf-8', errors='ignore')
                        
                        # Look for submission keywords
                        if any(kw in decoded.lower() for kw in ['submit', 'email', 'http', 'google', 'form', 'send', '@', 'which road leads']):
                            print(f"\n*** FOUND IN Row {row_num}, Column {cell_idx+1}:")
                            print(f"   Hex: {hex_str[:80]}...")
                            print(f"   Decoded: {decoded[:300]}")
                            
                            # Extract URLs/emails
                            urls = re.findall(r'https?://[^\s<>"{}|\\^`\[\]]+', decoded, re.IGNORECASE)
                            emails = re.findall(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', decoded)
                            
                            if urls:
                                print(f"   *** URLS: ***")
                                for url in urls:
                                    print(f"      -> {url}")
                            
                            if emails:
                                print(f"   *** EMAILS: ***")
                                for email in emails:
                                    print(f"      -> {email}")
                            
                            # Check if it completes "which road leads"
                            if 'which road leads' in decoded.lower():
                                match = re.search(r'which road leads to\s*(.+)', decoded, re.IGNORECASE)
                                if match:
                                    answer = match.group(1).strip()
                                    print(f"   *** COMPLETE ANSWER: 'which road leads to {answer}' ***")
                    except:
                        pass
    
    # Try combining ALL hex rows
    print(f"\n" + "-" * 80)
    print("TRYING TO COMBINE ALL HEX ROWS IN CAMERA RECOVERY")
    print("-" * 80)
    
    all_hex = ""
    for row_num, row_data in all_rows_data:
        for cell_value in row_data:
            hex_match = re.search(r'([0-9A-Fa-f]+)', cell_value)
            if hex_match:
                all_hex += hex_match.group(1)
    
    if all_hex:
        even_all_hex = all_hex[:len(all_hex)//2*2]
        if len(even_all_hex) >= 50:
            try:
                decoded_all = binascii.unhexlify(even_all_hex).decode('utf-8', errors='ignore')
                
                # Look for URLs/emails
                urls = re.findall(r'https?://[^\s<>"{}|\\^`\[\]]+', decoded_all, re.IGNORECASE)
                emails = re.findall(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', decoded_all)
                
                if urls:
                    print(f"\n*** URLS IN COMBINED ALL ROWS: ***")
                    for url in set(urls):
                        print(f"   -> {url}")
                
                if emails:
                    print(f"\n*** EMAILS IN COMBINED ALL ROWS: ***")
                    for email in set(emails):
                        print(f"   -> {email}")
                
                # Look for submission instructions
                if 'which road leads' in decoded_all.lower():
                    match = re.search(r'which road leads to\s*(.+)', decoded_all, re.IGNORECASE)
                    if match:
                        answer = match.group(1).strip()
                        print(f"\n*** COMPLETE MESSAGE FOUND: ***")
                        print(f"   'which road leads to {answer}'")
                        print(f"   *** THIS MIGHT BE SUBMISSION LOCATION! ***")
            except Exception as e:
                print(f"Error decoding combined: {e}")

# ============================================================================
# 2. CHECK ALL SHEETS - EVERY CELL
# ============================================================================
print("\n" + "=" * 80)
print("2. CHECKING ALL SHEETS - EVERY CELL")
print("=" * 80)

if os.path.exists(xlsx_file):
    wb = openpyxl.load_workbook(xlsx_file)
    
    for sheet_name in wb.sheetnames:
        ws = wb[sheet_name]
        
        print(f"\n" + "-" * 80)
        print(f"SHEET: {sheet_name}")
        print("-" * 80)
        
        # Check every cell
        for row in ws.iter_rows():
            for cell in row:
                if cell.value:
                    cell_value = str(cell.value).strip()
                    
                    # Check if it contains submission keywords
                    if any(kw in cell_value.lower() for kw in ['submit', 'email', '@', 'send to', 'contact']):
                        print(f"\n*** SUBMISSION KEYWORD IN {cell.coordinate}:")
                        print(f"   -> {cell_value[:200]}")
                    
                    # Check if it looks like email
                    email_match = re.search(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', cell_value)
                    if email_match:
                        print(f"\n*** EMAIL IN {cell.coordinate}:")
                        print(f"   -> {email_match.group(0)}")
                    
                    # Check if it looks like URL
                    url_match = re.search(r'https?://[^\s<>"{}|\\^`\[\]]+', cell_value)
                    if url_match:
                        print(f"\n*** URL IN {cell.coordinate}:")
                        print(f"   -> {url_match.group(0)}")

# ============================================================================
# 3. EXTRACT MORE LSB FROM IMAGES - LONGER SEQUENCES
# ============================================================================
print("\n" + "=" * 80)
print("3. EXTRACTING MORE LSB FROM IMAGES - LONGER SEQUENCES")
print("=" * 80)

image_file = "u8x31u98x11xx12.png"

if os.path.exists(image_file):
    img = Image.open(image_file)
    img_array = np.array(img)
    
    print(f"\nImage: {image_file}")
    print(f"Size: {img_array.shape}")
    
    # Extract MUCH longer LSB sequences
    for channel_idx in range(min(4, img_array.shape[2] if len(img_array.shape) == 3 else 1)):
        if len(img_array.shape) == 3:
            channel_data = img_array[:, :, channel_idx]
        else:
            channel_data = img_array
        
        lsb = channel_data & 1
        # Extract 500,000 bits (much longer!)
        lsb_string = ''.join(map(str, lsb.flatten()[:500000]))
        
        # Convert to bytes
        bytes_data = []
        for i in range(0, len(lsb_string) - 7, 8):
            byte_str = lsb_string[i:i+8]
            if len(byte_str) == 8:
                byte_val = int(byte_str, 2)
                bytes_data.append(byte_val)
        
        # Extract ASCII text
        text = ''.join([chr(b) if 32 <= b < 127 else '.' for b in bytes_data[:10000]])
        
        # Look for URLs
        urls = re.findall(r'https?://[^\s<>"{}|\\^`\[\]]{15,}', text, re.IGNORECASE)
        if urls:
            print(f"\n*** URLS IN Channel {channel_idx}:")
            for url in set(urls):
                print(f"   -> {url}")
        
        # Look for emails
        emails = re.findall(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', text)
        if emails:
            print(f"\n*** EMAILS IN Channel {channel_idx}:")
            for email in set(emails):
                if email.count('@') == 1 and '.' in email.split('@')[1]:
                    print(f"   -> {email}")

# ============================================================================
# 4. CHECK JOURNAL [REDACTED] SECTION - EXTRACT COMPLETE TEXT
# ============================================================================
print("\n" + "=" * 80)
print("4. CHECKING JOURNAL [REDACTED] SECTION")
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
            
            # Find [REDACTED] and extract full context
            redacted_pattern = r'\[REDACTED\]|REDACTED'
            matches = list(re.finditer(redacted_pattern, content, re.IGNORECASE))
            
            if matches:
                print(f"\nFound {len(matches)} [REDACTED] sections")
                
                for i, match in enumerate(matches[:3], 1):
                    # Get wider context
                    start = max(0, match.start() - 500)
                    end = min(len(content), match.end() + 500)
                    context = content[start:end]
                    
                    print(f"\n[REDACTED] #{i} - Full context:")
                    print(f"{context[:800]}")
                    
                    # Check for submission keywords near [REDACTED]
                    if any(kw in context.lower() for kw in ['submit', 'email', 'send', 'form', 'contact', '@']):
                        print(f"\n*** SUBMISSION KEYWORD NEAR [REDACTED] #{i}! ***")
            
            # Extract everything around "thedenisopen" - wider context
            thedenisopen_matches = list(re.finditer(r'thedenisopen', content, re.IGNORECASE))
            
            if thedenisopen_matches:
                print(f"\nFound {len(thedenisopen_matches)} 'thedenisopen' mentions")
                
                for match in thedenisopen_matches:
                    # Get VERY wide context (500 chars before/after)
                    start = max(0, match.start() - 500)
                    end = min(len(content), match.end() + 500)
                    context = content[start:end]
                    
                    # Look for submission instructions in context
                    if any(kw in context.lower() for kw in ['submit', 'send', 'email', 'form', 'contact', '@', 'where', 'how']):
                        print(f"\n*** SUBMISSION CONTEXT AROUND 'thedenisopen': ***")
                        print(f"{context[:1000]}")
        
        except Exception as e:
            print(f"Error: {e}")

# ============================================================================
# 5. CHECK FILENAME - ALL DECODING METHODS
# ============================================================================
print("\n" + "=" * 80)
print("5. DECODING FILENAME - ALL METHODS")
print("=" * 80)

filename = "u8x31u98x11xx12"

print(f"\nFilename: {filename}")

# Try extracting parts
parts = filename.split('x')
print(f"\nSplit by 'x': {parts}")

# Try URL decoding each part
for i, part in enumerate(parts):
    if part:
        try:
            decoded = __import__('urllib.parse').unquote(f'%{part}')
            if decoded != f'%{part}':
                print(f"Part {i} URL decoded: {decoded}")
        except:
            pass

# Try hex decoding if all parts are hex
all_parts = ''.join(parts).replace('u', '').replace('x', '')
if all(c in '0123456789abcdefABCDEF' for c in all_parts):
    try:
        even_hex = all_parts[:len(all_parts)//2*2]
        decoded = binascii.unhexlify(even_hex).decode('utf-8', errors='ignore')
        if any(c.isprintable() for c in decoded):
            print(f"\nAll parts combined hex decoded: {decoded}")
    except:
        pass

# Close workbook if it exists
try:
    if 'wb' in locals() and wb is not None:
        wb.close()
except:
    pass

print("\n" + "=" * 80)
print("SUMMARY")
print("=" * 80)
print("\nChecked everything thoroughly!")
print("Look for any URLs, emails, or submission instructions above!")

print("\n" + "=" * 80)

