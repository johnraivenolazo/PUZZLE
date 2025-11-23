#!/usr/bin/env python3
"""
Enhance brightness and use OCR to extract text from red glow areas
Since words are visible when brightness is increased, they're likely low-contrast, not LSB
"""

from PIL import Image, ImageEnhance, ImageFilter
import numpy as np
import pytesseract
import os

# Try to handle tesseract path issues
try:
    # Common Windows paths
    possible_paths = [
        r"C:\Program Files\Tesseract-OCR\tesseract.exe",
        r"C:\Program Files (x86)\Tesseract-OCR\tesseract.exe",
        r"C:\Users\{}\AppData\Local\Tesseract-OCR\tesseract.exe".format(os.getenv('USERNAME', '')),
    ]
    for path in possible_paths:
        if os.path.exists(path):
            pytesseract.pytesseract.tesseract_cmd = path
            break
except:
    pass

img_path = "u8x31u98x11xx12.png"

print("=" * 70)
print("BRIGHTNESS ENHANCEMENT + OCR EXTRACTION")
print("=" * 70)

img = Image.open(img_path)
print(f"\nImage size: {img.size}")
print(f"Image mode: {img.mode}")

width, height = img.size

# Convert to RGB for processing (remove alpha)
if img.mode == 'RGBA':
    # Create white background
    background = Image.new('RGB', img.size, (0, 0, 0))  # Black background to preserve dark theme
    background.paste(img, mask=img.split()[3])  # Use alpha as mask
    img_rgb = background
else:
    img_rgb = img

print("\n" + "=" * 70)
print("METHOD 1: BRIGHTNESS-ENHANCED RED CHANNEL OCR")
print("=" * 70)

# Extract red channel
img_array = np.array(img_rgb)
red_channel = img_array[:, :, 0]
red_only = Image.fromarray(red_channel, 'L')

# Enhance brightness significantly (10x)
enhancer = ImageEnhance.Brightness(red_only)
bright_red = enhancer.enhance(10.0)

# Enhance contrast
contrast_enhancer = ImageEnhance.Contrast(bright_red)
high_contrast = contrast_enhancer.enhance(2.0)

# Save enhanced image for visual inspection
high_contrast.save("enhanced_red_channel.png")
print("  Saved enhanced red channel to: enhanced_red_channel.png")

# Try OCR on enhanced red channel
try:
    text_red = pytesseract.image_to_string(high_contrast, config='--psm 6')
    print(f"\n  OCR Text from enhanced red channel:")
    print(f"  {text_red[:500]}")
    
    # Check for expected words
    expected = ["SEND", "YOUR", "FULL", "REAL", "NAME"]
    text_upper = text_red.upper()
    found = []
    for word in expected:
        if word in text_upper:
            found.append(word)
            print(f"    ✓ Found: {word}")
    
    if found:
        print(f"\n  Found words: {', '.join(found)}")
except Exception as e:
    print(f"  OCR failed: {e}")

print("\n" + "=" * 70)
print("METHOD 2: ENHANCED FULL IMAGE (RED-FOCUSED) OCR")
print("=" * 70)

# Enhance full RGB image with red focus
img_array = np.array(img_rgb)

# Boost red channel significantly
enhanced_array = img_array.copy()
enhanced_array[:, :, 0] = np.clip(enhanced_array[:, :, 0] * 5, 0, 255)  # 5x red
enhanced_array[:, :, 1] = np.clip(enhanced_array[:, :, 1] * 0.5, 0, 255)  # Reduce green
enhanced_array[:, :, 2] = np.clip(enhanced_array[:, :, 2] * 0.5, 0, 255)  # Reduce blue

enhanced_img = Image.fromarray(enhanced_array.astype(np.uint8))

# Brightness and contrast
enhancer = ImageEnhance.Brightness(enhanced_img)
bright_img = enhancer.enhance(3.0)
contrast_enhancer = ImageEnhance.Contrast(bright_img)
final_img = contrast_enhancer.enhance(2.0)

