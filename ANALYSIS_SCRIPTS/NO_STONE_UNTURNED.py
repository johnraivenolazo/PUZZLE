#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
NO STONE UNTURNED - Check EVERYTHING
All possible info - metadata, hidden data, everything!
"""

import os
import re
import binascii
import base64
import openpyxl
from PIL import Image
from PIL.ExifTags import TAGS
import numpy as np

print("=" * 80)
print("NO STONE UNTURNED - CHECK EVERYTHING!")
print("=" * 80)

all_findings = []

# ============================================================================
# 1. IMAGE METADATA - ALL TYPES
# ============================================================================
print("\n" + "=" * 80)
print("1. CHECKING IMAGE METADATA - ALL TYPES")
print("=" * 80)

image_file = "u8x31u98x11xx12.png"

if os.path.exists(image_file):
    img = Image.open(image_file)
    
    print(f"\nImage: {image_file}")
    
    # EXIF data
    print("\nEXIF Data:")
    exifdata = img.getexif()
    if exifdata:
        for tag_id in exifdata:
            tag = TAGS.get(tag_id, tag_id)
            data = exifdata.get(tag_id)
            if data:
                data_str = str(data)
                if len(data_str) > 10:  # Only show substantial data
                    print(f"  {tag}: {data_str[:200]}")
                    
                    # Check for URLs/emails
                    urls = re.findall(r'https?://[^\s<>"{}|\\^`\[\]]+', data_str, re.IGNORECASE)
                    emails = re.findall(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', data_str)
                    
                    if urls:
                        for url in urls:
                            print(f"    *** URL IN EXIF: {url} ***")
                            all_findings.append(('url', url, 'image_exif'))
                    if emails:
                        for email in emails:
                            print(f"    *** EMAIL IN EXIF: {email} ***")
                            all_findings.append(('email', email, 'image_exif'))
    
    # XMP metadata
    print("\nXMP Metadata:")
    try:
        xmp = img.getxmp()
        if xmp:
            xmp_str = str(xmp)
            print(f"  XMP: {xmp_str[:500]}")
            
            # Check for URLs/emails
            urls = re.findall(r'https?://[^\s<>"{}|\\^`\[\]]+', xmp_str, re.IGNORECASE)
            emails = re.findall(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', xmp_str)
            
            if urls:
                for url in urls:
                    print(f"    *** URL IN XMP: {url} ***")
                    all_findings.append(('url', url, 'image_xmp'))
            if emails:
                for email in emails:
                    print(f"    *** EMAIL IN XMP: {email} ***")
                    all_findings.append(('email', email, 'image_xmp'))
            
            # Try Base64 decoding in XMP
            base64_patterns = re.findall(r'([A-Za-z0-9+/]{50,}={0,2})', xmp_str)
            for b64_str in base64_patterns[:5]:
                try:
                    decoded = base64.b64decode(b64_str).decode('utf-8', errors='ignore')
                    if 'http' in decoded.lower() or '@' in decoded.lower():
                        print(f"    *** BASE64 IN XMP DECODED: {decoded[:200]} ***")
                        
                        urls = re.findall(r'https?://[^\s<>"{}|\\^`\[\]]+', decoded, re.IGNORECASE)
                        emails = re.findall(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', decoded)
                        
                        if urls:
                            for url in urls:
                                all_findings.append(('url', url, 'image_xmp_b64'))
                        if emails:
                            for email in emails:
                                all_findings.append(('email', email, 'image_xmp_b64'))
                except:
                    pass
    except:
        pass
    
    # All metadata
    print("\nAll Image Info:")
    for key, value in img.info.items():
        if value and len(str(value)) > 10:
            print(f"  {key}: {str(value)[:200]}")
            
            # Check for URLs/emails
            value_str = str(value)
            urls = re.findall(r'https?://[^\s<>"{}|\\^`\[\]]+', value_str, re.IGNORECASE)
            emails = re.findall(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', value_str)
            
            if urls:
                for url in urls:
                    print(f"    *** URL IN {key}: {url} ***")
                    all_findings.append(('url', url, f'image_{key}'))
            if emails:
                for email in emails:
                    print(f"    *** EMAIL IN {key}: {email} ***")
                    all_findings.append(('email', email, f'image_{key}'))

# ============================================================================
# 2. SPREADSHEET - CHECK EVERYTHING INCLUDING HIDDEN
# ============================================================================
print("\n" + "=" * 80)
print("2. SPREADSHEET - CHECK EVERYTHING (INCLUDING HIDDEN)")
print("=" * 80)

xlsx_file = "Northern Forest Disappearances - 2024.xlsx"

if os.path.exists(xlsx_file):
    wb = openpyxl.load_workbook(xlsx_file)
    
    # Check for hidden sheets
    print("\nAll sheets (including hidden):")
    print(f"  {wb.sheetnames}")
    
    # Check sheet properties
    for sheet_name in wb.sheetnames:
        ws = wb[sheet_name]
        
        print(f"\n{sheet_name}:")
        print(f"  Max row: {ws.max_row}, Max column: {ws.max_column}")
        
        # Check ALL cells, even empty-looking ones
        for row in range(1, min(ws.max_row + 1, 100)):
            for col in range(1, min(ws.max_column + 1, 20)):
                cell = ws.cell(row=row, column=col)
                
                # Check value
                if cell.value:
                    value = str(cell.value)
                    
                    # Check if it's hex (even if short)
                    hex_match = re.match(r'^([0-9A-Fa-f]{10,})$', value)
                    if hex_match:
                        hex_str = hex_match.group(1)
                        even_hex = hex_str[:len(hex_str)//2*2]
                        if len(even_hex) >= 10:
                            try:
                                decoded = binascii.unhexlify(even_hex).decode('utf-8', errors='ignore')
                                if any(kw in decoded.lower() for kw in ['submit', 'send', 'email', 'http', '@', 'form', 'contact']):
                                    print(f"\n  *** {cell.coordinate} HEX: {decoded[:200]} ***")
                                    
                                    urls = re.findall(r'https?://[^\s<>"{}|\\^`\[\]]+', decoded, re.IGNORECASE)
                                    emails = re.findall(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', decoded)
                                    
                                    if urls:
                                        for url in urls:
                                            all_findings.append(('url', url, f'{sheet_name}_{cell.coordinate}'))
                                    if emails:
                                        for email in emails:
                                            all_findings.append(('email', email, f'{sheet_name}_{cell.coordinate}'))
                            except:
                                pass
                    
                    # Check for direct URLs/emails
                    urls = re.findall(r'https?://[^\s<>"{}|\\^`\[\]]+', value, re.IGNORECASE)
                    emails = re.findall(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', value)
                    
                    if urls:
                        for url in urls:
                            if url not in ['https://youtube.com/', 'https://drive.google.com/file/d/1Oea5K']:
                                print(f"\n  *** {cell.coordinate} URL: {url} ***")
                                all_findings.append(('url', url, f'{sheet_name}_{cell.coordinate}'))
                    if emails:
                        for email in emails:
                            print(f"\n  *** {cell.coordinate} EMAIL: {email} ***")
                            all_findings.append(('email', email, f'{sheet_name}_{cell.coordinate}'))
                
                # Check cell comments
                if cell.comment:
                    comment_text = cell.comment.text
                    print(f"\n  {cell.coordinate} COMMENT: {comment_text[:200]}")
                    
                    urls = re.findall(r'https?://[^\s<>"{}|\\^`\[\]]+', comment_text, re.IGNORECASE)
                    emails = re.findall(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', comment_text)
                    
                    if urls:
                        for url in urls:
                            all_findings.append(('url', url, f'{sheet_name}_{cell.coordinate}_comment'))
                    if emails:
                        for email in emails:
                            all_findings.append(('email', email, f'{sheet_name}_{cell.coordinate}_comment'))
        
        # Check hyperlinks
        if hasattr(ws, 'hyperlinks'):
            for link in ws.hyperlinks:
                if link.target:
                    print(f"\n  HYPERLINK: {link.target}")
                    if 'http' in link.target.lower():
                        all_findings.append(('url', link.target, f'{sheet_name}_hyperlink'))

# ============================================================================
# 3. FILENAME - ALL DECODING METHODS
# ============================================================================
print("\n" + "=" * 80)
print("3. FILENAME - ALL DECODING METHODS")
print("=" * 80)

filename = "u8x31u98x11xx12"

# Try every possible decoding
methods = [
    ("URL decode", lambda x: urllib.parse.unquote(x)),
    ("URL decode %u", lambda x: urllib.parse.unquote(x.replace('u', '%u').replace('x', '%x'))),
    ("Hex (all)", lambda x: binascii.unhexlify(''.join([c for c in x if c in '0123456789abcdefABCDEF'])) if all(c in '0123456789abcdefABCDEFx' for c in x.replace('x', '').replace('u', '')) else None),
    ("Base64", lambda x: base64.b64decode(x + '==').decode('utf-8', errors='ignore') if len(x) % 4 == 0 else None),
    ("Alphabet positions", lambda x: ''.join([chr(ord(c) - ord('a') + 1 + ord('a') - 1) if c.isalpha() else c for c in x])),
]

for method_name, decode_func in methods:
    try:
        decoded = decode_func(filename)
        if decoded and decoded != filename and any(c.isprintable() for c in str(decoded)):
            print(f"\n{method_name}: {decoded}")
            
            urls = re.findall(r'https?://[^\s<>"{}|\\^`\[\]]+', str(decoded), re.IGNORECASE)
            emails = re.findall(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', str(decoded))
            
            if urls:
                for url in urls:
                    print(f"  *** URL: {url} ***")
                    all_findings.append(('url', url, f'filename_{method_name}'))
            if emails:
                for email in emails:
                    print(f"  *** EMAIL: {email} ***")
                    all_findings.append(('email', email, f'filename_{method_name}'))
    except:
        pass

# ============================================================================
# 4. JOURNAL - ALL SECTIONS, ALL METHODS
# ============================================================================
print("\n" + "=" * 80)
print("4. JOURNAL - CHECK EVERYTHING")
print("=" * 80)

journal_file = "BRN_OBS47_Journal_Kessler_EXTRACTED.txt"

if os.path.exists(journal_file):
    with open(journal_file, 'r', encoding='utf-8', errors='ignore') as f:
        content = f.read()
    
    # Extract ALL hex patterns
    hex_patterns = re.findall(r'([0-9A-Fa-f]{20,})', content)
    print(f"\nFound {len(hex_patterns)} hex patterns in journal")
    
    for hex_str in hex_patterns[:10]:  # Check first 10
        even_hex = hex_str[:len(hex_str)//2*2]
        if len(even_hex) >= 20:
            try:
                decoded = binascii.unhexlify(even_hex).decode('utf-8', errors='ignore')
                if 'http' in decoded.lower() or '@' in decoded.lower():
                    print(f"\n  *** HEX DECODED: {decoded[:200]} ***")
                    
                    urls = re.findall(r'https?://[^\s<>"{}|\\^`\[\]]+', decoded, re.IGNORECASE)
                    emails = re.findall(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', decoded)
                    
                    if urls:
                        for url in urls:
                            all_findings.append(('url', url, 'journal_hex'))
                    if emails:
                        for email in emails:
                            all_findings.append(('email', email, 'journal_hex'))
            except:
                pass
    
    # Extract ALL Base64 patterns
    base64_patterns = re.findall(r'([A-Za-z0-9+/]{30,}={0,2})', content)
    print(f"\nFound {len(base64_patterns)} Base64 patterns in journal")
    
    for b64_str in base64_patterns[:10]:
        try:
            decoded = base64.b64decode(b64_str).decode('utf-8', errors='ignore')
            if 'http' in decoded.lower() or '@' in decoded.lower():
                print(f"\n  *** BASE64 DECODED: {decoded[:200]} ***")
                
                urls = re.findall(r'https?://[^\s<>"{}|\\^`\[\]]+', decoded, re.IGNORECASE)
                emails = re.findall(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', decoded)
                
                if urls:
                    for url in urls:
                        all_findings.append(('url', url, 'journal_b64'))
                if emails:
                    for email in emails:
                        all_findings.append(('email', email, 'journal_b64'))
        except:
            pass

# ============================================================================
# 5. CHECK ALL TEXT FILES
# ============================================================================
print("\n" + "=" * 80)
print("5. CHECKING ALL TEXT FILES")
print("=" * 80)

text_files = [
    "Forest Road Incident – DO NOT OPEN/incident_notes.txt",
    "Forest Road Incident – DO NOT OPEN/footage_index.csv",
    "FINAL_CODE.txt",
    "HIDDEN_GOOGLE_DOCS_LINK.txt",
    "HIDDEN_GOOGLE_DRIVE_FOLDER_LINK.txt",
]

for txt_file in text_files:
    if os.path.exists(txt_file):
        with open(txt_file, 'rb') as f:
            content = f.read()
        
        # Check as text
        try:
            text_content = content.decode('utf-8', errors='ignore')
            
            urls = re.findall(r'https?://[^\s<>"{}|\\^`\[\]]+', text_content, re.IGNORECASE)
            emails = re.findall(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', text_content)
            
            if urls:
                print(f"\n*** {txt_file} URLS: {urls} ***")
                for url in urls:
                    all_findings.append(('url', url, txt_file))
            if emails:
                print(f"\n*** {txt_file} EMAILS: {emails} ***")
                for email in emails:
                    all_findings.append(('email', email, txt_file))
        except:
            pass
        
        # Check raw binary for URLs
        urls_binary = re.findall(rb'https?://[^\x00-\x1f\x7f-\xff]{10,}', content)
        if urls_binary:
            for url_bytes in urls_binary:
                try:
                    url = url_bytes.decode('utf-8', errors='ignore')
                    if url not in [f[1] for f in all_findings if f[0] == 'url']:
                        print(f"\n*** {txt_file} BINARY URL: {url} ***")
                        all_findings.append(('url', url, f'{txt_file}_binary'))
                except:
                    pass

# ============================================================================
# SUMMARY
# ============================================================================
print("\n" + "=" * 80)
print("SUMMARY - ALL FINDINGS")
print("=" * 80)

if all_findings:
    print(f"\n*** FOUND {len(all_findings)} ITEMS: ***\n")
    
    urls = [f for f in all_findings if f[0] == 'url']
    emails = [f for f in all_findings if f[0] == 'email']
    
    if urls:
        print("URLS:")
        for url in set([u[1] for u in urls]):
            print(f"  -> {url}")
            print(f"     Source: {[u[2] for u in urls if u[1] == url][0]}\n")
    
    if emails:
        print("EMAILS:")
        for email in set([e[1] for e in emails]):
            print(f"  -> {email}")
            print(f"     Source: {[e[2] for e in emails if e[1] == email][0]}\n")
else:
    print("\nNo new URLs or emails found")

print("\n" + "=" * 80)

try:
    wb.close()
except:
    pass

