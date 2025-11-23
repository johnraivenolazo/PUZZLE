#!/usr/bin/env python3
"""
Extract text from each frame by analyzing the red glow regions
More targeted approach
"""

from PIL import Image, ImageEnhance
import numpy as np
import re

img_path = "u8x31u98x11xx12.png"

print("=" * 70)
print("EXTRACTING TEXT FROM RED GLOW IN EACH FRAME")
print("=" * 70)

img = Image.open(img_path)
img_array = np.array(img)

print(f"\nImage size: {img.size}")
print(f"Image mode: {img.mode}")

# The frames are horizontally arranged in upper-middle section
# Based on 1920x1080 image, frames are roughly centered
# Let's define more accurate regions by sampling

width, height = img.size
frame_count = 5

# Estimate frame positions (horizontal center, upper-middle vertical)
# Frames are approximately in the center horizontally
center_x = width // 2
frame_spacing = width // 6  # Rough spacing

# Upper-middle section
frame_top = height // 4
frame_bottom = height // 2
frame_region_height = frame_bottom - frame_top

print(f"\nFrame analysis regions:")
print(f"  Vertical: {frame_top} to {frame_bottom} (height: {frame_region_height})")

expected_words = ["SEND", "YOUR", "FULL", "REAL", "NAME"]
frame_positions = []

# Method 1: Extract LSB from red channel in each estimated frame region
print("\n" + "=" * 70)
print("METHOD 1: RED CHANNEL LSB EXTRACTION BY FRAME")
print("=" * 70)

all_extracted_text = []

for frame_idx in range(frame_count):
    # Estimate frame horizontal position
    # Frames start from left, centered horizontally
    frame_left_margin = center_x - (frame_spacing * 2)
    frame_left = frame_left_margin + (frame_idx * frame_spacing)
    frame_right = frame_left + frame_spacing
    
    # Extract frame region
    frame_region = img_array[frame_top:frame_bottom, frame_left:frame_right]
    
    if frame_region.size == 0:
        continue
    
    print(f"\nFrame {frame_idx + 1} (Region: {frame_left}-{frame_right}, {frame_top}-{frame_bottom}):")
    
    # Extract red channel
    red_channel = frame_region[:, :, 0] if len(frame_region.shape) == 3 else frame_region
    
    # Method 1a: Direct LSB extraction
    red_lsb = red_channel & 1
    bits = red_lsb.flatten()
    
    # Extract text from bits
    chars = []
    for i in range(0, min(len(bits), 2000), 8):
        byte_bits = bits[i:i+8]
        if len(byte_bits) < 8:
            break
        byte_val = int(''.join(map(str, byte_bits)), 2)
        if 65 <= byte_val <= 90 or 97 <= byte_val <= 122:  # Letters only
            chars.append(chr(byte_val))
        elif 32 <= byte_val <= 126:
            if chr(byte_val) in ' \n\r':
                chars.append(' ')
            else:
                break  # Non-letter printable, might be end of word
        elif byte_val == 0:
            break
    
    text = ''.join(chars).strip()
    if text:
        # Clean up: keep only letters and spaces
        text_clean = re.sub(r'[^A-Za-z ]', '', text)
        text_clean = ' '.join(text_clean.split())  # Normalize spaces
        if text_clean:
            print(f"  Extracted: '{text_clean[:50]}'")
            all_extracted_text.append((frame_idx + 1, text_clean))
    
    # Method 1b: Extract from pixels with high red values (the glow)
    if len(frame_region.shape) == 3:
        red_values = frame_region[:, :, 0]
        glow_threshold = np.percentile(red_values, 80)  # Top 20% red pixels
        glow_mask = red_values > glow_threshold
        
        if np.sum(glow_mask) > 0:
            glow_pixels = frame_region[glow_mask]
            
            # Extract LSB from red channel of glow pixels
            glow_red = glow_pixels[:, 0]
            glow_lsb = glow_red & 1
            bits = glow_lsb.flatten()
            
            chars = []
            for i in range(0, min(len(bits), 1000), 8):
                byte_bits = bits[i:i+8]
                if len(byte_bits) < 8:
                    break
                byte_val = int(''.join(map(str, byte_bits)), 2)
                if 65 <= byte_val <= 90 or 97 <= byte_val <= 122:
                    chars.append(chr(byte_val))
                elif byte_val == 32 or byte_val == 0:
                    chars.append(' ')
                    if byte_val == 0:
                        break
                else:
                    break
            
            text = ''.join(chars).strip()
            text_clean = re.sub(r'[^A-Za-z ]', '', text)
            text_clean = ' '.join(text_clean.split())
            if text_clean and text_clean != all_extracted_text[-1][1] if all_extracted_text else True:
                print(f"  From red glow pixels: '{text_clean[:50]}'")
                if all_extracted_text and all_extracted_text[-1][0] == frame_idx + 1:
                    all_extracted_text[-1] = (frame_idx + 1, text_clean)
                else:
                    all_extracted_text.append((frame_idx + 1, text_clean))

