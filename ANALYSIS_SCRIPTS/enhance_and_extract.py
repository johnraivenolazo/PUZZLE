#!/usr/bin/env python3
"""
Enhance brightness/contrast and extract text using various methods
Save enhanced images for visual inspection
"""

from PIL import Image, ImageEnhance, ImageFilter
import numpy as np
import re

img_path = "u8x31u98x11xx12.png"

print("=" * 70)
print("ENHANCING IMAGE AND EXTRACTING TEXT")
print("=" * 70)

img = Image.open(img_path)
print(f"\nImage size: {img.size}")
print(f"Image mode: {img.mode}")

width, height = img.size

# Convert to RGB if needed
if img.mode == 'RGBA':
    background = Image.new('RGB', img.size, (0, 0, 0))
    background.paste(img, mask=img.split()[3])
    img_rgb = background
else:
    img_rgb = img

print("\n" + "=" * 70)
print("CREATING ENHANCED IMAGES FOR VISUAL INSPECTION")
print("=" * 70)

img_array = np.array(img_rgb)

# Method 1: Extract and enhance red channel
print("\n1. Creating enhanced red channel image...")
red_channel = img_array[:, :, 0]
red_only = Image.fromarray(red_channel, 'L')

# Enhance brightness (15x for maximum visibility)
enhancer = ImageEnhance.Brightness(red_only)
bright_red = enhancer.enhance(15.0)

# Enhance contrast
contrast_enhancer = ImageEnhance.Contrast(bright_red)
high_contrast_red = contrast_enhancer.enhance(3.0)

# Apply sharpening
sharp = ImageEnhance.Sharpness(high_contrast_red)
sharp_red = sharp.enhance(2.0)

sharp_red.save("enhanced_red_channel_max.png")
print("   Saved: enhanced_red_channel_max.png")

# Method 2: Enhance full image with red focus
print("\n2. Creating enhanced full image (red-focused)...")
enhanced_array = img_array.copy()
# Maximize red channel
enhanced_array[:, :, 0] = np.clip(enhanced_array[:, :, 0] * 10, 0, 255)
# Minimize other channels
enhanced_array[:, :, 1] = np.clip(enhanced_array[:, :, 1] * 0.3, 0, 255)
enhanced_array[:, :, 2] = np.clip(enhanced_array[:, :, 2] * 0.3, 0, 255)

enhanced_img = Image.fromarray(enhanced_array.astype(np.uint8))

# Brightness and contrast
enhancer = ImageEnhance.Brightness(enhanced_img)
bright_img = enhancer.enhance(5.0)
contrast_enhancer = ImageEnhance.Contrast(bright_img)
final_img = contrast_enhancer.enhance(3.0)
sharp = ImageEnhance.Sharpness(final_img)
sharp_img = sharp.enhance(2.0)

sharp_img.save("enhanced_full_red_focus_max.png")
print("   Saved: enhanced_full_red_focus_max.png")

# Method 3: Extract individual frame regions and enhance
print("\n3. Creating enhanced frame regions...")

# Define frame regions
frame_top = height // 4
frame_bottom = height // 2
frame_count = 5
center_x = width // 2
frame_width = width // 7
frame_spacing = width // 6

expected_words = ["SEND", "YOUR", "FULL", "REAL", "NAME"]
frame_names = ["Hawk", "Fox", "Wolf", "Bear", "Eagle"]

for frame_idx in range(frame_count):
    frame_name = frame_names[frame_idx]
    expected = expected_words[frame_idx]
    
    # Estimate frame position
    frame_left_margin = center_x - (frame_spacing * 2.5)
    frame_left = int(frame_left_margin + (frame_idx * frame_spacing))
    frame_right = int(frame_left + frame_width)
    
    # Extract frame region
    frame_region = img_rgb.crop((frame_left, frame_top, frame_right, frame_bottom))
    
    # Extract red channel from frame
    frame_array = np.array(frame_region)
    frame_red = frame_array[:, :, 0]
    frame_red_img = Image.fromarray(frame_red, 'L')
    
    # Maximize brightness (20x)
    enhancer = ImageEnhance.Brightness(frame_red_img)
    bright_frame = enhancer.enhance(20.0)
    
    # Maximize contrast
    contrast_enhancer = ImageEnhance.Contrast(bright_frame)
    high_contrast_frame = contrast_enhancer.enhance(5.0)
    
    # Sharpen
    sharp = ImageEnhance.Sharpness(high_contrast_frame)
    sharp_frame = sharp.enhance(3.0)
    
    # Save individual frame
    filename = f"frame_{frame_idx+1}_{frame_name.lower()}_enhanced.png"
    sharp_frame.save(filename)
    print(f"   Frame {frame_idx+1} ({frame_name}): {filename}")

