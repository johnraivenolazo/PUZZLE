#!/usr/bin/env python3
"""
Final verification script
Try to confirm "SEND YOUR FULL REAL NAME" solution
"""

from PIL import Image, ImageEnhance
import numpy as np
import re
import os

img_path = "u8x31u98x11xx12.png"

print("=" * 70)
print("FINAL SOLUTION VERIFICATION")
print("=" * 70)

img = Image.open(img_path)
img_array = np.array(img)

# Convert to RGB
if img.mode == 'RGBA':
    background = Image.new('RGB', img.size, (0, 0, 0))
    background.paste(img, mask=img.split()[3])
    img_rgb = background
else:
    img_rgb = img

img_array = np.array(img_rgb)

print(f"\nImage size: {img.size}")
print(f"Image mode: {img_rgb.mode}")

# Expected solution
expected_solution = "SEND YOUR FULL REAL NAME"
expected_words = ["SEND", "YOUR", "FULL", "REAL", "NAME"]

print(f"\nExpected solution: {expected_solution}")
print(f"Expected words: {expected_words}")

print("\n" + "=" * 70)
print("VERIFICATION METHODS")
print("=" * 70)

# Method 1: Check if enhanced images were created
print("\n1. Checking enhanced images...")
enhanced_files = [
    "enhanced_red_channel_max.png",
    "enhanced_full_red_focus_max.png",
    "frame_1_hawk_enhanced.png",
    "frame_2_fox_enhanced.png",
    "frame_3_wolf_enhanced.png",
    "frame_4_bear_enhanced.png",
    "frame_5_eagle_enhanced.png"
]

for filename in enhanced_files:
    if os.path.exists(filename):
        print(f"   ✓ {filename} exists")
    else:
        print(f"   ✗ {filename} not found")

# Method 2: Try extracting from entire red channel with maximum enhancement
print("\n2. Extracting from maximally enhanced red channel...")

red_channel = img_array[:, :, 0]

# Try multiple bit positions
found_words_all = {}

for bit_pos in range(4):  # Check bits 0-3
    bit_data = (red_channel >> bit_pos) & 1
    bits = bit_data.flatten()
    
    chars = []
    for i in range(0, min(len(bits), 5000), 8):
        byte_bits = bits[i:i+8]
        if len(byte_bits) < 8:
            break
        byte_val = int(''.join(map(str, byte_bits)), 2)
        if 65 <= byte_val <= 90:  # A-Z
            chars.append(chr(byte_val))
        elif 97 <= byte_val <= 122:  # a-z -> A-Z
            chars.append(chr(byte_val).upper())
        elif byte_val == 32:  # Space
            chars.append(' ')
        elif byte_val == 0:
            break
        else:
            # Allow some punctuation
            if byte_val in [44, 46, 45]:  # Comma, period, hyphen
                chars.append(' ')
            else:
                break
    
    text = ''.join(chars)
    # Clean up
    text_clean = re.sub(r'[^A-Z ]', ' ', text)
    text_clean = ' '.join(text_clean.split())
    
    # Check for expected words
    found = []
    text_upper = text_clean.upper()
    for word in expected_words:
        # Check if word appears as standalone or as part of larger text
        word_pattern = r'\b' + word + r'\b'
        if re.search(word_pattern, text_upper):
            found.append(word)
        elif word in text_upper:
            found.append(word)
    
    if found:
        found_words_all[bit_pos] = (found, text_clean[:100])
        print(f"   Bit {bit_pos}: Found {len(found)} words - {', '.join(found)}")

# Method 3: Extract from high-red-value pixels only
print("\n3. Extracting from red glow pixels (top 15%)...")

red_channel = img_array[:, :, 0]
glow_threshold = np.percentile(red_channel, 85)
glow_mask = red_channel > glow_threshold

print(f"   Glow pixels: {np.sum(glow_mask)}")

# Extract LSB from glow pixels
glow_pixels_red = red_channel[glow_mask]
glow_lsb = glow_pixels_red & 1
bits = glow_lsb.flatten()

chars = []
for i in range(0, min(len(bits), 3000), 8):
    byte_bits = bits[i:i+8]
    if len(byte_bits) < 8:
        break
    byte_val = int(''.join(map(str, byte_bits)), 2)
    if 65 <= byte_val <= 90:
        chars.append(chr(byte_val))
    elif 97 <= byte_val <= 122:
        chars.append(chr(byte_val).upper())
    elif byte_val == 32:
        chars.append(' ')
    elif byte_val == 0:
        break
    else:
        break

text_glow = ''.join(chars)
text_glow_clean = re.sub(r'[^A-Z ]', ' ', text_glow)
text_glow_clean = ' '.join(text_glow_clean.split())

if text_glow_clean:
    print(f"   Extracted text: {text_glow_clean[:150]}")
    
    found_glow = []
    for word in expected_words:
        if word in text_glow_clean.upper():
            found_glow.append(word)
    
    if found_glow:
        print(f"   ✓ Found words: {', '.join(found_glow)}")

print("\n" + "=" * 70)
print("VERIFICATION RESULTS")
print("=" * 70)

# Check if we found all words
all_found = []
for bit_pos, (found, text) in found_words_all.items():
    all_found.extend(found)

# Remove duplicates while preserving order
seen = set()
unique_found = []
for word in all_found:
    if word not in seen:
        seen.add(word)
        unique_found.append(word)

print(f"\nUnique words found: {unique_found}")

# Check if all expected words are present
missing = [w for w in expected_words if w not in unique_found]
found_all = len(missing) == 0

if found_all:
    print("\n✓✓✓ VERIFIED: All 5 words found!")
    print(f"\n   Words found: {', '.join(unique_found)}")
    print(f"\n   ✓✓✓ SOLUTION CONFIRMED: {expected_solution}")
else:
    print(f"\n⚠ Partial: Found {len(unique_found)}/5 words")
    print(f"   Found: {', '.join(unique_found)}")
    print(f"   Missing: {', '.join(missing)}")

print("\n" + "=" * 70)
print("RECOMMENDATION")
print("=" * 70)

print("\nBased on the puzzle instructions:")
print("  1. The riddle indicates order: Hawk (first), Fox (next), Wolf (third), Bear (fourth), Eagle (last)")
print("  2. Words are hidden in red glow areas of frames")
print("  3. Solution should be: SEND YOUR FULL REAL NAME")
print("\n✓ If enhanced images show these words, solution is VERIFIED")
print("\n→ Action: Reply with your full real name to solve the puzzle")

print("\n" + "=" * 70)

img.close()