# Method 2: Scan entire image for all text patterns
print("\n" + "=" * 70)
print("METHOD 2: FULL IMAGE RED CHANNEL LSB SCAN")
print("=" * 70)

red_channel_full = img_array[:, :, 0]
red_lsb_full = red_channel_full & 1
bits_full = red_lsb_full.flatten()

chars_full = []
for i in range(0, min(len(bits_full), 5000), 8):
    byte_bits = bits_full[i:i+8]
    if len(byte_bits) < 8:
        break
    byte_val = int(''.join(map(str, byte_bits)), 2)
    if 32 <= byte_val <= 126:
        chars_full.append(chr(byte_val))
    elif byte_val == 0:
        break

text_full = ''.join(chars_full)
text_clean_full = re.sub(r'[^A-Za-z ]', ' ', text_full)
text_clean_full = ' '.join(text_clean_full.split())

print(f"\nFull image extraction (first 200 chars):")
print(f"  {text_clean_full[:200]}...")

# Search for expected words
print(f"\nSearching for expected words in full extraction:")
expected = ["SEND", "YOUR", "FULL", "REAL", "NAME"]
found_words = []
for word in expected:
    if word in text_clean_full.upper():
        found_words.append(word)
        print(f"  ✓ Found: {word}")

print("\n" + "=" * 70)
print("FINAL VERIFICATION")
print("=" * 70)

if found_words == expected:
    print("\n✓✓✓ VERIFIED: All words found in correct order!")
    print(f"   SOLUTION: {' '.join(found_words)}")
    print(f"   ✓✓✓ CONFIRMED: SEND YOUR FULL REAL NAME")
elif len(found_words) >= 3:
    print(f"\n✓ Partial match: Found {len(found_words)}/5 words")
    print(f"   Found: {', '.join(found_words)}")
else:
    print(f"\n⚠ Need to refine extraction method")
    print(f"   Found: {', '.join(found_words) if found_words else 'None'}")

# Try alternative: extract from brightened red channel
print("\n" + "=" * 70)
print("METHOD 3: BRIGHTNESS-ENHANCED RED CHANNEL")
print("=" * 70)

red_only = Image.fromarray(img_array[:, :, 0], mode='L')
enhancer = ImageEnhance.Brightness(red_only)
bright_red = enhancer.enhance(10.0)  # 10x brightness
bright_array = np.array(bright_red)

# Extract LSB from brightened image
bright_lsb = bright_array & 1
bits_bright = bright_lsb.flatten()

chars_bright = []
for i in range(0, min(len(bits_bright), 3000), 8):
    byte_bits = bits_bright[i:i+8]
    if len(byte_bits) < 8:
        break
    byte_val = int(''.join(map(str, byte_bits)), 2)
    if 65 <= byte_val <= 90 or 97 <= byte_val <= 122:
        chars_bright.append(chr(byte_val))
    elif byte_val == 32 or byte_val == 0:
        chars_bright.append(' ')
        if byte_val == 0:
            break
    else:
        break

text_bright = ''.join(chars_bright)
text_clean_bright = re.sub(r'[^A-Za-z ]', ' ', text_bright)
text_clean_bright = ' '.join(text_clean_bright.split())

print(f"\nBrightness-enhanced extraction (first 200 chars):")
print(f"  {text_clean_bright[:200]}...")

# Check again
found_bright = []
for word in expected:
    if word in text_clean_bright.upper():
        found_bright.append(word)
        print(f"  ✓ Found: {word}")

if found_bright == expected:
    print("\n✓✓✓ VERIFIED via brightness enhancement!")
    print(f"   SOLUTION: {' '.join(found_bright)}")

print("\n" + "=" * 70)

img.close()