print("\n" + "=" * 70)
print("TEXT EXTRACTION ATTEMPTS")
print("=" * 70)

# Method 4: Try extracting text using pixel value patterns
print("\n4. Pixel value pattern analysis...")

# Extract red channel LSB but with different bit positions
red_channel = img_array[:, :, 0]

# Try different bit positions (not just LSB)
for bit_pos in range(1, 4):  # Check bits 1-3
    bit_mask = 1 << bit_pos
    bit_data = (red_channel >> bit_pos) & 1
    
    # Flatten and convert to bytes
    bits = bit_data.flatten()
    chars = []
    
    for i in range(0, min(len(bits), 3000), 8):
        byte_bits = bits[i:i+8]
        if len(byte_bits) < 8:
            break
        byte_val = int(''.join(map(str, byte_bits)), 2)
        if 65 <= byte_val <= 90:  # Uppercase letters
            chars.append(chr(byte_val))
        elif 97 <= byte_val <= 122:  # Lowercase letters
            chars.append(chr(byte_val).upper())
        elif byte_val == 32:  # Space
            chars.append(' ')
        elif byte_val == 0:
            break
        else:
            break
    
    text = ''.join(chars).strip()
    text_clean = re.sub(r'[^A-Z ]', ' ', text)
    text_clean = ' '.join(text_clean.split())
    
    if text_clean and len(text_clean) > 3:
        print(f"\n   Bit position {bit_pos}:")
        print(f"   {text_clean[:200]}")
        
        # Check for expected words
        expected = ["SEND", "YOUR", "FULL", "REAL", "NAME"]
        found = []
        for word in expected:
            if word in text_clean:
                found.append(word)
                print(f"     ✓ Found: {word}")
        
        if len(found) >= 3:
            print(f"\n   ✓✓✓ FOUND {len(found)}/5 words at bit position {bit_pos}!")

# Method 5: Try extracting from red glow pixels only (high red values)
print("\n5. Red glow pixel extraction...")

red_channel = img_array[:, :, 0]
# Find pixels with high red values (the glow)
glow_threshold = np.percentile(red_channel, 85)  # Top 15% red pixels
glow_mask = red_channel > glow_threshold

if np.sum(glow_mask) > 0:
    print(f"   Found {np.sum(glow_mask)} glow pixels")
    
    # Extract LSB from glow pixels
    glow_lsb = (red_channel[glow_mask]) & 1
    bits = glow_lsb.flatten()
    
    chars = []
    for i in range(0, min(len(bits), 2000), 8):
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
    
    text = ''.join(chars).strip()
    text_clean = re.sub(r'[^A-Z ]', ' ', text)
    text_clean = ' '.join(text_clean.split())
    
    if text_clean:
        print(f"   Extracted from glow pixels:")
        print(f"   {text_clean[:200]}")
        
        expected = ["SEND", "YOUR", "FULL", "REAL", "NAME"]
        found = []
        for word in expected:
            if word in text_clean:
                found.append(word)
                print(f"     ✓ Found: {word}")
        
        if len(found) >= 3:
            print(f"\n   ✓✓✓ FOUND {len(found)}/5 words in glow pixels!")

print("\n" + "=" * 70)
print("VERIFICATION SUMMARY")
print("=" * 70)

print("\n✓ Enhanced images saved for visual inspection:")
print("   - enhanced_red_channel_max.png")
print("   - enhanced_full_red_focus_max.png")
print("   - frame_1_hawk_enhanced.png through frame_5_eagle_enhanced.png")

print("\n→ Please visually inspect these images to verify:")
print("   Frame 1 (Hawk): Should show 'SEND'")
print("   Frame 2 (Fox): Should show 'YOUR'")
print("   Frame 3 (Wolf): Should show 'FULL'")
print("   Frame 4 (Bear): Should show 'REAL'")
print("   Frame 5 (Eagle): Should show 'NAME'")

print("\n" + "=" * 70)

img.close()




