#!/usr/bin/env python3
"""
DEEP ANALYSIS - Extract ALL hidden data from images using LSB steganography
Check for hidden links, instructions, submission methods
"""

import os
from PIL import Image
import re
import base64

print("=" * 70)
print("DEEP LSB STEGANOGRAPHY EXTRACTION - ALL IMAGES")
print("=" * 70)

def extract_lsb_all_channels(image_path, num_pixels=50000):
    """Extract LSB from all channels"""
    try:
        img = Image.open(image_path)
        if img.mode not in ('RGB', 'RGBA'):
            return None
        
        pixels = list(img.getdata())[:num_pixels]
        
        # Extract LSB from each channel
        lsb_data = []
        for pixel in pixels:
            if len(pixel) >= 3:
                lsb_data.append(pixel[0] & 1)  # R
                lsb_data.append(pixel[1] & 1)  # G
                lsb_data.append(pixel[2] & 1)  # B
        
        # Convert bits to bytes
        bit_string = ''.join(map(str, lsb_data))
        bytes_data = []
        for i in range(0, len(bit_string) - 7, 8):
            byte = int(bit_string[i:i+8], 2)
            bytes_data.append(byte)
        
        return bytes(bytes_data)
    except Exception as e:
        return None

def extract_xmp_full(image_path):
    """Extract full XMP metadata"""
    try:
        img = Image.open(image_path)
        if 'xmp' in img.info:
            xmp_data = img.info['xmp']
            if isinstance(xmp_data, bytes):
                return xmp_data.decode('utf-8', errors='ignore')
            return str(xmp_data)
    except:
        pass
    return None

extract_path = "Forest_Road_Incident_Extracted_Final/Forest Road Incident – DO NOT OPEN"
image_files = ['camera_frame_08.jpg', 'camera_frame_12.jpg', 'camera_frame_15.png']

all_found_urls = []
all_found_text = []

for img_file in image_files:
    img_path = os.path.join(extract_path, img_file)
    if not os.path.exists(img_path):
        continue
    
    print(f"\n{'='*70}")
    print(f"ANALYZING: {img_file}")
    print('='*70)
    
    # Extract XMP
    xmp = extract_xmp_full(img_path)
    if xmp:
        print(f"\n⚠️  XMP METADATA:")
        # Search for URLs
        urls = re.findall(r'https?://[^\s<>"{}|\\^`\[\]]+', xmp)
        if urls:
            print(f"  URLs found:")
            for url in set(urls):
                print(f"    {url}")
                all_found_urls.append((img_file, url))
        
        # Search for base64
        base64_patterns = re.findall(r'[A-Za-z0-9+/]{30,}={0,2}', xmp)
        for b64 in base64_patterns:
            try:
                decoded = base64.b64decode(b64).decode('utf-8', errors='ignore')
                if decoded.isprintable() and len(decoded) > 3:
                    print(f"  Base64 decoded: {decoded[:100]}...")
                    if 'http' in decoded.lower():
                        all_found_urls.append((img_file, decoded))
            except:
                pass
    
    # Extract LSB steganography
    print(f"\nExtracting LSB steganography...")
    lsb_data = extract_lsb_all_channels(img_path, num_pixels=10000)
    
    if lsb_data:
        # Try to find URLs in LSB
        try:
            lsb_text = lsb_data.decode('utf-8', errors='ignore')
            urls = re.findall(r'https?://[^\s<>"{}|\\^`\[\]]+', lsb_text)
            if urls:
                print(f"\n⚠️  URLs IN LSB STEGANOGRAPHY:")
                for url in set(urls):
                    print(f"    {url}")
                    all_found_urls.append((img_file + " (LSB)", url))
            
            # Check for readable text
            if lsb_text.isprintable() and len(lsb_text.strip()) > 20:
                print(f"\n⚠️  READABLE TEXT IN LSB:")
                print(f"    {lsb_text[:300]}...")
                all_found_text.append((img_file + " (LSB)", lsb_text[:500]))
        except:
            pass
        
        # Check for patterns
        if b'http' in lsb_data[:1000]:
            print(f"\n⚠️  HTTP PATTERN IN LSB!")
            try:
                http_pos = lsb_data.find(b'http')
                url_text = lsb_data[http_pos:http_pos+300].decode('utf-8', errors='ignore')
                print(f"    {url_text[:200]}...")
            except:
                pass

