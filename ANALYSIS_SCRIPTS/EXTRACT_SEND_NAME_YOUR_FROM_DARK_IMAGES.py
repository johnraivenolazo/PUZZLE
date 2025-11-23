#!/usr/bin/env python3
"""
Extract SEND, YOUR, NAME from dark images
User confirmed these words glow faintly in dark screenshots
"""

import numpy as np
from PIL import Image, ImageEnhance, ImageOps
import os
import re

# Check darker blend image
darker_blend = "DOWNLOADED_FILES/COMBINED_FRAMES_ANALYSIS/1_blend_darker.png"

# Individual frames
frame_files = [
    "DOWNLOADED_FILES/frame_1_hawk_enhanced.png",
    "DOWNLOADED_FILES/frame_2_fox_enhanced.png",  # Has "YOUR"
    "DOWNLOADED_FILES/frame_3_wolf_enhanced.png",
    "DOWNLOADED_FILES/frame_4_bear_enhanced.png",
    "DOWNLOADED_FILES/frame_5_eagle_enhanced.png",
]

frame_names = ["hawk", "fox", "wolf", "bear", "eagle"]

def extract_all_text_methods(image_path):
    """Try all extraction methods to find SEND, YOUR, NAME"""
    results = []
    
    try:
        img = Image.open(image_path).convert('L')
        
        # Method 1: Very dark (brightness 0.1-0.3)
        for bright in [0.1, 0.15, 0.2, 0.25, 0.3]:
            enhancer = ImageEnhance.Brightness(img)
            dark = enhancer.enhance(bright)
            contrast = ImageEnhance.Contrast(dark)
            high_contrast = contrast.enhance(5.0)
            
            # Extract LSB
            arr = np.array(high_contrast, dtype=np.uint8)
            bits = arr.flatten() & 1
            bytes_data = []
            for i in range(0, len(bits) - 7, 8):
                byte = 0
                for j in range(8):
                    byte |= (bits[i + j] << j)
                bytes_data.append(byte)
            
            try:
                text = bytes(bytes_data).decode('utf-8', errors='ignore')
                if text:
                    results.append(('dark_brightness_' + str(bright), text))
            except:
                pass
        
        # Method 2: Invert then darken
        inverted = ImageOps.invert(img)
        for bright in [0.1, 0.2, 0.3]:
            enhancer = ImageEnhance.Brightness(inverted)
            dark = enhancer.enhance(bright)
            contrast = ImageEnhance.Contrast(dark)
            high_contrast = contrast.enhance(5.0)
            
            arr = np.array(high_contrast, dtype=np.uint8)
            bits = arr.flatten() & 1
            bytes_data = []
            for i in range(0, len(bits) - 7, 8):
                byte = 0
                for j in range(8):
                    byte |= (bits[i + j] << j)
                bytes_data.append(byte)
            
            try:
                text = bytes(bytes_data).decode('utf-8', errors='ignore')
                if text:
                    results.append(('inverted_dark_' + str(bright), text))
            except:
                pass
        
        # Method 3: All bit planes with dark processing
        for bit_plane in range(8):
            arr = np.array(img, dtype=np.uint8)
            # Darken
            arr_dark = (arr * 0.2).astype(np.uint8)
            bits = ((arr_dark >> bit_plane) & 1)
            bits_flat = bits.flatten()
            bytes_data = []
            for i in range(0, len(bits_flat) - 7, 8):
                byte = 0
                for j in range(8):
                    byte |= (bits_flat[i + j] << j)
                bytes_data.append(byte)
            
            try:
                text = bytes(bytes_data).decode('utf-8', errors='ignore')
                if text and len(text.strip()) > 5:
                    results.append((f'bitplane_{bit_plane}_dark', text))
            except:
                pass
        
        return results
    except Exception as e:
        return []

print("=" * 70)
print("EXTRACT SEND, YOUR, NAME FROM DARK IMAGES")
print("=" * 70)

