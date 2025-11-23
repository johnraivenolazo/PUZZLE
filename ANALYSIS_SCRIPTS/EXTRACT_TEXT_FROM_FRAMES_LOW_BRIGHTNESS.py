#!/usr/bin/env python3
"""
Extract hidden text from frames using LOW BRIGHTNESS
User confirmed: In dark screenshots, words like "SEND" and "NAME" glow faintly
The frames need LOWER brightness to reveal hidden text!
"""

import numpy as np
from PIL import Image, ImageEnhance, ImageOps
import os
import re

# Poem order: hawk → fox → wolf → bear → eagle
frame_files = [
    "DOWNLOADED_FILES/frame_1_hawk_enhanced.png",
    "DOWNLOADED_FILES/frame_2_fox_enhanced.png",  # Has "YOUR"
    "DOWNLOADED_FILES/frame_3_wolf_enhanced.png",
    "DOWNLOADED_FILES/frame_4_bear_enhanced.png",
    "DOWNLOADED_FILES/frame_5_eagle_enhanced.png",
]

frame_names = ["hawk", "fox", "wolf", "bear", "eagle"]

def extract_text_from_dark_image(image_path):
    """Extract text from image with low brightness settings"""
    try:
        img = Image.open(image_path).convert('L')  # Grayscale
        
        results = {}
        
        # Method 1: Reduce brightness (make darker)
        for brightness_level in [0.1, 0.2, 0.3, 0.4, 0.5]:
            enhancer = ImageEnhance.Brightness(img)
            dark_img = enhancer.enhance(brightness_level)
            
            # Increase contrast to make text visible
            contrast_enhancer = ImageEnhance.Contrast(dark_img)
            high_contrast = contrast_enhancer.enhance(3.0)
            
            # Convert to array and extract LSB
            arr = np.array(high_contrast, dtype=np.uint8)
            
            # Extract LSB
            bits = arr.flatten() & 1
            bytes_data = []
            for i in range(0, len(bits) - 7, 8):
                byte = 0
                for j in range(8):
                    byte |= (bits[i + j] << j)
                bytes_data.append(byte)
            
            try:
                text = bytes(bytes_data).decode('utf-8', errors='ignore')
                if text and len(text.strip()) > 10:
                    results[f'brightness_{brightness_level}'] = text
            except:
                pass
        
        # Method 2: Invert and darken
        inverted = ImageOps.invert(img)
        for brightness_level in [0.1, 0.2, 0.3]:
            enhancer = ImageEnhance.Brightness(inverted)
            dark_inv = enhancer.enhance(brightness_level)
            contrast_enhancer = ImageEnhance.Contrast(dark_inv)
            high_contrast = contrast_enhancer.enhance(3.0)
            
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
                if text and len(text.strip()) > 10:
                    results[f'inverted_brightness_{brightness_level}'] = text
            except:
                pass
        
        # Method 3: Extract from all bit planes with low brightness
        for bit_plane in range(8):
            arr = np.array(img, dtype=np.uint8)
            
            # Reduce brightness first
            arr_dark = (arr * 0.3).astype(np.uint8)  # Make darker
            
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
                if text and len(text.strip()) > 10:
                    # Look for readable words
                    words = re.findall(r'\b[A-Za-z]{3,}\b', text)
                    if words:
                        results[f'bitplane_{bit_plane}_dark'] = text
            except:
                pass
        
        return results
    except Exception as e:
        return {}

print("=" * 70)
print("EXTRACT TEXT FROM FRAMES WITH LOW BRIGHTNESS")
print("=" * 70)
print("\nUser confirmed:")
print("  - In dark screenshots, words like 'SEND' and 'NAME' glow faintly")
print("  - Frames need LOWER brightness to reveal hidden text")
print("  - Fox frame contains 'YOUR'")
print("\nPoem order: hawk -> fox -> wolf -> bear -> eagle\n")

all_frames_text = []

