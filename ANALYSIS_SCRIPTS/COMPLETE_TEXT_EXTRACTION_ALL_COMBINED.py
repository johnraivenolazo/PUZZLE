#!/usr/bin/env python3
"""
Complete Text Extraction from All Combined Images
Check all 8 bit planes (0-7) for passwords and hidden messages
"""

import numpy as np
from PIL import Image
import os
import re
import zipfile

output_dir = "DOWNLOADED_FILES/COMBINED_FRAMES_ANALYSIS"
zip_file = "DOWNLOADED_FILES/F89E9HWEFLKJ32.zip"

def try_password(password, zip_file):
    """Try to extract ZIP with password"""
    try:
        with zipfile.ZipFile(zip_file, 'r') as zf:
            zf.extractall("DOWNLOADED_FILES/F89E9HWEFLKJ32_Extracted", pwd=password.encode('utf-8'))
            print(f"\n{'='*70}")
            print(f"*** SUCCESS! PASSWORD FOUND: {password} ***")
            print(f"{'='*70}\n")
            return True
    except:
        return False

def extract_text_from_bit_plane(image_path, bit_plane):
    """Extract text from specific bit plane"""
    try:
        img = Image.open(image_path)
        arr = np.array(img, dtype=np.uint8)
        
        # Extract specific bit plane
        bits = ((arr >> bit_plane) & 1)
        
        # Group into bytes (LSB first)
        bits_flat = bits.flatten()
        bytes_data = []
        for i in range(0, len(bits_flat) - 7, 8):
            byte = 0
            for j in range(8):
                byte |= (bits_flat[i + j] << j)
            bytes_data.append(byte)
        
        # Try to decode as text
        try:
            text = bytes(bytes_data).decode('utf-8', errors='ignore')
            return text
        except:
            # Try ASCII
            try:
                text = bytes(bytes_data).decode('ascii', errors='ignore')
                return text
            except:
                return None
    except Exception as e:
        return None

def extract_all_bit_planes(image_path):
    """Extract text from all 8 bit planes"""
    results = {}
    for bit_plane in range(8):
        text = extract_text_from_bit_plane(image_path, bit_plane)
        if text:
            results[bit_plane] = text
    return results

def find_passwords_in_text(text):
    """Find potential passwords in text"""
    if not text:
        return []
    
    # Look for password-like strings
    passwords = re.findall(r'[a-zA-Z0-9_]{3,30}', text)
    
    # Filter common words
    common = {'the', 'and', 'for', 'are', 'but', 'not', 'you', 'all', 'can', 'her', 'was', 'one', 'our', 'out', 'day', 'get', 'has', 'him', 'his', 'how', 'its', 'may', 'new', 'now', 'old', 'see', 'two', 'way', 'who', 'boy', 'did', 'its', 'let', 'put', 'say', 'she', 'too', 'use', 'this', 'that', 'with', 'from', 'have', 'been', 'were', 'what', 'when', 'where', 'which', 'there', 'their', 'these', 'those', 'they', 'them', 'then', 'than', 'thus', 'will', 'would', 'could', 'should', 'shall'}
    
    potential = []
    for pwd in passwords:
        pwd_lower = pwd.lower()
        if pwd_lower not in common and 3 <= len(pwd) <= 30 and any(c.isalnum() for c in pwd):
            potential.append(pwd)
    
    return potential

print("=" * 70)
print("COMPLETE TEXT EXTRACTION FROM ALL COMBINED IMAGES")
print("=" * 70)

# Get all combined images
combined_images = [f for f in os.listdir(output_dir) if f.endswith('.png')]
print(f"\nFound {len(combined_images)} combined images to analyze")

all_found_passwords = set()
all_text_findings = []

# Analyze each combined image
for img_file in sorted(combined_images):
    img_path = os.path.join(output_dir, img_file)
    print(f"\nAnalyzing: {img_file}")
    print("-" * 70)
    
    # Extract from all 8 bit planes
    bit_plane_texts = extract_all_bit_planes(img_path)
    
    if bit_plane_texts:
        print(f"  Found text in bit planes: {list(bit_plane_texts.keys())}")
        
        for bit_plane, text in bit_plane_texts.items():
            # Look for passwords
            passwords = find_passwords_in_text(text)
            
            if passwords:
                print(f"    Bit plane {bit_plane}: Found {len(passwords)} potential passwords")
                print(f"      Top passwords: {passwords[:10]}")
                
                # Save findings
                all_text_findings.append({
                    'image': img_file,
                    'bit_plane': bit_plane,
                    'passwords': passwords,
                    'text_preview': text[:200]
                })
                
                # Add to password list
                for pwd in passwords:
                    if 3 <= len(pwd) <= 30:
                        all_found_passwords.add(pwd.lower())
                        all_found_passwords.add(pwd.upper())

# Try all found passwords
print("\n" + "=" * 70)
print(f"TESTING {len(all_found_passwords)} POTENTIAL PASSWORDS")
print("=" * 70)

if all_found_passwords:
    tested = 0
    for password in sorted(all_found_passwords):
        if tested % 50 == 0 and tested > 0:
            print(f"  Progress: {tested}/{len(all_found_passwords)}")
        
        if try_password(password, zip_file):
            exit(0)
        
        tested += 1
    print(f"  Tested {tested} passwords, none worked")
else:
    print("  No passwords found in text extraction")

# Save findings to file
findings_file = "FINDINGS/TEXT_EXTRACTION_FROM_COMBINED_IMAGES.txt"
with open(findings_file, 'w', encoding='utf-8') as f:
    f.write("=" * 70 + "\n")
    f.write("TEXT EXTRACTION FROM COMBINED IMAGES - FINDINGS\n")
    f.write("=" * 70 + "\n\n")
    
    for finding in all_text_findings:
        f.write(f"Image: {finding['image']}\n")
        f.write(f"Bit Plane: {finding['bit_plane']}\n")
        f.write(f"Passwords Found: {finding['passwords']}\n")
        f.write(f"Text Preview: {finding['text_preview']}\n")
        f.write("-" * 70 + "\n\n")

print(f"\nFindings saved to: {findings_file}")
print(f"Total passwords found: {len(all_found_passwords)}")
print(f"Total findings: {len(all_text_findings)}")


