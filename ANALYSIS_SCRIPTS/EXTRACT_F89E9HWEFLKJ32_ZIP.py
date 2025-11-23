#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Extract F89E9HWEFLKJ32.zip with potential passwords
"""

import zipfile
import os

zip_file = "F89E9HWEFLKJ32.zip"
output_dir = "F89E9HWEFLKJ32_EXTRACTED"

# Create output directory
os.makedirs(output_dir, exist_ok=True)

# Potential passwords based on journal and patterns
passwords = [
    "thedenisopen",  # From Day 67
    "thisisopen",  # From garbled text
    "theden",  # Shorter version
    "thisopen",  # Alternative
    "the den is open",  # With spaces
    "this is open",  # With spaces
    "F89E9HWEFLKJ32",  # Filename itself
    "f89e9hweflkj32",  # Lowercase filename
]

print("=" * 80)
print("EXTRACTING F89E9HWEFLKJ32.zip")
print("=" * 80)

# First, check what files are in the ZIP
try:
    with zipfile.ZipFile(zip_file, 'r') as z:
        print(f"\nZIP file: {zip_file}")
        print(f"Files in ZIP:\n")
        for info in z.infolist():
            print(f"  {info.filename} ({info.file_size} bytes)")
        
        print(f"\nTotal files: {len(z.infolist())}")
        
        # Try extracting without password first
        print(f"\nTrying to extract without password...")
        try:
            z.extractall(output_dir)
            print(f"✅ SUCCESS! No password needed!")
        except Exception as e:
            print(f"❌ Needs password: {e}")
            
            # Try with passwords
            print(f"\nTrying passwords...\n")
            for password in passwords:
                try:
                    password_bytes = password.encode('utf-8')
                    z.extractall(output_dir, pwd=password_bytes)
                    print(f"✅ SUCCESS! Password is: {password}")
                    break
                except Exception as e:
                    print(f"❌ '{password}': {e}")
                    continue
            
            # If all passwords failed, try filename variations
            if not os.listdir(output_dir):
                print(f"\nTrying filename-based passwords...")
                filename_base = "F89E9HWEFLKJ32"
                
                # Try hex decode of filename parts
                try:
                    # F89E9HWEFLKJ32 - might be hex?
                    hex_passwords = []
                    if len(filename_base) >= 8:
                        # Try splitting and decoding
                        parts = [filename_base[i:i+2] for i in range(0, len(filename_base), 2)]
                        decoded_parts = []
                        for part in parts:
                            try:
                                if all(c in '0123456789ABCDEFabcdef' for c in part):
                                    decoded = bytes.fromhex(part).decode('utf-8', errors='ignore')
                                    if decoded.isprintable():
                                        decoded_parts.append(decoded)
                            except:
                                pass
                        
                        if decoded_parts:
                            hex_passwords.append(''.join(decoded_parts))
                    
                    for hp in hex_passwords:
                        try:
                            password_bytes = hp.encode('utf-8')
                            with zipfile.ZipFile(zip_file, 'r') as z2:
                                z2.extractall(output_dir, pwd=password_bytes)
                                print(f"✅ SUCCESS! Password is: {hp}")
                                break
                        except:
                            pass
                except:
                    pass

except Exception as e:
    print(f"Error: {e}")

# List extracted files
if os.path.exists(output_dir):
    extracted_files = os.listdir(output_dir)
    if extracted_files:
        print(f"\n" + "=" * 80)
        print(f"EXTRACTED FILES:")
        print("=" * 80)
        for f in extracted_files:
            filepath = os.path.join(output_dir, f)
            size = os.path.getsize(filepath) if os.path.isfile(filepath) else 0
            print(f"  {f} ({size} bytes)")
    else:
        print(f"\n❌ No files extracted. Password not found yet.")

print("\n" + "=" * 80)

