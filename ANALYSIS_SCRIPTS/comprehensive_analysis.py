#!/usr/bin/env python3
"""
COMPREHENSIVE ANALYSIS - Check ALL extracted files for hidden clues, steganography, URLs, codes
"""

import os
import re
from PIL import Image
import csv
import binascii

extract_path = "Forest_Road_Incident_Extracted_Final/Forest Road Incident – DO NOT OPEN"

print("=" * 70)
print("COMPREHENSIVE ANALYSIS - CHECKING ALL POSSIBILITIES")
print("=" * 70)

# 1. Analyze incident_notes.txt for hidden data
print("\n" + "=" * 70)
print("1. ANALYZING INCIDENT_NOTES.TXT")
print("=" * 70)
notes_path = os.path.join(extract_path, "incident_notes.txt")
if os.path.exists(notes_path):
    with open(notes_path, 'rb') as f:
        notes_raw = f.read()
    with open(notes_path, 'r', encoding='utf-8', errors='ignore') as f:
        notes_text = f.read()
    
    print(f"File size: {len(notes_raw)} bytes")
    print(f"\nText content:")
    # Extract plain text from RTF
    plain_text = re.sub(r'\\[a-z]+\d*', '', notes_text)
    plain_text = re.sub(r'[{}]', '', plain_text)
    plain_text = plain_text.split('\\cf0')[-1].strip() if '\\cf0' in plain_text else plain_text
    print(plain_text)
    
    # Check for hidden hex/URLs in raw bytes
    hex_patterns = re.findall(rb'[0-9a-fA-F]{20,}', notes_raw)
    if hex_patterns:
        print("\n⚠️  Found hex patterns in raw file:")
        for hx in hex_patterns[:5]:
            try:
                decoded = binascii.unhexlify(hx).decode('utf-8', errors='ignore')
                if decoded.isprintable() and len(decoded) > 3:
                    print(f"  {hx[:40]}... -> {decoded[:60]}")
            except:
                pass

# 2. Analyze footage_index.csv thoroughly
print("\n" + "=" * 70)
print("2. ANALYZING FOOTAGE_INDEX.CSV")
print("=" * 70)
csv_path = os.path.join(extract_path, "footage_index.csv")
if os.path.exists(csv_path):
    with open(csv_path, 'rb') as f:
        csv_raw = f.read()
    with open(csv_path, 'r', encoding='utf-8', errors='ignore') as f:
        csv_content = f.read()
    
    print(f"File size: {len(csv_raw)} bytes")
    
    # Extract CSV data from RTF
    csv_match = re.search(r'\\cf0\s+(timestamp,filename,status,notes.*?)(?=\\})', csv_content, re.DOTALL)
    if csv_match:
        csv_data = csv_match.group(1)
        csv_data = csv_data.replace('\\', '').replace('}', '').strip()
        
        print("\nCSV Data:")
        lines = csv_data.split('\n')
        for line in lines[:10]:
            print(f"  {line}")
        if len(lines) > 10:
            print(f"  ... ({len(lines)-10} more lines)")
        
        # Check for patterns in filenames
        print("\n⚠️  Analyzing filenames for patterns:")
        filenames = []
        for line in lines[1:]:  # Skip header
            if ',' in line:
                parts = line.split(',')
                if len(parts) >= 2:
                    filename = parts[1].strip()
                    filenames.append(filename)
        
        # Check frame numbers
        frame_nums = []
        for fn in filenames:
            match = re.search(r'frame(\d+)', fn, re.IGNORECASE)
            if match:
                frame_nums.append(int(match.group(1)))
        
        print(f"  Frame numbers found: {sorted(set(frame_nums))}")
        print(f"  Total frames: {len(filenames)}")
        
        # Check for important frames
        print("\n⚠️  Important frames:")
        for line in lines:
            if 'creature' in line.lower() or 'warning' in line.lower():
                print(f"  {line}")

# 3. Analyze images for steganography/hidden data
print("\n" + "=" * 70)
print("3. ANALYZING IMAGES FOR HIDDEN DATA")
print("=" * 70)

image_files = ['camera_frame_08.jpg', 'camera_frame_12.jpg', 'camera_frame_15.png']

