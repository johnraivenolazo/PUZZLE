#!/usr/bin/env python3
"""
Extract text from frames in POEM ORDER: hawk → fox → wolf → bear → eagle
Then combine them to form the message
"""

import numpy as np
from PIL import Image
import os
import re

# Poem order: hawk → fox → wolf → bear → eagle
frame_files_poem_order = [
    "DOWNLOADED_FILES/frame_1_hawk_enhanced.png",  # 1. hawk
    "DOWNLOADED_FILES/frame_2_fox_enhanced.png",   # 2. fox
    "DOWNLOADED_FILES/frame_3_wolf_enhanced.png",  # 3. wolf
    "DOWNLOADED_FILES/frame_4_bear_enhanced.png",  # 4. bear
    "DOWNLOADED_FILES/frame_5_eagle_enhanced.png", # 5. eagle
]

frame_names = ["hawk", "fox", "wolf", "bear", "eagle"]

output_file = "FINDINGS/TEXT_EXTRACTED_FROM_FRAMES_POEM_ORDER.txt"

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
    except:
        return None

def extract_words_from_text(text):
    """Extract readable words from text"""
    if not text:
        return []
    
    # Find words (3+ letters)
    words = re.findall(r'[a-zA-Z]{3,}', text)
    return words

print("=" * 70)
print("EXTRACT TEXT FROM FRAMES IN POEM ORDER")
print("=" * 70)
print("\nPoem order: hawk → fox → wolf → bear → eagle")
print("Looking for 'the words they left behind'\n")

all_extracted_text = []
all_words = []

# Extract text from each frame in poem order
for i, (frame_file, name) in enumerate(zip(frame_files_poem_order, frame_names), 1):
    print(f"{i}. Analyzing {name.upper()} frame...")
    print("-" * 70)
    
    if not os.path.exists(frame_file):
        print(f"  ERROR: {frame_file} not found!")
        continue
    
    frame_text = {
        'frame': name,
        'file': os.path.basename(frame_file),
        'lsb_text': None,
        'bit_planes': {},
        'words': []
    }
    
    # Method 1: Extract LSB text
    print("  Extracting LSB text...")
    lsb_text = extract_lsb_text(frame_file)
    if lsb_text:
        # Look for readable text
        words = extract_words_from_text(lsb_text)
        if words:
            print(f"    Found {len(words)} words in LSB")
            print(f"    Sample words: {words[:10]}")
            frame_text['lsb_text'] = lsb_text[:500]  # First 500 chars
            frame_text['words'] = words
            all_words.extend(words)
    
    # Method 2: Extract from all bit planes (0-7)
    print("  Extracting from all bit planes...")
    for bit_plane in range(8):
        text = extract_bit_plane_text(frame_file, bit_plane)
        if text:
            words = extract_words_from_text(text)
            if words:
                print(f"    Bit plane {bit_plane}: Found {len(words)} words")
                frame_text['bit_planes'][bit_plane] = {
                    'text': text[:500],
                    'words': words[:20]
                }
                all_words.extend(words)
    
    all_extracted_text.append(frame_text)
    print()

# Combine text in poem order
print("=" * 70)
print("COMBINING EXTRACTED TEXT IN POEM ORDER")
print("=" * 70)

combined_text = []
combined_words = []

for frame_data in all_extracted_text:
    name = frame_data['frame']
    
    # Collect all words from this frame
    frame_words = frame_data['words'].copy()
    for bit_plane_data in frame_data['bit_planes'].values():
        frame_words.extend(bit_plane_data.get('words', []))
    
    if frame_words:
        combined_words.append(f"[{name}]: {', '.join(set(frame_words[:10]))}")
    
    # Collect text
    if frame_data['lsb_text']:
        combined_text.append(f"[{name}] LSB: {frame_data['lsb_text'][:200]}...")

print("\nWords extracted from each frame:")
for word_list in combined_words:
    print(f"  {word_list}")

# Try to form phrases
print("\n" + "=" * 70)
print("ATTEMPTING TO FORM MESSAGE")
print("=" * 70)

# Get unique words
unique_words = list(set(all_words))

print(f"\nTotal unique words found: {len(unique_words)}")
print(f"Sample words: {unique_words[:30]}")

# Try first word from each frame
first_words = []
for frame_data in all_extracted_text:
    if frame_data['words']:
        first_words.append(frame_data['words'][0])

if first_words:
    print(f"\nFirst word from each frame: {first_words}")
    message1 = ''.join(first_words)
    message2 = ' '.join(first_words)
    print(f"Combined: {message1}")
    print(f"With spaces: {message2}")

# Try last word from each frame
last_words = []
for frame_data in all_extracted_text:
    if frame_data['words']:
        last_words.append(frame_data['words'][-1])

if last_words:
    print(f"\nLast word from each frame: {last_words}")
    message3 = ''.join(last_words)
    message4 = ' '.join(last_words)
    print(f"Combined: {message3}")
    print(f"With spaces: {message4}")

# Save findings
with open(output_file, 'w', encoding='utf-8') as f:
    f.write("=" * 70 + "\n")
    f.write("TEXT EXTRACTED FROM FRAMES IN POEM ORDER\n")
    f.write("=" * 70 + "\n\n")
    f.write("Poem order: hawk → fox → wolf → bear → eagle\n\n")
    
    for frame_data in all_extracted_text:
        f.write(f"\n{frame_data['frame'].upper()} ({frame_data['file']})\n")
        f.write("-" * 70 + "\n")
        
        if frame_data['lsb_text']:
            f.write(f"LSB Text:\n{frame_data['lsb_text'][:1000]}\n\n")
        
        if frame_data['words']:
            f.write(f"Words found: {', '.join(frame_data['words'][:30])}\n\n")
        
        for bit_plane, data in frame_data['bit_planes'].items():
            f.write(f"Bit plane {bit_plane}:\n")
            f.write(f"  Text: {data['text'][:200]}...\n")
            f.write(f"  Words: {', '.join(data['words'][:10])}\n\n")
    
    f.write("\n" + "=" * 70 + "\n")
    f.write("COMBINED RESULTS\n")
    f.write("=" * 70 + "\n\n")
    
    if first_words:
        f.write(f"First words: {' '.join(first_words)}\n")
        f.write(f"Combined: {''.join(first_words)}\n\n")
    
    if last_words:
        f.write(f"Last words: {' '.join(last_words)}\n")
        f.write(f"Combined: {''.join(last_words)}\n\n")
    
    f.write(f"All unique words: {', '.join(unique_words[:50])}\n")

print(f"\n{'='*70}")
print(f"FINDINGS SAVED TO: {output_file}")
print(f"{'='*70}")

print("\nNext: Check the extracted text file and try combining words!")
print("Maybe the words form a message or code!")


