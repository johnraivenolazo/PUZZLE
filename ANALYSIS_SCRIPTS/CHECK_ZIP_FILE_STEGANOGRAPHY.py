#!/usr/bin/env python3
"""
Check F89E9HWEFLKJ32.zip for steganography, appended data, embedded files
Look for PKZIP signatures, appended text/PDF/ZIP, LSB patterns, etc.
"""

import sys
sys.stdout.reconfigure(encoding='utf-8')

import os
import re
import binascii
import base64
import zipfile
from collections import Counter

def read_zip_file_binary(filepath):
    """Read ZIP file as binary"""
    with open(filepath, 'rb') as f:
        return f.read()

def check_zip_structure(zip_path):
    """Check ZIP file structure and look for appended data"""
    print(f"Checking ZIP file structure: {os.path.basename(zip_path)}")
    print("="*60)
    
    file_size = os.path.getsize(zip_path)
    print(f"File size: {file_size} bytes")
    
    # Try to open as ZIP
    try:
        with zipfile.ZipFile(zip_path, 'r') as zf:
            print(f"\n✓ Valid ZIP file")
            print(f"Files in ZIP:")
            for info in zf.filelist:
                print(f"  - {info.filename} ({info.file_size} bytes)")
            
            # Check for comments
            if zf.comment:
                print(f"\nZIP comment: {zf.comment}")
                # Try to decode comment
                try:
                    decoded = zf.comment.decode('utf-8', errors='ignore')
                    if decoded.strip():
                        print(f"Decoded comment: {decoded[:200]}")
                except:
                    pass
            
            # Get end of central directory record
            # This tells us where the ZIP "ends"
            # Everything after might be appended data
            with open(zip_path, 'rb') as f:
                f.seek(0, 2)  # Seek to end
                file_size = f.tell()
                
                # Read last 65557 bytes (max size of EOCD + comment)
                f.seek(max(0, file_size - 65557))
                end_data = f.read()
                
                # Look for EOCD signature (0x06054b50)
                eocd_pos = end_data.rfind(b'\x50\x4b\x05\x06')
                if eocd_pos != -1:
                    # EOCD found
                    eocd_offset = file_size - len(end_data) + eocd_pos
                    print(f"\nEnd of Central Directory at offset: {eocd_offset}")
                    
                    # Read EOCD record
                    f.seek(eocd_offset)
                    eocd = f.read(22)  # Standard EOCD is 22 bytes
                    
                    if len(eocd) >= 22:
                        # Comment length is at bytes 20-21
                        comment_len = int.from_bytes(eocd[20:22], byteorder='little')
                        print(f"ZIP comment length: {comment_len} bytes")
                        
                        if comment_len > 0:
                            comment = f.read(comment_len)
                            print(f"Comment data: {comment[:200]}")
                            try:
                                decoded = comment.decode('utf-8', errors='ignore')
                                if decoded.strip():
                                    print(f"Decoded: {decoded[:200]}")
                            except:
                                pass
                        
                        # Check if there's data after EOCD + comment
                        eocd_end = eocd_offset + 22 + comment_len
                        if eocd_end < file_size:
                            appended_size = file_size - eocd_end
                            print(f"\n⚠ APPENDED DATA FOUND! ({appended_size} bytes after ZIP)")
                            f.seek(eocd_end)
                            appended_data = f.read(min(appended_size, 10000))
                            print(f"First {min(appended_size, 10000)} bytes of appended data:")
                            print(f"  Hex: {appended_data[:100].hex()}")
                            # Look for text
                            text = ''.join(chr(b) if 32 <= b <= 126 else '.' for b in appended_data[:200])
                            print(f"  Text: {text}")
                            
                            # Check for embedded file signatures
                            check_file_signatures(appended_data, "Appended data")
    
    except zipfile.BadZipFile:
        print("\n✗ Not a valid ZIP file")
        return False
    except Exception as e:
        print(f"\n✗ Error: {e}")
        return False
    
    return True

def check_file_signatures(data, label=""):
    """Check for embedded file signatures in data"""
    signatures = {
        b'PK\x03\x04': 'ZIP file',
        b'PK\x05\x06': 'ZIP EOCD',
        b'%PDF': 'PDF file',
        b'\x89PNG': 'PNG image',
        b'\xff\xd8\xff': 'JPEG image',
        b'GIF87a': 'GIF image',
        b'GIF89a': 'GIF image',
        b'BM': 'BMP image',
        b'RIFF': 'WAV/AVI file',
        b'\x7fELF': 'ELF executable',
        b'MZ': 'Windows executable',
        b'<!DOCTYPE': 'HTML',
        b'<?xml': 'XML',
        b'<html': 'HTML',
    }
    
    found = []
    for sig, filetype in signatures.items():
        pos = data.find(sig)
        if pos != -1:
            found.append((pos, sig, filetype))
    
    if found:
        print(f"\n=== File Signatures in {label} ===")
        for pos, sig, filetype in found:
            print(f"  Offset {pos}: {sig.hex()} - {filetype}")
    else:
        print(f"\nNo file signatures found in {label}")

