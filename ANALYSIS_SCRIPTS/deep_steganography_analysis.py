#!/usr/bin/env python3
"""
DEEP STEGANOGRAPHY ANALYSIS - Extract LSB data from images
Check XMP metadata thoroughly
"""

import os
from PIL import Image
import struct

extract_path = "Forest_Road_Incident_Extracted_Final/Forest Road Incident – DO NOT OPEN"

print("=" * 70)
print("DEEP STEGANOGRAPHY ANALYSIS - EXTRACTING HIDDEN DATA")
print("=" * 70)

def extract_lsb(image_path, num_bits=10000):
    """Extract LSB from image"""
    try:
        img = Image.open(image_path)
        if img.mode not in ('RGB', 'RGBA'):
            return None
        
        pixels = list(img.getdata())
        lsb_bits = []
        
        for i, pixel in enumerate(pixels[:num_bits]):
            if len(pixel) >= 3:
                # Extract LSB from R, G, B channels
                lsb_bits.append(str(pixel[0] & 1))
                lsb_bits.append(str(pixel[1] & 1))
                lsb_bits.append(str(pixel[2] & 1))
        
        # Convert bits to bytes
        bit_string = ''.join(lsb_bits)
        bytes_data = []
        for i in range(0, len(bit_string) - 7, 8):
            byte = int(bit_string[i:i+8], 2)
            bytes_data.append(byte)
        
        return bytes(bytes_data)
    except Exception as e:
        print(f"  Error: {e}")
        return None

def extract_xmp_metadata(image_path):
    """Extract XMP metadata"""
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

# Analyze each image
image_files = ['camera_frame_08.jpg', 'camera_frame_12.jpg', 'camera_frame_15.png']

for img_file in image_files:
    img_path = os.path.join(extract_path, img_file)
    if not os.path.exists(img_path):
        continue
    
    print(f"\n{'='*70}")
    print(f"ANALYZING: {img_file}")
    print('='*70)
    
    # Extract XMP metadata
    xmp = extract_xmp_metadata(img_path)
    if xmp:
        print("\n⚠️  XMP METADATA FOUND:")
        print(xmp[:500] + "..." if len(xmp) > 500 else xmp)
        
        # Search for URLs in XMP
        import re
        urls = re.findall(r'https?://[^\s<>"{}|\\^`\[\]]+', xmp)
        if urls:
            print("\n⚠️  URLs IN XMP:")
            for url in set(urls):
                print(f"  {url}")
        
        # Search for text patterns
        if 'truepic' in xmp.lower():
            print("\n⚠️  TRUEPIC DETECTED - This might be important!")
        if 'c2pa' in xmp.lower():
            print("\n⚠️  C2PA DETECTED - Content authenticity metadata!")
    
    # Extract LSB steganography
    print("\nExtracting LSB steganography...")
    lsb_data = extract_lsb(img_path, num_bits=5000)
    
    if lsb_data:
        # Try to decode as text
        try:
            text = lsb_data.decode('utf-8', errors='ignore')
            if text.isprintable() and len(text.strip()) > 10:
                print(f"\n⚠️  LSB TEXT FOUND (first 200 chars):")
                print(f"  {text[:200]}")
        except:
            pass
        
        # Check for patterns
        if b'http' in lsb_data[:500]:
            print("\n⚠️  HTTP/HTTPS PATTERN IN LSB!")
            try:
                url_start = lsb_data.find(b'http')
                url_text = lsb_data[url_start:url_start+200].decode('utf-8', errors='ignore')
                print(f"  {url_text[:150]}")
            except:
                pass
        
        # Check for hex patterns
        hex_pattern = b'[0-9a-fA-F]{20,}'
        import re
        hex_matches = re.findall(rb'[0-9a-fA-F]{20,}', lsb_data[:1000])
        if hex_matches:
            print("\n⚠️  HEX PATTERNS IN LSB:")
            for hx in hex_matches[:3]:
                try:
                    import binascii
                    decoded = binascii.unhexlify(hx).decode('utf-8', errors='ignore')
                    if decoded.isprintable() and len(decoded) > 3:
                        print(f"  {hx[:40]}... -> {decoded[:60]}")
                except:
                    pass

# Check frame numbers relationship
print("\n" + "=" * 70)
print("FRAME NUMBER ANALYSIS")
print("=" * 70)

frames = [8, 12, 15]
print(f"Extracted frames: {frames}")

# Check if password ROAD6120 relates
print(f"\nPassword: ROAD6120")
print("Possible interpretations:")
print(f"  ROAD = from puzzle clue")
print(f"  6120 = ?")
print(f"    - Could be: 6, 12, 0 (frame numbers?)")
print(f"    - Or: 6+1+2+0 = 9")
print(f"    - Or: Frame 6, Frame 12, Frame 0")
print(f"    - Or: 6120 as timestamp? (6:12:00?)")

# Check if we're missing frames
print(f"\nCSV mentions frames 1-23, but we only have: {frames}")
print("Maybe we need to check other frames?")

print("\n" + "=" * 70)
print("ANALYSIS COMPLETE")
print("=" * 70)