# Extract from each frame in poem order
for i, (frame_file, name) in enumerate(zip(frame_files, frame_names), 1):
    print(f"{i}. {name.upper()} frame:")
    print("-" * 70)
    
    if not os.path.exists(frame_file):
        print(f"  ERROR: {frame_file} not found!")
        continue
    
    results = extract_text_from_dark_image(frame_file)
    
    if results:
        print(f"  Found text in {len(results)} extraction methods")
        
        # Look for key words
        key_words = ['SEND', 'NAME', 'YOUR', 'FULL', 'REAL', 'THE', 'AND', 'THE']
        found_keywords = []
        all_text = ""
        
        for method, text in results.items():
            all_text += text + " "
            
            # Check for key words
            for keyword in key_words:
                if keyword in text or keyword.lower() in text.lower():
                    if keyword not in found_keywords:
                        found_keywords.append(keyword)
                        # Find context
                        idx = text.lower().find(keyword.lower())
                        if idx != -1:
                            context = text[max(0, idx-30):idx+50]
                            print(f"    Found '{keyword}' in {method}: {context[:60]}...")
        
        if found_keywords:
            print(f"\n  *** KEY WORDS FOUND: {found_keywords} ***")
        
        # Extract all readable words
        words = re.findall(r'\b[A-Za-z]{3,}\b', all_text)
        unique_words = sorted(list(set([w for w in words if w.isalpha()])))
        
        if unique_words:
            print(f"\n  All words found: {unique_words[:20]}")
            all_frames_text.append((name, unique_words, all_text[:500]))
        else:
            print(f"  No readable words extracted")
    else:
        print(f"  No text extracted with low brightness methods")
    
    print()

# Combine words in poem order
print("=" * 70)
print("COMBINING WORDS FROM FRAMES (POEM ORDER)")
print("=" * 70)

combined_words = []
for name, words, text_preview in all_frames_text:
    print(f"\n{name.upper()}:")
    print(f"  Words: {words[:15]}")
    
    # Look for specific important words
    important = ['SEND', 'YOUR', 'FULL', 'REAL', 'NAME', 'THE', 'AND']
    found_important = [w for w in words if w.upper() in important]
    
    if found_important:
        print(f"  *** Important words: {found_important} ***")
        combined_words.extend(found_important)
    elif words:
        # Take first substantial word
        substantial = [w for w in words if len(w) >= 4]
        if substantial:
            combined_words.append(substantial[0])
        else:
            combined_words.append(words[0])

if combined_words:
    print("\n" + "=" * 70)
    print("COMBINED PHRASE FROM POEM ORDER:")
    print("=" * 70)
    
    phrase1 = ' '.join(combined_words)
    phrase2 = ''.join(combined_words)
    phrase3 = '_'.join(combined_words)
    
    print(f"\nWith spaces: {phrase1}")
    print(f"Combined: {phrase2}")
    print(f"With underscores: {phrase3}")
    
    # Save results
    output_file = "FINDINGS/TEXT_FROM_FRAMES_LOW_BRIGHTNESS.txt"
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write("=" * 70 + "\n")
        f.write("TEXT EXTRACTED FROM FRAMES (LOW BRIGHTNESS)\n")
        f.write("=" * 70 + "\n\n")
        f.write("Poem order: hawk → fox → wolf → bear → eagle\n\n")
        
        for name, words, text_preview in all_frames_text:
            f.write(f"{name.upper()}:\n")
            f.write(f"  Words: {', '.join(words[:30])}\n")
            f.write(f"  Text preview: {text_preview[:200]}...\n\n")
        
        f.write("\n" + "=" * 70 + "\n")
        f.write("COMBINED PHRASE\n")
        f.write("=" * 70 + "\n\n")
        f.write(f"With spaces: {phrase1}\n")
        f.write(f"Combined: {phrase2}\n")
        f.write(f"With underscores: {phrase3}\n")
    
    print(f"\nSaved to: {output_file}")

print("\n" + "=" * 70)
print("EXTRACTION COMPLETE")
print("=" * 70)
print("\nNote: If 'SEND', 'YOUR', 'NAME' appear, they might form:")
print("  'SEND YOUR [word] NAME' or similar")
print("  This connects to the original LSB: 'SEND YOUR FULL REAL NAME'")