def search_for_patterns(data, label=""):
    """Search for patterns in binary data"""
    print(f"\n=== Pattern Search in {label} ===")
    
    # Convert to string for searching
    text = ''.join(chr(b) if 32 <= b <= 126 else '.' for b in data[:50000])
    
    # Search for keywords
    keywords = ['password', 'submit', 'instruction', 'email', 'thedenisopen', 'den', 'open', 'flag', 'CTF']
    found_keywords = []
    for keyword in keywords:
        if keyword.lower() in text.lower():
            found_keywords.append(keyword)
    
    if found_keywords:
        print(f"Keywords found: {found_keywords}")
    
    # Search for URLs
    url_pattern = r'https?://[^\s<>"]+|www\.[^\s<>"]+|drive\.google\.com/[^\s<>"]+|docs\.google\.com/[^\s<>"]+'
    urls = re.findall(url_pattern, text, re.IGNORECASE)
    if urls:
        print(f"\nURLs found:")
        for url in urls[:10]:
            print(f"  {url}")
    
    # Search for hex strings
    hex_matches = re.findall(r'\b[0-9a-fA-F]{8,}\b', text)
    if hex_matches:
        print(f"\nHex strings found: {len(hex_matches)}")
        for hex_str in hex_matches[:5]:
            try:
                decoded = binascii.unhexlify(hex_str).decode('utf-8', errors='ignore')
                if any(c.isprintable() for c in decoded[:50]):
                    print(f"  {hex_str[:50]}... -> {decoded[:100]}")
            except:
                pass
    
    # Search for base64 strings
    b64_matches = re.findall(r'\b[A-Za-z0-9+/=]{20,}\b', text)
    if b64_matches:
        print(f"\nBase64 strings found: {len(b64_matches)}")
        for b64_str in b64_matches[:5]:
            try:
                padding = (4 - len(b64_str) % 4) % 4
                decoded = base64.b64decode(b64_str + '='*padding).decode('utf-8', errors='ignore')
                if any(c.isprintable() for c in decoded[:50]):
                    print(f"  {b64_str[:50]}... -> {decoded[:100]}")
            except:
                pass

def check_lsb_patterns(data):
    """Check for LSB patterns in binary data"""
    print(f"\n=== LSB Pattern Analysis ===")
    
    # Extract LSB from first 1000 bytes
    lsb_bits = ''.join(str(b & 1) for b in data[:1000])
    
    # Group into bytes
    bytes_list = []
    for i in range(0, len(lsb_bits)-7, 8):
        byte = lsb_bits[i:i+8]
        try:
            byte_val = int(byte, 2)
            bytes_list.append(byte_val)
        except:
            pass
    
    if bytes_list:
        # Try to decode as text
        text = ''.join(chr(b) if 32 <= b <= 126 else '.' for b in bytes_list[:100])
        if any(c.isalnum() for c in text):
            print(f"LSB pattern (first 100 bytes): {text[:100]}")
        else:
            print("No readable text in LSB pattern")

def decode_filename(filename):
    """Try to decode the filename F89E9HWEFLKJ32"""
    print(f"\n=== Filename Analysis: {filename} ===")
    
    # Remove extension
    base = filename.replace('.zip', '').replace('.pdf', '')
    
    # Try hex decode
    try:
        if len(base) % 2 == 0:
            hex_decoded = binascii.unhexlify(base).decode('utf-8', errors='ignore')
            print(f"As hex: {hex_decoded[:100]}")
    except:
        pass
    
    # Try base64 decode (add padding if needed)
    try:
        padding = (4 - len(base) % 4) % 4
        b64_decoded = base64.b64decode(base + '='*padding).decode('utf-8', errors='ignore')
        print(f"As base64: {b64_decoded[:100]}")
    except:
        pass
    
    # Look for patterns
    # Split into parts
    print(f"\nParts analysis:")
    print(f"  Full: {base}")
    print(f"  First 5: {base[:5]}")
    print(f"  Middle: {base[5:10]}")
    print(f"  Last: {base[-2:]}")

def main():
    zip_path = "DOWNLOADED_FILES/F89E9HWEFLKJ32.zip"
    
    if not os.path.exists(zip_path):
        print(f"ZIP file not found: {zip_path}")
        return
    
    print("F89E9HWEFLKJ32.zip - Steganography & Hidden Data Analysis")
    print("="*60)
    
    # Read ZIP file as binary
    zip_data = read_zip_file_binary(zip_path)
    print(f"\nFile size: {len(zip_data)} bytes")
    
    # 1. Check ZIP structure
    check_zip_structure(zip_path)
    
    # 2. Check for embedded file signatures
    check_file_signatures(zip_data, "ZIP file")
    
    # 3. Search for patterns
    search_for_patterns(zip_data, "ZIP file")
    
    # 4. Check LSB patterns
    check_lsb_patterns(zip_data)
    
    # 5. Decode filename
    decode_filename("F89E9HWEFLKJ32")
    
    # 6. Save results
    output_file = "FINDINGS/ZIP_FILE_STEGANOGRAPHY_ANALYSIS.txt"
    print(f"\n✓ Analysis complete. Saving results to {output_file}...")
    
    # Write summary
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write("F89E9HWEFLKJ32.zip - Steganography & Hidden Data Analysis\n")
        f.write("="*60 + "\n\n")
        f.write(f"File size: {len(zip_data)} bytes\n\n")
        f.write("Check the console output above for detailed findings.\n")

if __name__ == "__main__":
    main()


