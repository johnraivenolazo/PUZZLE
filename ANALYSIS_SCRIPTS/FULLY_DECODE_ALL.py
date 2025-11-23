#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
FULLY DECODE ALL - Decode EVERYTHING possible!
Hex, Base64, URL, LSB, everything!
"""

import os
import re
import binascii
import base64
import urllib.parse
import openpyxl
from PIL import Image
import numpy as np

print("=" * 80)
print("FULLY DECODE ALL - DECODE EVERYTHING!")
print("=" * 80)

all_decoded = []

# ============================================================================
# 1. DECODE ALL SPREADSHEET HEX DATA
# ============================================================================
print("\n" + "=" * 80)
print("1. DECODING ALL SPREADSHEET HEX DATA")
print("=" * 80)

xlsx_file = "Northern Forest Disappearances - 2024.xlsx"

if os.path.exists(xlsx_file):
    wb = openpyxl.load_workbook(xlsx_file)
    
    for sheet_name in wb.sheetnames:
        print(f"\n{'='*80}")
        print(f"SHEET: {sheet_name}")
        print(f"{'='*80}")
        
        ws = wb[sheet_name]
        
        for row in ws.iter_rows():
            for cell in row:
                if cell.value:
                    cell_value = str(cell.value).strip()
                    
                    # Check if hex
                    hex_match = re.match(r'^([0-9A-Fa-f]{20,})$', cell_value)
                    if hex_match:
                        hex_str = hex_match.group(1)
                        even_hex = hex_str[:len(hex_str)//2*2]
                        
                        if len(even_hex) >= 20:
                            try:
                                decoded = binascii.unhexlify(even_hex).decode('utf-8', errors='ignore')
                                
                                # Look for URLs/emails
                                urls = re.findall(r'https?://[^\s<>"{}|\\^`\[\]]+', decoded, re.IGNORECASE)
                                emails = re.findall(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', decoded)
                                
                                if urls or emails or any(kw in decoded.lower() for kw in ['submit', 'send', 'email', 'form', 'contact', 'road', 'leads']):
                                    print(f"\n*** {cell.coordinate}:")
                                    print(f"   Hex: {hex_str[:60]}...")
                                    print(f"   Decoded: {decoded[:300]}")
                                    
                                    if urls:
                                        for url in urls:
                                            print(f"   *** URL: {url} ***")
                                            all_decoded.append(('url', url, f'{sheet_name}_{cell.coordinate}'))
                                    
                                    if emails:
                                        for email in emails:
                                            print(f"   *** EMAIL: {email} ***")
                                            all_decoded.append(('email', email, f'{sheet_name}_{cell.coordinate}'))
                            except:
                                pass
                    
                    # Check for Base64
                    base64_match = re.match(r'^([A-Za-z0-9+/]{20,}={0,2})$', cell_value)
                    if base64_match:
                        try:
                            decoded = base64.b64decode(cell_value).decode('utf-8', errors='ignore')
                            if any(kw in decoded.lower() for kw in ['http', '@', 'submit', 'send']):
                                print(f"\n*** {cell.coordinate} (BASE64):")
                                print(f"   Decoded: {decoded[:300]}")
                                
                                urls = re.findall(r'https?://[^\s<>"{}|\\^`\[\]]+', decoded, re.IGNORECASE)
                                emails = re.findall(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', decoded)
                                
                                if urls:
                                    for url in urls:
                                        all_decoded.append(('url', url, f'{sheet_name}_{cell.coordinate}_base64'))
                                if emails:
                                    for email in emails:
                                        all_decoded.append(('email', email, f'{sheet_name}_{cell.coordinate}_base64'))
                        except:
                            pass

# ============================================================================
# 2. DECODE FILENAME - ALL METHODS
# ============================================================================
print("\n" + "=" * 80)
print("2. DECODING FILENAME: u8x31u98x11xx12")
print("=" * 80)

filename = "u8x31u98x11xx12"
print(f"\nFilename: {filename}")

# Method 1: URL decode
try:
    decoded_url = urllib.parse.unquote(filename)
    print(f"\nURL decoded: {decoded_url}")
    if decoded_url != filename and any(c.isprintable() for c in decoded_url):
        print(f"   *** DIFFERENT FROM ORIGINAL! ***")
except:
    pass

# Method 2: Extract numbers and try as hex
numbers = re.findall(r'\d+', filename)
print(f"\nNumbers: {numbers}")

# Try combining numbers as hex
for num in numbers:
    try:
        # Try as hex
        if len(num) >= 2:
            hex_str = num if all(c in '0123456789abcdefABCDEF' for c in num) else None
            if hex_str:
                even_hex = hex_str[:len(hex_str)//2*2]
                if len(even_hex) >= 2:
                    decoded = binascii.unhexlify(even_hex).decode('utf-8', errors='ignore')
                    if any(c.isprintable() for c in decoded):
                        print(f"   Number {num} as hex: {decoded}")
    except:
        pass

# Method 3: Remove u and x, try as hex
clean = filename.replace('u', '').replace('x', '')
print(f"\nCleaned (no u/x): {clean}")

if all(c in '0123456789abcdefABCDEF' for c in clean):
    try:
        even_hex = clean[:len(clean)//2*2]
        if len(even_hex) >= 2:
            decoded = binascii.unhexlify(even_hex).decode('utf-8', errors='ignore')
            if any(c.isprintable() for c in decoded):
                print(f"   As hex: {decoded}")
    except:
        pass

# Method 4: Try as Base64
try:
    decoded_b64 = base64.b64decode(filename + '==').decode('utf-8', errors='ignore')
    if any(c.isprintable() for c in decoded_b64):
        print(f"\nBase64 decoded: {decoded_b64}")
except:
    pass

# ============================================================================
# 3. DECODE REFERENCE NUMBER
# ============================================================================
print("\n" + "=" * 80)
print("3. DECODING REFERENCE NUMBER: H1D-D17-D29-D38-D3N_")
print("=" * 80)

ref_num = "H1D-D17-D29-D38-D3N_"
print(f"\nReference number: {ref_num}")

parts = ref_num.split('-')
print(f"\nParts: {parts}")

for part in parts:
    # Try each part as hex
    hex_chars = ''.join([c for c in part if c in '0123456789abcdefABCDEF'])
    if len(hex_chars) >= 2:
        try:
            even_hex = hex_chars[:len(hex_chars)//2*2]
            decoded = binascii.unhexlify(even_hex).decode('utf-8', errors='ignore')
            if any(c.isprintable() for c in decoded):
                print(f"   {part} -> {decoded}")
        except:
            pass

# ============================================================================
# 4. DECODE ANIMAL ORDER CODE
# ============================================================================
print("\n" + "=" * 80)
print("4. DECODING ANIMAL ORDER CODE")
print("=" * 80)

animals = ["Hawk", "Fox", "Wolf", "Boar", "Serpent", "Observer"]
first_letters = [a[0] for a in animals]
animal_code = ''.join(first_letters)

print(f"\nAnimals: {animals}")
print(f"First letters: {first_letters}")
print(f"Code: {animal_code}")

# Try as email
print(f"\nAs email: {animal_code.lower()}@neu.edu.ph")
all_decoded.append(('email', f'{animal_code.lower()}@neu.edu.ph', 'animal_order'))

# Try first 5
animal_code_5 = ''.join(first_letters[:5])
print(f"First 5: {animal_code_5}")
print(f"As email: {animal_code_5.lower()}@neu.edu.ph")
all_decoded.append(('email', f'{animal_code_5.lower()}@neu.edu.ph', 'animal_order_5'))

# Try as hex
if all(c in '0123456789abcdefABCDEF' for c in animal_code):
    try:
        even_hex = animal_code[:len(animal_code)//2*2]
        decoded = binascii.unhexlify(even_hex).decode('utf-8', errors='ignore')
        print(f"\nAs hex decoded: {decoded}")
    except:
        pass

# ============================================================================
# 5. DECODE ALL IMAGE LSB - LONGER EXTRACTION
# ============================================================================
print("\n" + "=" * 80)
print("5. DECODING ALL IMAGE LSB - FULL EXTRACTION")
print("=" * 80)

image_file = "u8x31u98x11xx12.png"

if os.path.exists(image_file):
    img = Image.open(image_file)
    img_array = np.array(img)
    
    print(f"\nImage: {image_file}, Size: {img_array.shape}")
    
    # Extract LSB from ALL pixels
    for channel_idx in range(min(4, img_array.shape[2] if len(img_array.shape) == 3 else 1)):
        if len(img_array.shape) == 3:
            channel_data = img_array[:, :, channel_idx]
        else:
            channel_data = img_array
        
        lsb = channel_data & 1
        # Extract ALL bits
        lsb_string = ''.join(map(str, lsb.flatten()))
        
        # Convert to bytes
        bytes_data = []
        for i in range(0, len(lsb_string) - 7, 8):
            byte_str = lsb_string[i:i+8]
            if len(byte_str) == 8:
                byte_val = int(byte_str, 2)
                bytes_data.append(byte_val)
        
        # Extract ASCII text (first 50000 bytes)
        text = ''.join([chr(b) if 32 <= b < 127 else '.' for b in bytes_data[:50000]])
        
        # Look for URLs
        urls = re.findall(r'https?://[^\s<>"{}|\\^`\[\]]{15,}', text, re.IGNORECASE)
        if urls:
            print(f"\n*** URLS IN Channel {channel_idx}: ***")
            for url in set(urls):
                print(f"   -> {url}")
                all_decoded.append(('url', url, f'image_channel_{channel_idx}'))
        
        # Look for emails
        emails = re.findall(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', text)
        clean_emails = [e for e in set(emails) if e.count('@') == 1 and '.' in e.split('@')[1] and len(e.split('@')[0]) > 2]
        if clean_emails:
            print(f"\n*** EMAILS IN Channel {channel_idx}: ***")
            for email in clean_emails:
                print(f"   -> {email}")
                all_decoded.append(('email', email, f'image_channel_{channel_idx}'))
        
        # Look for submission keywords
        if any(kw in text.lower() for kw in ['submit', 'submission', 'send to', 'email to', 'contact']):
            print(f"\n*** SUBMISSION KEYWORDS IN Channel {channel_idx} ***")
            for match in re.finditer(r'.{0,100}(?:submit|submission|send to|email to|contact).{0,100}', text, re.IGNORECASE):
                context = match.group(0)
                if 'http' in context.lower() or '@' in context:
                    print(f"   -> {context[:200]}")

# ============================================================================
# 6. DECODE JOURNAL [REDACTED] - TRY ALL METHODS
# ============================================================================
print("\n" + "=" * 80)
print("6. DECODING JOURNAL [REDACTED] - ALL METHODS")
print("=" * 80)

journal_file = "BRN_OBS47_Journal_Kessler_EXTRACTED.txt"

if os.path.exists(journal_file):
    with open(journal_file, 'r', encoding='utf-8', errors='ignore') as f:
        content = f.read()
    
    # Find [REDACTED] section
    redacted_match = re.search(r'(.{200})\[REDACTED\](.{200})', content, re.DOTALL)
    if redacted_match:
        before = redacted_match.group(1)
        after = redacted_match.group(2)
        
        # Extract text between "words" and "Day"
        split_match = re.search(r'words[:\s]+(.+?)\s+Day', content, re.DOTALL | re.IGNORECASE)
        if split_match:
            between_words = split_match.group(1).strip()
            print(f"\nBetween 'words' and 'Day': {between_words[:200]}")
            
            # Try decoding as hex
            hex_match = re.search(r'([0-9A-Fa-f]{20,})', between_words)
            if hex_match:
                hex_str = hex_match.group(1)
                even_hex = hex_str[:len(hex_str)//2*2]
                try:
                    decoded = binascii.unhexlify(even_hex).decode('utf-8', errors='ignore')
                    print(f"\n   Hex decoded: {decoded[:200]}")
                    
                    urls = re.findall(r'https?://[^\s<>"{}|\\^`\[\]]+', decoded, re.IGNORECASE)
                    emails = re.findall(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', decoded)
                    
                    if urls:
                        for url in urls:
                            print(f"   *** URL: {url} ***")
                            all_decoded.append(('url', url, 'journal_redacted'))
                    if emails:
                        for email in emails:
                            print(f"   *** EMAIL: {email} ***")
                            all_decoded.append(('email', email, 'journal_redacted'))
                except:
                    pass

# ============================================================================
# SUMMARY
# ============================================================================
print("\n" + "=" * 80)
print("SUMMARY - ALL DECODED FINDINGS")
print("=" * 80)

if all_decoded:
    print(f"\n*** FOUND {len(all_decoded)} DECODED ITEMS: ***\n")
    
    urls = [d for d in all_decoded if d[0] == 'url']
    emails = [d for d in all_decoded if d[0] == 'email']
    
    if urls:
        print(f"URLS ({len(urls)}):")
        for url in set([u[1] for u in urls]):
            print(f"  -> {url}")
    
    if emails:
        print(f"\nEMAILS ({len(emails)}):")
        for email in set([e[1] for e in emails]):
            print(f"  -> {email}")
else:
    print("\nNo URLs or emails found in decoded data")

print("\n" + "=" * 80)

try:
    wb.close()
except:
    pass

