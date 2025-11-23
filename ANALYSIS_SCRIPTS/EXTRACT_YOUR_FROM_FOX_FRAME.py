#!/usr/bin/env python3
"""
Extract "YOUR" from Frame 2 (Fox) - User confirmed it's there!
Careful extraction from all bit planes and methods
"""

import numpy as np
from PIL import Image
import os
import re

fox_frame = "DOWNLOADED_FILES/frame_2_fox_enhanced.png"

def extract_lsb_text(image_path):
    """Extract text from LSB steganography"""
    try:
        img = Image.open(image_path)
        arr = np.array(img)
        
        # Extract LSB
        bits = arr.flatten() & 1
        
        # Group into bytes (LSB first)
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
            try:
                text = bytes(bytes_data).decode('ascii', errors='ignore')
                return text
            except:
                return None
    except Exception as e:
        return None

def extract_bit_plane_text(image_path, bit_plane):
    """Extract text from specific bit plane"""
    try:
        img = Image.open(image_path)
        arr = np.array(img, dtype=np.uint8)
        
        # Extract specific bit plane
        bits = ((arr >> bit_plane) & 1)
        
        # Group into bytes
        bits_flat = bits.flatten()
        bytes_data = []
        for i in range(0, len(bits_flat) - 7, 8):
            byte = 0
            for j in range(8):
                byte |= (bits_flat[i + j] << j)
            bytes_data.append(byte)
        
        # Try to decode
        try:
            text = bytes(bytes_data).decode('utf-8', errors='ignore')
            return text
        except:
            try:
                text = bytes(bytes_data).decode('ascii', errors='ignore')
                return text
            except:
                return None
    except Exception as e:
        return None

print("=" * 70)
print("EXTRACTING 'YOUR' FROM FOX FRAME (Frame 2)")
print("=" * 70)

if not os.path.exists(fox_frame):
    print(f"ERROR: {fox_frame} not found!")
    exit(1)

print(f"\nAnalyzing: {fox_frame}")

# Method 1: Extract LSB text
print("\n1. EXTRACTING LSB TEXT:")
print("-" * 70)
lsb_text = extract_lsb_text(fox_frame)
if lsb_text:
    # Look for "YOUR" or "your"
    if "YOUR" in lsb_text or "your" in lsb_text.lower():
        print("  *** FOUND 'YOUR' IN LSB TEXT! ***")
        # Find context around "YOUR"
        idx = lsb_text.lower().find("your")
        if idx != -1:
            start = max(0, idx - 50)
            end = min(len(lsb_text), idx + 100)
            print(f"\n  Context: {lsb_text[start:end]}")
    else:
        print(f"  LSB text extracted ({len(lsb_text)} chars)")
        print(f"  Sample: {lsb_text[:200]}")
        # Look for any text patterns
        words = re.findall(r'[a-zA-Z]{3,}', lsb_text)
        if words:
            print(f"  Words found: {words[:20]}")
else:
    print("  No readable LSB text found")

# Method 2: Extract from all bit planes (0-7)
print("\n2. EXTRACTING FROM ALL BIT PLANES (0-7):")
print("-" * 70)
found_your = False
for bit_plane in range(8):
    text = extract_bit_plane_text(fox_frame, bit_plane)
    if text:
        # Look for "YOUR" or "your"
        if "YOUR" in text or "your" in text.lower():
            print(f"  *** FOUND 'YOUR' IN BIT PLANE {bit_plane}! ***")
            found_your = True
            # Find context around "YOUR"
            idx = text.lower().find("your")
            if idx != -1:
                start = max(0, idx - 50)
                end = min(len(text), idx + 100)
                print(f"\n  Bit plane {bit_plane} context:")
                print(f"  {text[start:end]}")
                
                # Extract full readable text around it
                # Look for complete sentence/phrase
                sentences = re.findall(r'[^.!?]*your[^.!?]*[.!?]?', text, re.IGNORECASE)
                if sentences:
                    print(f"\n  Sentences/phrases with 'your':")
                    for sentence in sentences[:10]:
                        print(f"    {sentence.strip()}")
                
                # Look for words around "your"
                words = re.findall(r'[a-zA-Z]{2,}', text[max(0, idx-100):idx+100])
                if words:
                    print(f"\n  Words near 'your': {words[:15]}")
        else:
            words = re.findall(r'[a-zA-Z]{3,}', text)
            if words and len(words) > 0:
                # Show if we found something interesting
                unique_words = list(set(words))[:10]
                print(f"  Bit plane {bit_plane}: Found {len(words)} words (sample: {unique_words})")

if found_your:
    print("\n  *** SUCCESS! Found 'YOUR' in Fox frame! ***")
else:
    print("\n  'YOUR' not found in any bit plane")
    print("  Trying alternative extraction methods...")

# Method 3: Try different byte grouping
print("\n3. TRYING ALTERNATIVE EXTRACTION METHODS:")
print("-" * 70)
try:
    img = Image.open(fox_frame)
    arr = np.array(img)
    
    # Try extracting from different bit positions
    # Maybe MSB instead of LSB?
    msb_bits = (arr >> 7) & 1
    msb_flat = msb_bits.flatten()
    msb_bytes = []
    for i in range(0, len(msb_flat) - 7, 8):
        byte = 0
        for j in range(8):
            byte |= (msb_flat[i + j] << j)
        msb_bytes.append(byte)
    
    try:
        msb_text = bytes(msb_bytes).decode('utf-8', errors='ignore')
        if "YOUR" in msb_text or "your" in msb_text.lower():
            print("  *** FOUND 'YOUR' IN MSB! ***")
            idx = msb_text.lower().find("your")
            print(f"  Context: {msb_text[max(0, idx-50):idx+100]}")
    except:
        pass
except:
    pass

print("\n" + "=" * 70)
print("EXTRACTION COMPLETE")
print("=" * 70)

if found_your:
    print("\n*** CONFIRMED: 'YOUR' found in Fox frame! ***")
    print("This confirms the poem clue - Frame 2 (Fox) contains 'YOUR'")
    print("\nNext: Extract text from ALL frames in poem order:")
    print("  1. Hawk → ?")
    print("  2. Fox → YOUR")
    print("  3. Wolf → ?")
    print("  4. Bear → ?")
    print("  5. Eagle → ?")
else:
    print("\nPlease check manually - 'YOUR' should be visible in Fox frame!")