# Check incident_notes.txt more carefully
print("\n" + "=" * 70)
print("DEEP ANALYSIS OF incident_notes.txt")
print("=" * 70)

notes_path = os.path.join(extract_path, "incident_notes.txt")
if os.path.exists(notes_path):
    # Read as binary first
    with open(notes_path, 'rb') as f:
        raw_bytes = f.read()
    
    print(f"Raw file size: {len(raw_bytes)} bytes")
    
    # Extract plain text from RTF
    with open(notes_path, 'r', encoding='utf-8', errors='ignore') as f:
        content = f.read()
    
    # Clean RTF to get plain text
    plain_text = re.sub(r'\\[a-z]+\d*', '', content)
    plain_text = re.sub(r'[{}]', '', plain_text)
    plain_text = plain_text.split('\\cf0')[-1].strip() if '\\cf0' in plain_text else plain_text
    
    print(f"\nPlain text extracted:")
    print(plain_text)
    
    # Check for hidden patterns in the text
    # "Do not follow the road after dark" - maybe "road" is a clue?
    if 'road' in plain_text.lower():
        print(f"\n⚠️  'road' mentioned - connects to password ROAD6120!")
    
    # Check raw bytes for hidden data
    hex_patterns = re.findall(rb'[0-9a-fA-F]{20,}', raw_bytes)
    if hex_patterns:
        print(f"\n⚠️  HEX PATTERNS IN RAW FILE:")
        for hex_str in hex_patterns[:3]:
            try:
                decoded = binascii.unhexlify(hex_str).decode('utf-8', errors='ignore')
                if decoded.isprintable() and len(decoded) > 3:
                    print(f"  {hex_str[:40]}... -> {decoded[:100]}...")
            except:
                pass

# Check footage_index.csv more carefully
print("\n" + "=" * 70)
print("DEEP ANALYSIS OF footage_index.csv")
print("=" * 70)

csv_path = os.path.join(extract_path, "footage_index.csv")
if os.path.exists(csv_path):
    with open(csv_path, 'r', encoding='utf-8', errors='ignore') as f:
        csv_content = f.read()
    
    # Extract CSV data from RTF
    csv_match = re.search(r'\\cf0\s+(timestamp,filename,status,notes.*?)(?=\\})', csv_content, re.DOTALL)
    if csv_match:
        csv_data = csv_match.group(1)
        csv_data = csv_data.replace('\\', '').replace('}', '').strip()
        
        # Check for patterns in filenames
        lines = csv_data.split('\n')
        print(f"\nTotal entries: {len(lines)-1}")  # Minus header
        
        # Check frame 15 specifically (creature appears)
        for line in lines:
            if 'frame15' in line.lower() or 'creature' in line.lower():
                print(f"\n⚠️  Frame 15 entry:")
                print(f"  {line}")
        
        # Check if frame numbers form a pattern
        frame_nums = []
        for line in lines[1:]:
            match = re.search(r'frame(\d+)', line, re.IGNORECASE)
            if match:
                frame_nums.append(int(match.group(1)))
        
        print(f"\nFrame numbers: {sorted(set(frame_nums))}")
        print(f"Extracted frames: 8, 12, 15")
        print(f"Password ROAD6120 - maybe 6, 12, 0? Or 6+1+2+0=9?")

# Summary
print("\n" + "=" * 70)
print("SUMMARY - ALL HIDDEN LINKS & INSTRUCTIONS FOUND")
print("=" * 70)

if all_found_urls:
    print("\n⚠️  ALL URLs FOUND:")
    for source, url in all_found_urls:
        print(f"  {source}: {url}")

if all_found_text:
    print("\n⚠️  ALL HIDDEN TEXT FOUND:")
    for source, text in all_found_text:
        print(f"  {source}: {text[:200]}...")

print("\n" + "=" * 70)
print("KEY FINDINGS:")
print("=" * 70)
print("""
1. Google Docs link found in camera_frame_15.png XMP metadata:
   https://docs.google.com/document/d/1wOOp0xCFMdfXF9dianyYUlqRs0LJ_dxGmjm1F-XLAbU/edit?usp=sharing

2. Journal mentions "thedenisopen" - final code

3. incident_notes.txt says "Do not follow the road after dark"
   - Connects to password ROAD6120

4. Frame numbers: 8, 12, 15 extracted
   - Password ROAD6120 might relate to frames 6, 12, 0?

5. No additional form links found in extracted files
   - Submission might be via the original form or email
""")

print("=" * 70)




