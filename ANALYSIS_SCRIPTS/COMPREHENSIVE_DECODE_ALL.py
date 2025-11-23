#!/usr/bin/env python3
"""
COMPREHENSIVE DECODE ALL - Check EVERYTHING thoroughly!
Images, spreadsheets, files - decode everything fully
"""

import os
import re
import binascii
import base64
from PIL import Image
import numpy as np
import openpyxl

print("=" * 80)
print("COMPREHENSIVE DECODE ALL - CHECK EVERYTHING!")
print("=" * 80)

# ============================================================================
# 1. CHECK SPREADSHEET - ALL ROWS AND CELLS
# ============================================================================
print("\n" + "=" * 80)
print("1. CHECKING SPREADSHEET - ALL ROWS AND CELLS")
print("=" * 80)

xlsx_file = "Northern Forest Disappearances - 2024.xlsx"

if os.path.exists(xlsx_file):
    wb = openpyxl.load_workbook(xlsx_file)
    
    print(f"\nSheets found: {wb.sheetnames}")
    
    for sheet_name in wb.sheetnames:
        print(f"\n" + "-" * 80)
        print(f"SHEET: {sheet_name}")
        print("-" * 80)
        
        ws = wb[sheet_name]
        
        # Check ALL cells for hex/encoded data
        for row in ws.iter_rows():
            for cell in row:
                if cell.value:
                    cell_value = str(cell.value).strip()
                    
                    # Check if hex
                    hex_match = re.match(r'^([0-9A-Fa-f]{20,})$', cell_value)
                    if hex_match:
                        hex_str = hex_match.group(1)
                        try:
                            # Make even length
                            even_hex = hex_str[:len(hex_str)//2*2]
                            decoded = binascii.unhexlify(even_hex).decode('utf-8', errors='ignore')
                            
                            # Look for submission keywords
                            if any(kw in decoded.lower() for kw in ['submit', 'email', 'http', 'google', 'form', 'send to', '@']):
                                print(f"\n*** FOUND IN {sheet_name} - Cell {cell.coordinate}:")
                                print(f"   Hex: {hex_str[:60]}...")
                                print(f"   Decoded: {decoded[:200]}")
                            
                            # Look for URLs/emails
                            urls = re.findall(r'https?://[^\s<>"{}|\\^`\[\]]+', decoded, re.IGNORECASE)
                            emails = re.findall(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', decoded)
                            
                            if urls:
                                print(f"\n*** URL FOUND IN {sheet_name} - Cell {cell.coordinate}:")
                                for url in urls:
                                    print(f"   -> {url}")
                            
                            if emails:
                                print(f"\n*** EMAIL FOUND IN {sheet_name} - Cell {cell.coordinate}:")
                                for email in emails:
                                    print(f"   -> {email}")
                        except:
                            pass
                    
                    # Check for Base64
                    base64_match = re.match(r'^([A-Za-z0-9+/]{20,}={0,2})$', cell_value)
                    if base64_match:
                        try:
                            decoded = base64.b64decode(cell_value).decode('utf-8', errors='ignore')
                            if any(kw in decoded.lower() for kw in ['submit', 'email', 'http', 'google']):
                                print(f"\n*** BASE64 FOUND IN {sheet_name} - Cell {cell.coordinate}:")
                                print(f"   Decoded: {decoded[:200]}")
                        except:
                            pass

# ============================================================================
# 2. CHECK ALL IMAGES - FULL LSB EXTRACTION
# ============================================================================
print("\n" + "=" * 80)
print("2. CHECKING ALL IMAGES - FULL LSB EXTRACTION")
print("=" * 80)

image_files = [
    "u8x31u98x11xx12.png",
    "Forest Road Incident – DO NOT OPEN/camera_frame_08.jpg",
    "Forest Road Incident – DO NOT OPEN/camera_frame_12.jpg",
    "Forest Road Incident – DO NOT OPEN/camera_frame_15.png",
]

for img_file in image_files:
    if os.path.exists(img_file):
        print(f"\n" + "-" * 80)
        print(f"IMAGE: {img_file}")
        print("-" * 80)
        
        try:
            img = Image.open(img_file)
            img_array = np.array(img)
            
            print(f"Size: {img_array.shape}, Mode: {img.mode}")
            
            # Extract LSB from all channels
            channels = ['Red', 'Green', 'Blue', 'Alpha'] if len(img_array.shape) == 3 else ['Gray']
            
            for channel_idx in range(min(4, img_array.shape[2] if len(img_array.shape) == 3 else 1)):
                channel_name = channels[channel_idx] if channel_idx < len(channels) else f'Channel{channel_idx}'
                
                if len(img_array.shape) == 3:
                    channel_data = img_array[:, :, channel_idx]
                else:
                    channel_data = img_array
                
                lsb = channel_data & 1
                lsb_string = ''.join(map(str, lsb.flatten()[:100000]))  # First 100k bits
                
                # Convert to bytes
                bytes_data = []
                for i in range(0, len(lsb_string) - 7, 8):
                    byte_str = lsb_string[i:i+8]
                    if len(byte_str) == 8:
                        byte_val = int(byte_str, 2)
                        bytes_data.append(byte_val)
                
                # Extract ASCII text
                text = ''.join([chr(b) if 32 <= b < 127 else '.' for b in bytes_data[:5000]])
                
                # Look for URLs
                urls = re.findall(r'https?://[^\s<>"{}|\\^`\[\]]{10,}', text, re.IGNORECASE)
                if urls:
                    print(f"\n*** URLS FOUND IN {channel_name} CHANNEL:")
                    for url in set(urls):
                        print(f"   -> {url}")
                
                # Look for emails
                emails = re.findall(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', text)
                if emails:
                    print(f"\n*** EMAILS FOUND IN {channel_name} CHANNEL:")
                    for email in set(emails):
                        print(f"   -> {email}")
                
                # Look for submission keywords
                if any(kw in text.lower() for kw in ['submit', 'submission', 'send to', 'email to', 'thedenisopen']):
                    print(f"\n*** SUBMISSION KEYWORDS IN {channel_name} CHANNEL:")
                    # Find context
                    for match in re.finditer(r'.{0,100}(?:submit|submission|send to|email to|thedenisopen).{0,100}', text, re.IGNORECASE):
                        print(f"   -> {match.group(0)[:150]}")
        
        except Exception as e:
            print(f"Error processing image: {e}")

# ============================================================================
# 3. CHECK TEXT FILES - FULL ANALYSIS
# ============================================================================
print("\n" + "=" * 80)
print("3. CHECKING TEXT FILES - FULL ANALYSIS")
print("=" * 80)

text_files = [
    "Forest Road Incident – DO NOT OPEN/incident_notes.txt",
    "Forest Road Incident – DO NOT OPEN/footage_index.csv",
    "FINAL_CODE.txt",
]

for txt_file in text_files:
    if os.path.exists(txt_file):
        print(f"\n" + "-" * 80)
        print(f"FILE: {txt_file}")
        print("-" * 80)
        
        try:
            with open(txt_file, 'rb') as f:
                content = f.read()
            
            # Try as text
            try:
                text_content = content.decode('utf-8', errors='ignore')
                
                # Look for URLs
                urls = re.findall(r'https?://[^\s<>"{}|\\^`\[\]]+', text_content, re.IGNORECASE)
                if urls:
                    print(f"\n*** URLS FOUND:")
                    for url in set(urls):
                        print(f"   -> {url}")
                
                # Look for emails
                emails = re.findall(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', text_content)
                if emails:
                    print(f"\n*** EMAILS FOUND:")
                    for email in set(emails):
                        print(f"   -> {email}")
                
                # Look for hex patterns
                hex_patterns = re.findall(r'[0-9A-Fa-f]{20,}', text_content)
                for hex_str in hex_patterns[:5]:
                    try:
                        even_hex = hex_str[:len(hex_str)//2*2]
                        decoded = binascii.unhexlify(even_hex).decode('utf-8', errors='ignore')
                        if 'http' in decoded.lower() or '@' in decoded.lower():
                            print(f"\n*** HEX DECODED URL/EMAIL:")
                            print(f"   Hex: {hex_str[:60]}...")
                            print(f"   -> {decoded[:200]}")
                    except:
                        pass
            except:
                pass
            
            # Check raw binary for URLs
            urls_binary = re.findall(rb'https?://[^\x00-\x1f\x7f-\xff]{10,}', content)
            if urls_binary:
                print(f"\n*** URLS IN BINARY:")
                for url_bytes in urls_binary:
                    try:
                        url = url_bytes.decode('utf-8', errors='ignore')
                        print(f"   -> {url}")
                    except:
                        pass
        
        except Exception as e:
            print(f"Error reading file: {e}")

# ============================================================================
# 4. CHECK ORIGINAL IMAGE FILENAME
# ============================================================================
print("\n" + "=" * 80)
print("4. CHECKING ORIGINAL IMAGE FILENAME")
print("=" * 80)

filename = "u8x31u98x11xx12"

print(f"\nFilename: {filename}")

# Try all decoding methods
methods = [
    ("URL decode", lambda x: __import__('urllib.parse').unquote(x)),
    ("Hex decode", lambda x: binascii.unhexlify(''.join([c for c in x if c in '0123456789abcdefABCDEF'])) if all(c in '0123456789abcdefABCDEFx' for c in x) else None),
    ("Base64 decode", lambda x: base64.b64decode(x + '==').decode('utf-8', errors='ignore') if len(x) % 4 == 0 else None),
]

for method_name, decode_func in methods:
    try:
        decoded = decode_func(filename)
        if decoded and decoded != filename and any(c.isprintable() for c in str(decoded)):
            print(f"\n{method_name}: {decoded}")
            if 'http' in str(decoded).lower() or '@' in str(decoded):
                print(f"   *** URL/EMAIL FOUND! ***")
    except:
        pass

# ============================================================================
# 5. CHECK JOURNAL [REDACTED] SECTIONS
# ============================================================================
print("\n" + "=" * 80)
print("5. CHECKING JOURNAL [REDACTED] SECTIONS")
print("=" * 80)

journal_file = "BRN_OBS47_Journal_Kessler.pdf"

if os.path.exists(journal_file):
    print(f"\nJournal file exists: {journal_file}")
    print("Need to extract text and find [REDACTED] sections")
    print("Checking if extracted text file exists...")

# Check if extracted text exists
extracted_journal = [
    "BRN_OBS47_Journal_Kessler_EXTRACTED.txt",
    "BRN_OBS47_Journal_Kessler.docx",
]

for journal_file in extracted_journal:
    if os.path.exists(journal_file):
        print(f"\n" + "-" * 80)
        print(f"JOURNAL: {journal_file}")
        print("-" * 80)
        
        try:
            with open(journal_file, 'r', encoding='utf-8', errors='ignore') as f:
                content = f.read()
            
            # Find [REDACTED] sections
            redacted_pattern = r'\[REDACTED\]|REDACTED|\[.*?REDACTED.*?\]'
            matches = list(re.finditer(redacted_pattern, content, re.IGNORECASE))
            
            if matches:
                print(f"\n*** FOUND {len(matches)} [REDACTED] SECTIONS")
                
                for i, match in enumerate(matches[:5], 1):
                    start = max(0, match.start() - 100)
                    end = min(len(content), match.end() + 100)
                    context = content[start:end]
                    
                    print(f"\n   [REDACTED] #{i} - Context:")
                    print(f"   {context[:200]}")
                    
                    # Check if there's hidden text nearby
                    # Maybe [REDACTED] is placeholder and actual text is hidden?
            
            # Check around "thedenisopen"
            if 'thedenisopen' in content.lower():
                print(f"\n*** FOUND 'thedenisopen' IN JOURNAL")
                thedenisopen_matches = list(re.finditer(r'thedenisopen', content, re.IGNORECASE))
                
                for match in thedenisopen_matches[:3]:
                    start = max(0, match.start() - 200)
                    end = min(len(content), match.end() + 200)
                    context = content[start:end]
                    
                    print(f"\n   Context around 'thedenisopen':")
                    print(f"   {context[:300]}")
                    
                    # Look for submission instructions near "thedenisopen"
                    if any(kw in context.lower() for kw in ['submit', 'send', 'email', 'form', 'link']):
                        print(f"   *** SUBMISSION KEYWORD NEAR 'thedenisopen'! ***")
        
        except Exception as e:
            print(f"Error reading journal: {e}")

print("\n" + "=" * 80)
print("SUMMARY - ALL FINDINGS")
print("=" * 80)
print("\nChecked all files thoroughly")
print("Check output above for any URLs, emails, or submission instructions found!")

print("\n" + "=" * 80)

