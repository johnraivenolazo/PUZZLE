#!/usr/bin/env python3
"""
Check for appended data after the ZIP file ends
Look for text, PDFs, images, or other files appended to the ZIP
"""

import sys
sys.stdout.reconfigure(encoding='utf-8')

import os
import zipfile
import binascii
import base64
import re

def check_appended_data(zip_path):
    """Check for data appended after ZIP file"""
    print(f"Checking for appended data in: {os.path.basename(zip_path)}")
    print("="*60)
    
    file_size = os.path.getsize(zip_path)
    print(f"Total file size: {file_size} bytes")
    
    with open(zip_path, 'rb') as f:
        # Find where ZIP actually ends
        f.seek(0, 2)  # Seek to end
        file_size = f.tell()
        
        # Read last 100KB to find EOCD
        f.seek(max(0, file_size - 100000))
        end_data = f.read()
        
        # Find EOCD signature
        eocd_pos = end_data.rfind(b'\x50\x4b\x05\x06')
        if eocd_pos != -1:
            eocd_offset = file_size - len(end_data) + eocd_pos
            print(f"EOCD found at offset: {eocd_offset}")
            
            # Read EOCD
            f.seek(eocd_offset)
            eocd = f.read(22)
            
            if len(eocd) >= 22:
                comment_len = int.from_bytes(eocd[20:22], byteorder='little')
                print(f"ZIP comment length: {comment_len} bytes")
                
                # Calculate where ZIP actually ends
                zip_end = eocd_offset + 22 + comment_len
                print(f"ZIP ends at offset: {zip_end}")
                
                # Check for appended data
                if zip_end < file_size:
                    appended_size = file_size - zip_end
                    print(f"\n⚠ APPENDED DATA FOUND: {appended_size} bytes")
                    
                    # Read appended data
                    f.seek(zip_end)
                    appended_data = f.read(appended_size)
                    
                    print(f"\n=== Appended Data Analysis ===")
                    print(f"Size: {appended_size} bytes")
                    print(f"First 100 bytes (hex): {appended_data[:100].hex()}")
                    
                    # Look for file signatures
                    signatures = {
                        b'PK\x03\x04': 'ZIP file',
                        b'%PDF': 'PDF file',
                        b'\x89PNG': 'PNG image',
                        b'\xff\xd8\xff': 'JPEG image',
                        b'GIF87a': 'GIF image',
                        b'GIF89a': 'GIF image',
                        b'BM': 'BMP image',
                        b'<!DOCTYPE': 'HTML',
                        b'<?xml': 'XML',
                        b'<html': 'HTML',
                        b'<!': 'HTML comment',
                    }
                    
                    print(f"\n=== File Signatures in Appended Data ===")
                    found_sig = False
                    for sig, filetype in signatures.items():
                        pos = appended_data.find(sig)
                        if pos != -1:
                            print(f"  Offset {pos}: {sig.hex()} - {filetype}")
                            found_sig = True
                    
                    if not found_sig:
                        print("  No file signatures found")
                    
                    # Extract readable text
                    text = ''.join(chr(b) if 32 <= b <= 126 else '.' for b in appended_data)
                    print(f"\n=== Readable Text in Appended Data ===")
                    readable = re.findall(r'[A-Za-z0-9\s]{10,}', text)
                    if readable:
                        for word in readable[:20]:
                            print(f"  {word}")
                    else:
                        print("  No readable text found")
                    
                    # Search for URLs
                    url_pattern = r'https?://[^\s<>"]+|www\.[^\s<>"]+|drive\.google\.com/[^\s<>"]+|docs\.google\.com/[^\s<>"]+'
                    urls = re.findall(url_pattern, text, re.IGNORECASE)
                    if urls:
                        print(f"\n=== URLs in Appended Data ===")
                        for url in urls:
                            print(f"  {url}")
                    
                    # Search for hex/base64
                    hex_matches = re.findall(r'\b[0-9a-fA-F]{8,}\b', text)
                    if hex_matches:
                        print(f"\n=== Hex Strings in Appended Data ===")
                        for hex_str in hex_matches[:5]:
                            try:
                                decoded = binascii.unhexlify(hex_str).decode('utf-8', errors='ignore')
                                if any(c.isprintable() for c in decoded[:50]):
                                    print(f"  {hex_str[:50]}... -> {decoded[:100]}")
                            except:
                                pass
                    
                    # Save appended data to file
                    if appended_size > 0:
                        output_file = "DOWNLOADED_FILES/F89E9HWEFLKJ32_APPENDED_DATA.bin"
                        with open(output_file, 'wb') as out:
                            out.write(appended_data)
                        print(f"\n✓ Saved appended data to: {output_file}")
                        
                        # If it looks like a file, try to save with appropriate extension
                        if appended_data.startswith(b'%PDF'):
                            pdf_file = "DOWNLOADED_FILES/F89E9HWEFLKJ32_APPENDED.pdf"
                            with open(pdf_file, 'wb') as out:
                                out.write(appended_data)
                            print(f"✓ Saved as PDF: {pdf_file}")
                        elif appended_data.startswith(b'PK'):
                            zip_file = "DOWNLOADED_FILES/F89E9HWEFLKJ32_APPENDED.zip"
                            with open(zip_file, 'wb') as out:
                                out.write(appended_data)
                            print(f"✓ Saved as ZIP: {zip_file}")
                else:
                    print("\n✓ No appended data found - ZIP file is complete")
        else:
            print("\n✗ Could not find EOCD signature")

def main():
    zip_path = "DOWNLOADED_FILES/F89E9HWEFLKJ32.zip"
    
    if not os.path.exists(zip_path):
        print(f"ZIP file not found: {zip_path}")
        return
    
    check_appended_data(zip_path)
    
    print(f"\n✓ Analysis complete!")

if __name__ == "__main__":
    main()


