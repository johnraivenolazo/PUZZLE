#!/usr/bin/env python3
"""
Extract hidden data/text from combined images
Check for passwords, clues, or hidden messages
"""

import numpy as np
from PIL import Image
import os
import re
import zipfile

# Output directory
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

def extract_lsb_text(image_path):
    """Extract text from LSB steganography"""
    try:
        img = Image.open(image_path)
        arr = np.array(img)
        
        # Extract LSB from all pixels
        bits = arr.flatten() & 1
        
        # Group into bytes
        bytes_data = []
        for i in range(0, len(bits) - 7, 8):
            byte = 0
            for j in range(8):
                byte |= (bits[i + j] << j)
            bytes_data.append(byte)
        
        # Try to decode as text
        try:
            text = bytes(bytes_data).decode('utf-8', errors='ignore')
            # Look for readable text (at least 5 chars)
            words = re.findall(r'[a-zA-Z]{5,}', text)
            if words:
                return words
        except:
            pass
        
        return None
    except Exception as e:
        return None

def extract_text_from_lsb_planes(image_path):
    """Extract text from different bit planes"""
    try:
        img = Image.open(image_path)
        arr = np.array(img, dtype=np.uint8)
        
        # Try each bit plane (0-7)
        for bit_plane in range(8):
            bits = ((arr >> bit_plane) & 1) * 255
            bit_img = Image.fromarray(bits.astype(np.uint8))
            
            # Extract text from this plane
            bits_flat = (arr >> bit_plane) & 1
            bytes_data = []
            for i in range(0, len(bits_flat.flatten()) - 7, 8):
                byte = 0
                for j in range(8):
                    byte |= (bits_flat.flatten()[i + j] << j)
                bytes_data.append(byte)
            
            try:
                text = bytes(bytes_data).decode('utf-8', errors='ignore')
                # Look for printable ASCII text
                if re.search(r'[a-zA-Z0-9]{5,}', text):
                    return text, bit_plane
            except:
                pass
        
        return None, None
    except Exception as e:
        return None, None

def check_for_password_patterns(text):
    """Check if text contains password patterns"""
    if not text:
        return []
    
    # Look for password-like strings (3-30 alphanumeric chars)
    passwords = re.findall(r'[a-zA-Z0-9_]{3,30}', text)
    
    # Filter out common words and keep potential passwords
    common_words = {'the', 'and', 'for', 'are', 'but', 'not', 'you', 'all', 'can', 'her', 'was', 'one', 'our', 'out', 'day', 'get', 'has', 'him', 'his', 'how', 'its', 'may', 'new', 'now', 'old', 'see', 'two', 'way', 'who', 'boy', 'did', 'its', 'let', 'put', 'say', 'she', 'too', 'use'}
    
    potential_passwords = [p for p in passwords if p.lower() not in common_words and len(p) >= 3]
    return potential_passwords

print("=" * 70)
print("EXTRACTING DATA FROM COMBINED IMAGES")
print("=" * 70)

# Get all combined images
combined_images = [f for f in os.listdir(output_dir) if f.endswith('.png')]
print(f"\nFound {len(combined_images)} combined images to analyze")

all_found_passwords = set()

# Analyze each combined image
for img_file in sorted(combined_images):
    img_path = os.path.join(output_dir, img_file)
    print(f"\nAnalyzing: {img_file}")
    print("-" * 70)
    
    # Method 1: Extract text from LSB
    words = extract_lsb_text(img_path)
    if words:
        print(f"  Found words in LSB: {words[:10]}...")
        for word in words:
            if 3 <= len(word) <= 30:
                all_found_passwords.add(word.lower())
                all_found_passwords.add(word.upper())
    
    # Method 2: Extract from different bit planes
    text, bit_plane = extract_text_from_lsb_planes(img_path)
    if text:
        print(f"  Found text in bit plane {bit_plane}: {text[:100].encode('ascii', errors='ignore').decode('ascii')}...")
        passwords = check_for_password_patterns(text)
        if passwords:
            print(f"  Potential passwords: {passwords[:10]}")
            for pwd in passwords:
                if 3 <= len(pwd) <= 30:
                    all_found_passwords.add(pwd.lower())
                    all_found_passwords.add(pwd.upper())
    
    # Method 3: Try filename as password (sometimes clues are in filenames)
    base_name = os.path.splitext(img_file)[0]
    # Extract potential password from filename
    parts = re.split(r'[_-]', base_name)
    for part in parts:
        if 3 <= len(part) <= 30 and part.isalnum():
            all_found_passwords.add(part.lower())

# Try all found passwords
print("\n" + "=" * 70)
print(f"TESTING {len(all_found_passwords)} POTENTIAL PASSWORDS")
print("=" * 70)

tested = 0
for password in sorted(all_found_passwords):
    if tested % 50 == 0 and tested > 0:
        print(f"  Progress: {tested}/{len(all_found_passwords)}")
    
    # Try password
    if try_password(password, zip_file):
        exit(0)
    
    tested += 1

print(f"\n  Tested {tested} passwords, none worked")

# Also try combinations of found words
print("\n" + "=" * 70)
print("TRYING COMBINATIONS OF FOUND WORDS")
print("=" * 70)

password_list = sorted([p for p in all_found_passwords if 3 <= len(p) <= 20])
print(f"  Found {len(password_list)} unique potential password words")

# Try simple combinations (2 words max)
if len(password_list) > 0:
    combinations = []
    for p1 in password_list[:20]:  # Limit to first 20
        for p2 in password_list[:20]:
            if p1 != p2:
                combinations.extend([
                    p1 + p2,
                    p1 + "_" + p2,
                    p1 + "-" + p2,
                    p1 + p2[:5],  # First word + first 5 chars of second
                ])
    
    # Try combinations
    print(f"  Trying {len(combinations)} combinations...")
    for i, combo in enumerate(combinations[:200]):  # Limit to 200
        if 3 <= len(combo) <= 30:
            if i % 50 == 0:
                print(f"    Progress: {i}/{min(len(combinations), 200)}")
            if try_password(combo, zip_file):
                exit(0)

print("\n" + "=" * 70)
print("NO PASSWORD FOUND IN COMBINED IMAGES")
print("=" * 70)
print(f"\nFound {len(all_found_passwords)} potential password candidates")
print(f"  Top candidates: {sorted(all_found_passwords, key=len)[:20]}")

print("\nNext steps:")
print("  1. Manually inspect combined images for visible text/patterns")
print("  2. Check XOR images carefully - often reveal hidden data")
print("  3. Look at LSB extractions for hidden messages")
print("  4. Try RGB channel combinations - might reveal color-coded clues")