for img_file in image_files:
    img_path = os.path.join(extract_path, img_file)
    if os.path.exists(img_path):
        print(f"\n{img_file}:")
        print(f"  Size: {os.path.getsize(img_path):,} bytes")
        
        try:
            img = Image.open(img_path)
            print(f"  Format: {img.format}")
            print(f"  Mode: {img.mode}")
            print(f"  Size: {img.size}")
            
            # Check for EXIF data
            if hasattr(img, '_getexif') and img._getexif():
                print(f"  ⚠️  EXIF data found!")
                exif = img._getexif()
                for tag_id, value in exif.items():
                    print(f"    Tag {tag_id}: {value}")
            
            # Check metadata
            if img.info:
                print(f"  ⚠️  Image info:")
                for key, value in img.info.items():
                    if isinstance(value, (str, bytes)):
                        val_str = value[:100] if isinstance(value, bytes) else value[:100]
                        print(f"    {key}: {val_str}")
            
            # Check for LSB steganography (first 100 pixels)
            if img.mode in ('RGB', 'RGBA'):
                pixels = list(img.getdata())[:100]
                # Check if LSBs might contain data
                lsb_pattern = ''.join([str(p[0] & 1) for p in pixels[:50]])
                if len(set(lsb_pattern)) > 1:
                    print(f"  ⚠️  LSB pattern detected in first 50 pixels")
            
        except Exception as e:
            print(f"  Error analyzing: {e}")

# 4. Check for URLs, codes, patterns in all files
print("\n" + "=" * 70)
print("4. SEARCHING FOR URLs, CODES, PATTERNS")
print("=" * 70)

# Search for URLs
url_pattern = re.compile(rb'https?://[^\s<>"{}|\\^`\[\]]+', re.IGNORECASE)
# Search for hex codes
hex_pattern = re.compile(rb'[0-9a-fA-F]{32,}', re.IGNORECASE)
# Search for base64
base64_pattern = re.compile(rb'[A-Za-z0-9+/]{20,}={0,2}', re.IGNORECASE)

all_files = []
for root, dirs, files in os.walk(extract_path):
    for file in files:
        file_path = os.path.join(root, file)
        all_files.append(file_path)

print(f"\nSearching {len(all_files)} files for patterns...")

found_urls = []
found_hex = []
found_base64 = []

for file_path in all_files:
    try:
        with open(file_path, 'rb') as f:
            content = f.read()
        
        # Search for URLs
        urls = url_pattern.findall(content)
        if urls:
            found_urls.extend([(os.path.basename(file_path), url.decode('utf-8', errors='ignore')) for url in urls])
        
        # Search for hex
        hex_codes = hex_pattern.findall(content)
        if hex_codes:
            for hx in hex_codes[:3]:  # Limit to first 3 per file
                try:
                    decoded = binascii.unhexlify(hx).decode('utf-8', errors='ignore')
                    if decoded.isprintable() and len(decoded) > 5:
                        found_hex.append((os.path.basename(file_path), hx[:40].decode('utf-8', errors='ignore'), decoded[:60]))
                except:
                    pass
        
        # Search for base64
        b64_codes = base64_pattern.findall(content)
        if b64_codes:
            for b64 in b64_codes[:2]:  # Limit to first 2 per file
                try:
                    import base64
                    decoded = base64.b64decode(b64).decode('utf-8', errors='ignore')
                    if decoded.isprintable() and len(decoded) > 3:
                        found_base64.append((os.path.basename(file_path), b64[:40].decode('utf-8', errors='ignore'), decoded[:60]))
                except:
                    pass
    except:
        pass

if found_urls:
    print("\n⚠️  URLs FOUND:")
    for filename, url in found_urls:
        print(f"  {filename}: {url}")

if found_hex:
    print("\n⚠️  HEX CODES FOUND (decoded):")
    for filename, hex_str, decoded in found_hex[:10]:
        print(f"  {filename}: {hex_str}... -> {decoded}")

if found_base64:
    print("\n⚠️  BASE64 CODES FOUND (decoded):")
    for filename, b64_str, decoded in found_base64[:10]:
        print(f"  {filename}: {b64_str}... -> {decoded}")

# 5. Check frame numbers for patterns
print("\n" + "=" * 70)
print("5. ANALYZING FRAME NUMBERS FOR PATTERNS")
print("=" * 70)

# We have frames: 08, 12, 15
frame_nums = [8, 12, 15]
print(f"Extracted frames: {frame_nums}")

# Check if these numbers form a pattern
print("\nPossible patterns:")
print(f"  Sum: {sum(frame_nums)} = {sum(frame_nums)}")
print(f"  Product: {8*12*15} = {8*12*15}")
print(f"  Sequence: {frame_nums}")
print(f"  Differences: {frame_nums[1]-frame_nums[0]}, {frame_nums[2]-frame_nums[1]}")

# Check if password ROAD6120 relates to frames
print(f"\nPassword: ROAD6120")
print(f"  ROAD = from 'WHERE THE ROAD LEADS'")
print(f"  6120 = ?")
print(f"  Could 6120 be related to frames?")
print(f"    Frame 6? Frame 12? Frame 0?")
print(f"    Or: 6+1+2+0 = 9?")
print(f"    Or: 6*1*2*0 = 0?")

print("\n" + "=" * 70)
print("ANALYSIS COMPLETE - CHECK RESULTS ABOVE")
print("=" * 70)




