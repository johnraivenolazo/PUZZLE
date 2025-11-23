#!/usr/bin/env python3
"""
Deep extraction of "YOUR" from Fox frame and all words from all frames
User confirmed: Fox frame contains "YOUR"
"""

import numpy as np
from PIL import Image, ImageEnhance
import os
import re

frame_files = [
    "DOWNLOADED_FILES/frame_1_hawk_enhanced.png",
    "DOWNLOADED_FILES/frame_2_fox_enhanced.png",  # CONFIRMED: has "YOUR"
    "DOWNLOADED_FILES/frame_3_wolf_enhanced.png",
    "DOWNLOADED_FILES/frame_4_bear_enhanced.png",
    "DOWNLOADED_FILES/frame_5_eagle_enhanced.png",
]

frame_names = ["hawk", "fox", "wolf", "bear", "eagle"]

def extract_all_bit_planes(image_path):
    """Extract text from all bit planes"""
    results = {}
    try:
        img = Image.open(image_path)
        arr = np.array(img, dtype=np.uint8)
        
        for bit_plane in range(8):
            bits = ((arr >> bit_plane) & 1)
            bits_flat = bits.flatten()
            bytes_data = []
            
            # Try different byte groupings
            for offset in [0, 1, 2, 3, 4, 5, 6, 7]:  # Try different starting positions
                bytes_list = []
                for i in range(offset, len(bits_flat) - 7, 8):
                    byte = 0
                    for j in range(8):
                        if i + j < len(bits_flat):
                            byte |= (bits_flat[i + j] << j)
                    bytes_list.append(byte)
                
                try:
                    text = bytes(bytes_list).decode('utf-8', errors='ignore')
                    if text and len(text.strip()) > 0:
                        if offset not in results:
                            results[offset] = {}
                        results[offset][bit_plane] = text
                        
                        # Check for "YOUR"
                        if "YOUR" in text or "your" in text:
                            return results, bit_plane, offset, text
                except:
                    pass
        
        return results, None, None, None
    except Exception as e:
        return {}, None, None, None

print("=" * 70)
print("DEEP EXTRACTION: FINDING 'YOUR' IN FOX FRAME")
print("=" * 70)

fox_frame = frame_files[1]  # Frame 2: Fox

print(f"\nAnalyzing: {os.path.basename(fox_frame)}")

results, bit_plane, offset, text = extract_all_bit_planes(fox_frame)

if text and ("YOUR" in text or "your" in text):
    print(f"\n*** SUCCESS! FOUND 'YOUR' ***")
    print(f"Bit plane: {bit_plane}, Offset: {offset}")
    print(f"\nText found:")
    print("-" * 70)
    
    # Find all occurrences of "your"
    idx = text.lower().find("your")
    while idx != -1:
        start = max(0, idx - 50)
        end = min(len(text), idx + 100)
        context = text[start:end]
        print(f"\nContext around 'your' (position {idx}):")
        print(f"  {context}")
        
        # Extract sentence/phrase
        sentence_match = re.search(r'[^.!?\n]*your[^.!?\n]*[.!?\n]?', context, re.IGNORECASE)
        if sentence_match:
            print(f"\n  Sentence: {sentence_match.group().strip()}")
        
        # Look for words before and after
        words_before = re.findall(r'\b[a-zA-Z]+\b', text[max(0, idx-100):idx])
        words_after = re.findall(r'\b[a-zA-Z]+\b', text[idx:idx+100])
        
        if words_before:
            print(f"  Words before: {words_before[-5:]}")
        if words_after:
            print(f"  Words after: {words_after[:5]}")
        
        # Find next occurrence
        idx = text.lower().find("your", idx + 1)
    
    print("\n" + "=" * 70)
    print("FULL TEXT EXTRACTED FROM FOX FRAME:")
    print("=" * 70)
    print(text[:500])  # First 500 chars
    
else:
    print("\n'YOUR' not found with standard extraction")
    print("Trying alternative methods...")
    
    # Try enhanced image
    try:
        img = Image.open(fox_frame)
        # Enhance contrast
        enhancer = ImageEnhance.Contrast(img)
        enhanced = enhancer.enhance(2.0)
        
        # Try extracting again
        enhanced_arr = np.array(enhanced, dtype=np.uint8)
        for bit_plane in range(8):
            bits = ((enhanced_arr >> bit_plane) & 1)
            bits_flat = bits.flatten()
            bytes_data = []
            for i in range(0, len(bits_flat) - 7, 8):
                byte = 0
                for j in range(8):
                    byte |= (bits_flat[i + j] << j)
                bytes_data.append(byte)
            
            try:
                text = bytes(bytes_data).decode('utf-8', errors='ignore')
                if "YOUR" in text or "your" in text:
                    print(f"  Found 'YOUR' in enhanced bit plane {bit_plane}!")
                    print(f"  Context: {text[text.lower().find('your')-30:text.lower().find('your')+50]}")
                    break
            except:
                pass
    except:
        pass

print("\n" + "=" * 70)
print("NOW EXTRACTING FROM ALL FRAMES IN POEM ORDER")
print("=" * 70)

all_words = []

for i, (frame_file, name) in enumerate(zip(frame_files, frame_names), 1):
    print(f"\n{i}. {name.upper()}:")
    print("-" * 70)
    
    if not os.path.exists(frame_file):
        print(f"  ERROR: File not found!")
        continue
    
    results, _, _, text = extract_all_bit_planes(frame_file)
    
    # Collect all words from all bit planes
    frame_words = set()
    for offset_data in results.values():
        for bit_plane, text_data in offset_data.items():
            words = re.findall(r'\b[A-Za-z]{3,}\b', text_data)
            frame_words.update([w for w in words if w.isalpha()])
    
    frame_words = sorted(list(frame_words))
    
    if frame_words:
        print(f"  Found {len(frame_words)} unique words: {frame_words[:20]}")
        all_words.append((name, frame_words))
    else:
        print(f"  No readable words found")

# Combine in poem order
print("\n" + "=" * 70)
print("WORDS FROM EACH FRAME (POEM ORDER)")
print("=" * 70)

combined = []
for name, words in all_words:
    print(f"\n{name.upper()}: {words[:15]}")
    if words:
        # Take first substantial word (4+ letters)
        substantial = [w for w in words if len(w) >= 4]
        if substantial:
            combined.append(substantial[0])
        else:
            combined.append(words[0])

if combined:
    print("\n" + "=" * 70)
    print("COMBINED PHRASE:")
    print("=" * 70)
    print(f"\nWith spaces: {' '.join(combined)}")
    print(f"Combined: {''.join(combined)}")
    print(f"With underscores: {'_'.join(combined)}")
    
    # Save
    with open("FINDINGS/ALL_WORDS_FROM_FRAMES_POEM_ORDER.txt", 'w', encoding='utf-8') as f:
        f.write("=" * 70 + "\n")
        f.write("WORDS FROM ALL FRAMES (POEM ORDER)\n")
        f.write("=" * 70 + "\n\n")
        for name, words in all_words:
            f.write(f"{name.upper()}: {', '.join(words[:30])}\n\n")
        f.write("\nCombined: " + ' '.join(combined) + "\n")
    
    print(f"\nSaved to: FINDINGS/ALL_WORDS_FROM_FRAMES_POEM_ORDER.txt")

print("\n" + "=" * 70)
print("CONFIRMED: Fox frame should contain 'YOUR'")
print("Please check frames manually if extraction didn't find it!")
print("=" * 70)


