#!/usr/bin/env python3
"""
Extract actual words from the 5 frames according to poem order
Maybe the frames themselves contain hidden text/words!
"""

import os
import zipfile
from PIL import Image
import numpy as np
import pytesseract
import re

zip_file = "DOWNLOADED_FILES/F89E9HWEFLKJ32.zip"
frame_files = [
    "DOWNLOADED_FILES/frame_1_hawk_enhanced.png",
    "DOWNLOADED_FILES/frame_2_fox_enhanced.png",
    "DOWNLOADED_FILES/frame_3_wolf_enhanced.png",
    "DOWNLOADED_FILES/frame_4_bear_enhanced.png",
    "DOWNLOADED_FILES/frame_5_eagle_enhanced.png"
]
frame_names = ["hawk", "fox", "wolf", "bear", "eagle"]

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
        
        # Extract LSB
        bits = arr.flatten() & 1
        
        # Group into bytes
        bytes_data = []
        for i in range(0, len(bits) - 7, 8):
            byte = 0
            for j in range(8):
                byte |= (bits[i + j] << j)
            bytes_data.append(byte)
        
        # Try to decode
        try:
            text = bytes(bytes_data).decode('utf-8', errors='ignore')
            return text
        except:
            return None
    except:
        return None

def ocr_image(image_path):
    """Try OCR on image"""
    try:
        img = Image.open(image_path)
        text = pytesseract.image_to_string(img)
        return text
    except:
        return None

print("=" * 70)
print("EXTRACT WORDS FROM FRAMES (ACCORDING TO POEM ORDER)")
print("=" * 70)

print("\nPoem order: hawk -> fox -> wolf -> bear -> eagle")
print("Instruction: 'In this order, speak the words they left behind'")

words_from_frames = []

# Extract text from each frame
for i, (frame_file, name) in enumerate(zip(frame_files, frame_names), 1):
    print(f"\n{i}. Analyzing {name} frame: {os.path.basename(frame_file)}")
    print("-" * 70)
    
    if not os.path.exists(frame_file):
        print(f"  ERROR: File not found!")
        continue
    
    # Method 1: Extract LSB text
    print("  Extracting LSB text...")
    lsb_text = extract_lsb_text(frame_file)
    if lsb_text:
        # Find words in LSB text
        words = re.findall(r'[a-zA-Z]{3,}', lsb_text)
        if words:
            print(f"    Found words in LSB: {words[:10]}")
            words_from_frames.append(words[:5] if len(words) >= 5 else words)
        else:
            print(f"    No words found in LSB")
            words_from_frames.append([])
    else:
        words_from_frames.append([])
    
    # Method 2: Try OCR (if available)
    try:
        print("  Trying OCR...")
        ocr_text = ocr_image(frame_file)
        if ocr_text:
            ocr_words = re.findall(r'[a-zA-Z]{3,}', ocr_text)
            if ocr_words:
                print(f"    Found words via OCR: {ocr_words[:10]}")
    except:
        print("    OCR not available")

# Generate passwords from extracted words
print("\n" + "=" * 70)
print("GENERATING PASSWORDS FROM EXTRACTED WORDS")
print("=" * 70)

passwords_to_try = []

if words_from_frames:
    # Method 1: First word from each frame
    first_words = []
    for words in words_from_frames:
        if words:
            first_words.append(words[0])
    
    if first_words:
        passwords_to_try.extend([
            ''.join(first_words),
            '_'.join(first_words),
            '-'.join(first_words),
        ])
        print(f"First words from each frame: {first_words}")
    
    # Method 2: Last word from each frame
    last_words = []
    for words in words_from_frames:
        if words:
            last_words.append(words[-1])
    
    if last_words:
        passwords_to_try.extend([
            ''.join(last_words),
            '_'.join(last_words),
            '-'.join(last_words),
        ])
        print(f"Last words from each frame: {last_words}")
    
    # Method 3: All words concatenated
    all_words = []
    for words in words_from_frames:
        all_words.extend(words)
    
    if all_words:
        passwords_to_try.extend([
            ''.join(all_words[:10]),  # First 10 words
            '_'.join(all_words[:10]),
        ])
        print(f"All words: {all_words[:20]}...")

# Also try poem last words as password
poem_last_words = ['high', 'wit', 'wak', 'wes', 'bleak']
passwords_to_try.extend([
    ''.join(poem_last_words),
    '_'.join(poem_last_words),
    'highwitwakwesbleak',
])

# Try all passwords
print(f"\n{'='*70}")
print(f"TESTING {len(set(passwords_to_try))} PASSWORDS")
print("=" * 70)

tested = 0
for password in sorted(set(passwords_to_try)):
    if password and 3 <= len(password) <= 50:
        if tested % 20 == 0 and tested > 0:
            print(f"  Progress: {tested}/{len(set(passwords_to_try))}")
        
        print(f"  Trying: '{password[:40]}'")
        if try_password(password, zip_file):
            exit(0)
        
        tested += 1

print(f"\n  Tested {tested} passwords")
print("\n" + "=" * 70)


