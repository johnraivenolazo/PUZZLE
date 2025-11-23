#!/usr/bin/env python3
"""
Comprehensive Decoding of u8x31u98x11xx12.png
Extract all possible text, hex, base64, URLs, etc.
"""

import sys
sys.stdout.reconfigure(encoding='utf-8')

from PIL import Image
import numpy as np
import re
import binascii
import base64
from urllib.parse import unquote

def extract_lsb_text(image_path):
    """Extract text from LSB of all channels"""
    try:
        img = Image.open(image_path)
        img_array = np.array(img)
        
        # Extract LSB from each channel
        text_parts = []
        for channel_idx in range(img_array.shape[2] if len(img_array.shape) > 2 else 1):
            if len(img_array.shape) == 3:
                channel = img_array[:, :, channel_idx]
            else:
                channel = img_array
            
            # Extract LSB
            lsb = channel & 1
            lsb_flat = lsb.flatten()
            
            # Convert bits to bytes
            bits = ''.join(str(b) for b in lsb_flat[:8000])  # First 1000 bytes
            bytes_data = bytes(int(bits[i:i+8], 2) for i in range(0, len(bits)-7, 8))
            
            try:
                text = bytes_data.decode('utf-8', errors='ignore')
                if text.strip():
                    text_parts.append(f"Channel {channel_idx} LSB: {text[:500]}")
            except:
                pass
        
        return '\n'.join(text_parts)
    except Exception as e:
        return f"Error: {e}"

def extract_all_bit_planes(image_path):
    """Extract text from all bit planes"""
    try:
        img = Image.open(image_path)
        img_array = np.array(img)
        
        if len(img_array.shape) == 3:
            channel = img_array[:, :, 0]  # Red channel
        else:
            channel = img_array
        
        results = []
        for bit_plane in range(8):
            bit_data = (channel >> bit_plane) & 1
            bit_flat = bit_data.flatten()
            bits = ''.join(str(b) for b in bit_flat[:8000])
            bytes_data = bytes(int(bits[i:i+8], 2) for i in range(0, len(bits)-7, 8))
            
            try:
                text = bytes_data.decode('utf-8', errors='ignore')
                if re.search(r'[a-zA-Z]{3,}', text):
                    results.append(f"Bit Plane {bit_plane}: {text[:500]}")
            except:
                pass
        
        return '\n'.join(results)
    except Exception as e:
        return f"Error: {e}"

def check_metadata(image_path):
    """Extract all metadata"""
    try:
        img = Image.open(image_path)
        metadata = {}
        
        # EXIF
        if hasattr(img, '_getexif') and img._getexif():
            metadata['EXIF'] = dict(img._getexif())
        
        # XMP
        try:
            if img.format == 'PNG':
                import xml.etree.ElementTree as ET
                # Try to extract XMP from PNG
                pass
        except:
            pass
        
        # Other metadata
        if hasattr(img, 'info'):
            metadata['info'] = img.info
        
        return str(metadata)
    except Exception as e:
        return f"Error: {e}"

def extract_hex_from_bytes(data):
    """Try to decode hex strings from raw bytes"""
    hex_strings = []
    # Look for hex patterns
    hex_pattern = re.compile(rb'([0-9a-fA-F]{20,})')
    matches = hex_pattern.findall(data)
    for match in matches:
        try:
            decoded = binascii.unhexlify(match).decode('utf-8', errors='ignore')
            if re.search(r'[a-zA-Z]{3,}', decoded):
                hex_strings.append(f"Hex: {match.decode('ascii')[:100]} -> {decoded[:200]}")
        except:
            pass
    return hex_strings

def extract_base64_from_bytes(data):
    """Try to decode base64 from raw bytes"""
    b64_strings = []
    b64_pattern = re.compile(rb'([A-Za-z0-9+/]{20,}={0,2})')
    matches = b64_pattern.findall(data)
    for match in matches:
        try:
            decoded = base64.b64decode(match).decode('utf-8', errors='ignore')
            if re.search(r'[a-zA-Z]{3,}', decoded):
                b64_strings.append(f"Base64: {match.decode('ascii')[:100]} -> {decoded[:200]}")
        except:
            pass
    return b64_strings

def extract_urls_from_text(text):
    """Extract URLs from text"""
    url_pattern = re.compile(r'(https?://[^\s]+|www\.[^\s]+|drive\.google\.com[^\s]+|docs\.google\.com[^\s]+)')
    return url_pattern.findall(text)