# Save for inspection
final_img.save("enhanced_full_red_focus.png")
print("  Saved enhanced full image (red-focused) to: enhanced_full_red_focus.png")

try:
    text_full = pytesseract.image_to_string(final_img, config='--psm 6')
    print(f"\n  OCR Text from enhanced full image:")
    print(f"  {text_full[:500]}")
    
    # Check for expected words
    text_upper = text_full.upper()
    found = []
    for word in expected:
        if word in text_upper:
            found.append(word)
            print(f"    ✓ Found: {word}")
    
    if found:
        print(f"\n  Found words: {', '.join(found)}")
except Exception as e:
    print(f"  OCR failed: {e}")

print("\n" + "=" * 70)
print("METHOD 3: FRAME-SPECIFIC REGIONS (BRIGHTNESS-ENHANCED)")
print("=" * 70)

# Define frame regions more accurately
# Frames are in upper-middle section, horizontally arranged
frame_top = height // 4
frame_bottom = height // 2
frame_region_height = frame_bottom - frame_top

# Estimate frame horizontal positions (center horizontally)
frame_count = 5
center_x = width // 2
frame_width = width // 7  # Approximate frame width
frame_spacing = width // 6

expected_words = ["SEND", "YOUR", "FULL", "REAL", "NAME"]
found_words = []

for frame_idx in range(frame_count):
    # Estimate frame position (frames are roughly centered)
    frame_left_margin = center_x - (frame_spacing * 2.5)
    frame_left = int(frame_left_margin + (frame_idx * frame_spacing))
    frame_right = int(frame_left + frame_width)
    
    # Extract frame region
    frame_region = img_rgb.crop((frame_left, frame_top, frame_right, frame_bottom))
    
    # Extract red channel
    frame_array = np.array(frame_region)
    frame_red = frame_array[:, :, 0]
    frame_red_img = Image.fromarray(frame_red, 'L')
    
    # Enhance brightness (10x)
    enhancer = ImageEnhance.Brightness(frame_red_img)
    bright_frame = enhancer.enhance(10.0)
    
    # Enhance contrast
    contrast_enhancer = ImageEnhance.Contrast(bright_frame)
    high_contrast_frame = contrast_enhancer.enhance(3.0)
    
    # Save individual frame
    high_contrast_frame.save(f"frame_{frame_idx+1}_enhanced.png")
    print(f"\n  Frame {frame_idx + 1} ({frame_left}-{frame_right}, {frame_top}-{frame_bottom}):")
    print(f"    Saved to: frame_{frame_idx+1}_enhanced.png")
    
    # Try OCR
    try:
        text = pytesseract.image_to_string(high_contrast_frame, config='--psm 8')
        text_clean = text.strip().upper()
        print(f"    OCR: '{text_clean[:30]}'")
        
        # Check for expected word
        expected = expected_words[frame_idx]
        if expected in text_clean:
            found_words.append(expected)
            print(f"    ✓✓✓ FOUND: {expected}")
        else:
            print(f"    Expected: {expected}")
    except Exception as e:
        print(f"    OCR failed: {e}")

print("\n" + "=" * 70)
print("VERIFICATION RESULTS")
print("=" * 70)

if len(found_words) == 5:
    print(f"\n✓✓✓ VERIFIED! All 5 words found:")
    print(f"   {', '.join(found_words)}")
    print(f"\n✓✓✓ SOLUTION: {' '.join(found_words)}")
    print(f"✓✓✓ CONFIRMED: SEND YOUR FULL REAL NAME")
elif len(found_words) > 0:
    print(f"\n✓ Partial: Found {len(found_words)}/5 words")
    print(f"   Found: {', '.join(found_words)}")
    print(f"   Expected order: SEND, YOUR, FULL, REAL, NAME")
else:
    print("\n⚠ Words not found via OCR")
    print("   Check the saved enhanced images manually:")
    print("   - enhanced_red_channel.png")
    print("   - enhanced_full_red_focus.png")
    print("   - frame_1_enhanced.png through frame_5_enhanced.png")

print("\n" + "=" * 70)

img.close()