# Check darker blend image first
if os.path.exists(darker_blend):
    print(f"\n1. Checking darker blend image: {os.path.basename(darker_blend)}")
    print("-" * 70)
    
    results = extract_all_text_methods(darker_blend)
    
    for method, text in results:
        # Look for SEND, YOUR, NAME
        if "SEND" in text or "send" in text.lower():
            print(f"  *** Found 'SEND' in {method}! ***")
            idx = text.lower().find("send")
            print(f"  Context: {text[max(0, idx-30):idx+50]}")
        
        if "YOUR" in text or "your" in text.lower():
            print(f"  *** Found 'YOUR' in {method}! ***")
            idx = text.lower().find("your")
            print(f"  Context: {text[max(0, idx-30):idx+50]}")
        
        if "NAME" in text or "name" in text.lower():
            print(f"  *** Found 'NAME' in {method}! ***")
            idx = text.lower().find("name")
            print(f"  Context: {text[max(0, idx-30):idx+50]}")

# Check individual frames
print("\n" + "=" * 70)
print("CHECKING INDIVIDUAL FRAMES FOR SEND, YOUR, NAME")
print("=" * 70)

all_found_words = []

for i, (frame_file, name) in enumerate(zip(frame_files, frame_names), 1):
    print(f"\n{i}. {name.upper()} frame:")
    print("-" * 70)
    
    if not os.path.exists(frame_file):
        print(f"  ERROR: File not found!")
        continue
    
    results = extract_all_text_methods(frame_file)
    
    frame_words = []
    found_send = False
    found_your = False
    found_name = False
    
    for method, text in results:
        # Check for key words
        if "SEND" in text or "send" in text.lower():
            if not found_send:
                found_send = True
                print(f"  *** Found 'SEND' in {method}! ***")
                idx = text.lower().find("send")
                context = text[max(0, idx-40):idx+60]
                print(f"  Context: {context}")
                frame_words.append("SEND")
        
        if "YOUR" in text or "your" in text.lower():
            if not found_your:
                found_your = True
                print(f"  *** Found 'YOUR' in {method}! ***")
                idx = text.lower().find("your")
                context = text[max(0, idx-40):idx+60]
                print(f"  Context: {context}")
                frame_words.append("YOUR")
        
        if "NAME" in text or "name" in text.lower():
            if not found_name:
                found_name = True
                print(f"  *** Found 'NAME' in {method}! ***")
                idx = text.lower().find("name")
                context = text[max(0, idx-40):idx+60]
                print(f"  Context: {context}")
                frame_words.append("NAME")
        
        # Extract all readable words
        words = re.findall(r'\b[A-Za-z]{3,}\b', text)
        frame_words.extend([w for w in words if w.isalpha() and w.upper() not in frame_words])
    
    if frame_words:
        unique_words = list(set(frame_words))
        print(f"\n  All words found: {unique_words[:20]}")
        all_found_words.append((name, unique_words))
    else:
        print(f"  No readable words found")

# Combine in poem order
print("\n" + "=" * 70)
print("WORDS FROM EACH FRAME (POEM ORDER)")
print("=" * 70)

combined = []
for name, words in all_found_words:
    print(f"\n{name.upper()}: {words[:15]}")
    
    # Prioritize SEND, YOUR, NAME
    important = [w for w in words if w.upper() in ['SEND', 'YOUR', 'NAME', 'FULL', 'REAL']]
    if important:
        combined.extend(important)
        print(f"  *** Important: {important} ***")
    elif words:
        # Take longest word
        longest = max(words, key=len)
        combined.append(longest)
        print(f"  -> Selected: {longest}")

if combined:
    print("\n" + "=" * 70)
    print("COMBINED PHRASE:")
    print("=" * 70)
    print(f"\nWith spaces: {' '.join(combined)}")
    print(f"Combined: {''.join(combined)}")
    print(f"With underscores: {'_'.join(combined)}")
    
    # Save
    with open("FINDINGS/SEND_YOUR_NAME_EXTRACTION.txt", 'w', encoding='utf-8') as f:
        f.write("=" * 70 + "\n")
        f.write("SEND, YOUR, NAME EXTRACTION FROM DARK IMAGES\n")
        f.write("=" * 70 + "\n\n")
        for name, words in all_found_words:
            f.write(f"{name.upper()}: {', '.join(words[:30])}\n\n")
        f.write(f"\nCombined: {' '.join(combined)}\n")
    
    print(f"\nSaved to: FINDINGS/SEND_YOUR_NAME_EXTRACTION.txt")

print("\n" + "=" * 70)
print("EXTRACTION COMPLETE")
print("=" * 70)