def analyze_filename(filename):
    """Analyze filename for patterns"""
    results = []
    
    # Try hex decode
    hex_part = re.sub(r'[^0-9a-fA-F]', '', filename)
    if len(hex_part) >= 8:
        try:
            decoded = binascii.unhexlify(hex_part[:len(hex_part)//2*2]).decode('utf-8', errors='ignore')
            if decoded.isprintable():
                results.append(f"Filename hex decode: {decoded}")
        except:
            pass
    
    # URL decode
    try:
        decoded = unquote(filename)
        if decoded != filename:
            results.append(f"Filename URL decode: {decoded}")
    except:
        pass
    
    return results

def main():
    image_path = "DOWNLOADED_FILES/u8x31u98x11xx12.png"
    
    print("="*80)
    print("COMPREHENSIVE DECODING OF u8x31u98x11xx12.png")
    print("="*80)
    print()
    
    # 1. Filename analysis
    print("1. FILENAME ANALYSIS")
    print("-"*80)
    filename_results = analyze_filename("u8x31u98x11xx12")
    if filename_results:
        for result in filename_results:
            print(result)
    else:
        print("No decodable patterns found in filename")
    print()
    
    # 2. Metadata
    print("2. METADATA EXTRACTION")
    print("-"*80)
    metadata = check_metadata(image_path)
    if metadata and "Error" not in metadata:
        print(metadata[:1000])
    print()
    
    # 3. LSB Text Extraction
    print("3. LSB TEXT EXTRACTION")
    print("-"*80)
    lsb_text = extract_lsb_text(image_path)
    if lsb_text and "Error" not in lsb_text:
        print(lsb_text[:2000])
    print()
    
    # 4. All Bit Planes
    print("4. ALL BIT PLANES EXTRACTION")
    print("-"*80)
    bit_planes = extract_all_bit_planes(image_path)
    if bit_planes and "Error" not in bit_planes:
        print(bit_planes[:3000])
    print()
    
    # 5. Raw bytes analysis
    print("5. RAW BYTES ANALYSIS (Hex/Base64)")
    print("-"*80)
    try:
        with open(image_path, 'rb') as f:
            raw_bytes = f.read()
        
        # Extract hex
        hex_strings = extract_hex_from_bytes(raw_bytes)
        for h in hex_strings[:10]:
            print(h)
        
        # Extract base64
        b64_strings = extract_base64_from_bytes(raw_bytes)
        for b in b64_strings[:10]:
            print(b)
    except Exception as e:
        print(f"Error: {e}")
    print()
    
    # 6. Combined text extraction (all methods)
    print("6. COMBINED TEXT EXTRACTION")
    print("-"*80)
    all_text = ""
    all_text += lsb_text if lsb_text else ""
    all_text += bit_planes if bit_planes else ""
    
    # Extract URLs
    urls = extract_urls_from_text(all_text)
    if urls:
        print("URLs found:")
        for url in urls:
            print(f"  - {url}")
    else:
        print("No URLs found")
    
    # Extract passwords/codes
    password_patterns = [
        r'[Pp]assword[:=]\s*([^\s]+)',
        r'[Cc]ode[:=]\s*([^\s]+)',
        r'[Ss]ubmit[:=]\s*([^\s]+)',
        r'([A-Za-z0-9]{8,})',
    ]
    
    print("\nPotential passwords/codes found:")
    for pattern in password_patterns:
        matches = re.findall(pattern, all_text)
        for match in matches[:5]:
            if len(match) >= 6:
                print(f"  - {match}")
    
    print()
    print("="*80)
    print("ANALYSIS COMPLETE")
    print("="*80)
    
    # Save to file
    output_file = "FINDINGS/U8X_IMAGE_COMPREHENSIVE_DECODED.txt"
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write("COMPREHENSIVE DECODING OF u8x31u98x11xx12.png\n")
        f.write("="*80 + "\n\n")
        f.write(f"Filename Analysis:\n{chr(10).join(filename_results) if filename_results else 'None'}\n\n")
        f.write(f"Metadata:\n{metadata}\n\n")
        f.write(f"LSB Text:\n{lsb_text}\n\n")
        f.write(f"Bit Planes:\n{bit_planes}\n\n")
        f.write(f"Hex Strings:\n{chr(10).join(hex_strings)}\n\n" if hex_strings else "No hex strings\n\n")
        f.write(f"Base64 Strings:\n{chr(10).join(b64_strings)}\n\n" if b64_strings else "No base64 strings\n\n")
        f.write(f"URLs Found:\n{chr(10).join(urls)}\n\n" if urls else "No URLs\n\n")
    
    print(f"\nResults saved to: {output_file}")

if __name__ == "__main__":
    main()


