#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CHECK ALL FILES FROM ZIP EXTRACTION - Complete analysis
"""

import os
import re
import base64
from pathlib import Path

zip_dir = r"C:/Users/aven/Downloads/Compressed/Forest Road Incident – DO NOT OPEN"

print("=" * 80)
print("CHECKING ALL FILES FROM ZIP - NO STONE UNTURNED")
print("=" * 80)

all_findings = {
    'urls': [],
    'emails': [],
    'hex_strings': [],
    'base64_strings': [],
    'folder_ids': [],
    'hidden_data': []
}

# Get all files
files = list(Path(zip_dir).glob('*'))

print(f"\nFound {len(files)} files in ZIP directory:\n")

for file_path in files:
    if file_path.is_file():
        print("=" * 80)
        print(f"FILE: {file_path.name}")
        print("=" * 80)
        
        try:
            # Read as text
            if file_path.suffix.lower() in ['.txt', '.csv', '.json', '.xml', '.html']:
                with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                    content = f.read()
                    
                    print(f"\nContent length: {len(content)} characters\n")
                    
                    # Check for URLs
                    urls = re.findall(r'https?://[^\s<>"{}|\\^`\[\]]+', content)
                    if urls:
                        print(f"URLs found:")
                        for url in urls:
                            print(f"  {url}")
                            all_findings['urls'].append({'file': file_path.name, 'url': url})
                    
                    # Check for emails
                    emails = re.findall(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b', content)
                    if emails:
                        print(f"Emails found:")
                        for email in emails:
                            print(f"  {email}")
                            all_findings['emails'].append({'file': file_path.name, 'email': email})
                    
                    # Check for Google Drive links/folder IDs
                    drive_links = re.findall(r'drive\.google\.com/[^\s<>"{}|\\^`\[\]]+', content, re.IGNORECASE)
                    if drive_links:
                        print(f"Google Drive links found:")
                        for link in drive_links:
                            print(f"  {link}")
                            all_findings['urls'].append({'file': file_path.name, 'url': f'https://{link}'})
                    
                    # Check for folder/file IDs (long alphanumeric strings)
                    folder_ids = re.findall(r'[a-zA-Z0-9_-]{20,}', content)
                    if folder_ids:
                        print(f"Potential folder/file IDs found:")
                        for fid in folder_ids[:5]:  # Limit output
                            if len(fid) >= 20:
                                print(f"  {fid}")
                                all_findings['folder_ids'].append({'file': file_path.name, 'id': fid})
                    
                    # Check for hex strings
                    hex_pattern = re.findall(r'[0-9a-fA-F]{20,}', content, re.IGNORECASE)
                    if hex_pattern:
                        print(f"Potential hex strings found:")
                        for hex_str in hex_pattern[:5]:
                            if len(hex_str) >= 20 and len(hex_str) % 2 == 0:
                                try:
                                    decoded = bytes.fromhex(hex_str)
                                    decoded_str = decoded.decode('utf-8', errors='ignore')
                                    if decoded_str.isprintable():
                                        print(f"  {hex_str[:30]}... -> {decoded_str[:50]}")
                                        all_findings['hex_strings'].append({'file': file_path.name, 'hex': hex_str[:50], 'decoded': decoded_str[:100]})
                                except:
                                    pass
                    
                    # Check for base64
                    base64_pattern = re.findall(r'[A-Za-z0-9+/]{20,}={0,2}', content)
                    if base64_pattern:
                        print(f"Potential base64 strings found:")
                        for b64 in base64_pattern[:5]:
                            if len(b64) >= 20:
                                try:
                                    decoded = base64.b64decode(b64 + '==')
                                    decoded_str = decoded.decode('utf-8', errors='ignore')
                                    if decoded_str.isprintable() and len(decoded_str) > 5:
                                        print(f"  {b64[:30]}... -> {decoded_str[:50]}")
                                        all_findings['base64_strings'].append({'file': file_path.name, 'b64': b64[:50], 'decoded': decoded_str[:100]})
                                except:
                                    pass
                    
                    # Print first 500 chars
                    print(f"\nFirst 500 characters:")
                    print(content[:500])
                    if len(content) > 500:
                        print("...")
            
            # Read as binary (for images)
            elif file_path.suffix.lower() in ['.jpg', '.jpeg', '.png', '.gif', '.bmp']:
                print(f"\nImage file - checking metadata...")
                
                try:
                    from PIL import Image
                    img = Image.open(file_path)
                    print(f"  Format: {img.format}")
                    print(f"  Size: {img.size}")
                    print(f"  Mode: {img.mode}")
                    
                    # Check EXIF
                    if hasattr(img, '_getexif') and img._getexif():
                        print(f"  EXIF data found")
                        for tag, value in img._getexif().items():
                            if isinstance(value, (str, bytes)):
                                value_str = str(value)[:100]
                                if 'drive' in value_str.lower() or 'google' in value_str.lower() or 'http' in value_str.lower():
                                    print(f"    *** {tag}: {value_str} ***")
                    
                    # Check all metadata
                    if hasattr(img, 'info'):
                        for key, value in img.info.items():
                            if isinstance(value, (str, bytes)):
                                value_str = str(value)[:200]
                                if 'drive' in value_str.lower() or 'google' in value_str.lower() or 'http' in value_str.lower():
                                    print(f"    *** {key}: {value_str} ***")
                except Exception as e:
                    print(f"  Error reading image: {e}")
                
                # Also check binary content for text patterns
                with open(file_path, 'rb') as f:
                    binary = f.read()
                    
                    # Check for URLs in binary
                    try:
                        text_in_binary = binary.decode('utf-8', errors='ignore')
                        urls = re.findall(r'https?://[^\s<>"{}|\\^`\[\]]+', text_in_binary)
                        if urls:
                            print(f"  URLs in binary content:")
                            for url in urls:
                                print(f"    {url}")
                                all_findings['urls'].append({'file': file_path.name, 'url': url, 'location': 'binary'})
                    except:
                        pass
            
            else:
                print(f"\nBinary file - checking for text patterns...")
                with open(file_path, 'rb') as f:
                    binary = f.read()
                    
                    # Try to find text in binary
                    try:
                        text = binary.decode('utf-8', errors='ignore')
                        if len(text) > 100:
                            urls = re.findall(r'https?://[^\s<>"{}|\\^`\[\]]+', text)
                            if urls:
                                print(f"  URLs found in binary:")
                                for url in urls:
                                    print(f"    {url}")
                                    all_findings['urls'].append({'file': file_path.name, 'url': url, 'location': 'binary'})
                    except:
                        pass
        
        except Exception as e:
            print(f"  Error reading file: {e}")

# Summary
print("\n" + "=" * 80)
print("COMPLETE SUMMARY")
print("=" * 80)

print(f"\nTotal URLs found: {len(all_findings['urls'])}")
for url_info in all_findings['urls']:
    print(f"  {url_info['file']}: {url_info['url']}")

print(f"\nTotal emails found: {len(all_findings['emails'])}")
for email_info in all_findings['emails']:
    print(f"  {email_info['file']}: {email_info['email']}")

print(f"\nTotal folder/file IDs found: {len(all_findings['folder_ids'])}")
for fid_info in all_findings['folder_ids'][:10]:
    print(f"  {fid_info['file']}: {fid_info['id']}")

print(f"\nTotal hex strings decoded: {len(all_findings['hex_strings'])}")
for hex_info in all_findings['hex_strings'][:5]:
    print(f"  {hex_info['file']}: {hex_info['decoded']}")

print(f"\nTotal base64 strings decoded: {len(all_findings['base64_strings'])}")
for b64_info in all_findings['base64_strings'][:5]:
    print(f"  {b64_info['file']}: {b64_info['decoded']}")

print("\n" + "=" * 80)
print("ZIP FILES CHECK COMPLETE")
print("=" * 80)

