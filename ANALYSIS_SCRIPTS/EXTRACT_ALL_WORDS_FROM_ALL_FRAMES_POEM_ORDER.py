#!/usr/bin/env python3
"""
Extract ALL words from ALL frames in poem order
User confirmed Fox frame has "YOUR"
Let's find all words from each frame!
"""

import numpy as np
from PIL import Image
import os
import re

# Poem order: hawk → fox → wolf → bear → eagle
frame_files = [
    "DOWNLOADED_FILES/frame_1_hawk_enhanced.png",  # 1. hawk
    "DOWNLOADED_FILES/frame_2_fox_enhanced.png",   # 2. fox (CONFIRMED: has "YOUR")
    "DOWNLOADED_FILES/frame_3_wolf_enhanced.png",  # 3. wolf
    "DOWNLOADED_FILES/frame_4_bear_enhanced.png",  # 4. bear
    "DOWNLOADED_FILES/frame_5_eagle_enhanced.png", # 5. eagle
]

frame_names = ["hawk", "fox", "wolf", "bear", "eagle"]

def extract_bit_plane_text(image_path, bit_plane):
    """Extract text from specific bit plane"""
    try:
        img = Image.open(image_path)
        arr = np.array(img, dtype=np.uint8)
        bits = ((arr >> bit_plane) & 1)
        bits_flat = bits.flatten()
        bytes_data = []
        for i in range(0, len(bits_flat) - 7, 8):
            byte = 0
            for j in range(8):
                byte |= (bits_flat[i + j] << j)
            bytes_data.append(byte)
        try:
            return bytes(bytes_data).decode('utf-8', errors='ignore')
        except:
            try:
                return bytes(bytes_data).decode('ascii', errors='ignore')
            except:
                return None
    except:
        return None

print("=" * 70)
print("EXTRACT ALL WORDS FROM ALL FRAMES (POEM ORDER)")
print("=" * 70)
print("\nPoem order: hawk -> fox -> wolf -> bear -> eagle")
print("User confirmed: Fox frame contains 'YOUR'\n")

all_frames_words = []

# Extract from each frame in poem order
for i, (frame_file, name) in enumerate(zip(frame_files, frame_names), 1):
    print(f"{i}. {name.upper()} frame:")
    print("-" * 70)
    
    if not os.path.exists(frame_file):
        print(f"  ERROR: {frame_file} not found!")
        continue
    
    frame_words = []
    
    # Check all bit planes (0-7)
    for bit_plane in range(8):
        text = extract_bit_plane_text(frame_file, bit_plane)
        if text:
            # Look for readable words
            words = re.findall(r'[a-zA-Z]{2,}', text)
            if words:
                # Filter for meaningful words
                meaningful = [w for w in words if len(w) >= 3 and any(c.islower() for c in w)]
                if meaningful:
                    frame_words.extend(meaningful)
                    
                    # Check for specific important words
                    if name == "fox" and ("YOUR" in text or "your" in text.lower()):
                        print(f"  *** Bit plane {bit_plane}: FOUND 'YOUR'! ***")
                        idx = text.lower().find("your")
                        print(f"  Context: {text[max(0, idx-30):idx+50]}")
    
    # Get unique words
    unique_words = list(set(frame_words))
    
    if unique_words:
        print(f"  Found {len(unique_words)} unique words: {unique_words[:15]}")
        all_frames_words.append((name, unique_words))
    else:
        print(f"  No readable words found")
    
    print()

# Combine words in poem order
print("=" * 70)
print("WORDS FROM EACH FRAME (POEM ORDER)")
print("=" * 70)

combined_phrase = []
for name, words in all_frames_words:
    print(f"\n{name.upper()}: {words[:20]}")
    
    # Try to find most likely word (longest, most common letters)
    if words:
        # Filter for common English words or important words
        likely_words = [w for w in words if len(w) >= 4]
        if likely_words:
            # Take longest or most common
            best_word = max(likely_words, key=lambda w: len(w))
            combined_phrase.append(best_word)
            print(f"  → Likely word: {best_word}")
        elif words:
            combined_phrase.append(words[0])
            print(f"  → First word: {words[0]}")

print("\n" + "=" * 70)
print("COMBINED PHRASE FROM POEM ORDER")
print("=" * 70)

if combined_phrase:
    phrase1 = ' '.join(combined_phrase)
    phrase2 = ''.join(combined_phrase)
    phrase3 = '_'.join(combined_phrase)
    
    print(f"\nWith spaces: {phrase1}")
    print(f"Combined: {phrase2}")
    print(f"With underscores: {phrase3}")
    
    # Save to file
    output_file = "FINDINGS/WORDS_EXTRACTED_ALL_FRAMES_POEM_ORDER.txt"
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write("=" * 70 + "\n")
        f.write("WORDS EXTRACTED FROM ALL FRAMES (POEM ORDER)\n")
        f.write("=" * 70 + "\n\n")
        f.write("Poem order: hawk → fox → wolf → bear → eagle\n\n")
        
        for name, words in all_frames_words:
            f.write(f"{name.upper()}:\n")
            f.write(f"  {', '.join(words[:30])}\n\n")
        
        f.write("\n" + "=" * 70 + "\n")
        f.write("COMBINED PHRASE\n")
        f.write("=" * 70 + "\n\n")
        f.write(f"With spaces: {phrase1}\n")
        f.write(f"Combined: {phrase2}\n")
        f.write(f"With underscores: {phrase3}\n")
    
    print(f"\nSaved to: {output_file}")
else:
    print("\nNo words extracted - need manual inspection!")

print("\n" + "=" * 70)
print("NEXT: Confirm words from other frames!")
print("=" * 70)

