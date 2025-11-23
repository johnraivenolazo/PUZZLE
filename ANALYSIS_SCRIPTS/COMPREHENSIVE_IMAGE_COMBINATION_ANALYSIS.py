#!/usr/bin/env python3
"""
Comprehensive Image Combination Analysis
Think outside the box - combine the 5 camera frames in creative ways
"""

import numpy as np
from PIL import Image, ImageChops, ImageEnhance
import os
from itertools import permutations

# Output directory
output_dir = "DOWNLOADED_FILES/COMBINED_FRAMES_ANALYSIS"
os.makedirs(output_dir, exist_ok=True)

# Load the 5 frames
frame_files = [
    "DOWNLOADED_FILES/frame_1_hawk_enhanced.png",
    "DOWNLOADED_FILES/frame_2_fox_enhanced.png",
    "DOWNLOADED_FILES/frame_3_wolf_enhanced.png",
    "DOWNLOADED_FILES/frame_4_bear_enhanced.png",
    "DOWNLOADED_FILES/frame_5_eagle_enhanced.png"
]

frame_names = ["hawk", "fox", "wolf", "bear", "eagle"]

print("=" * 70)
print("COMPREHENSIVE IMAGE COMBINATION ANALYSIS")
print("=" * 70)

# Load all frames
frames = []
for f in frame_files:
    if os.path.exists(f):
        img = Image.open(f).convert('L')  # Ensure grayscale
        frames.append(img)
        print(f"Loaded: {os.path.basename(f)} - {img.size} - {img.mode}")
    else:
        print(f"ERROR: {f} not found!")

if len(frames) != 5:
    print(f"ERROR: Expected 5 frames, got {len(frames)}")
    exit(1)

print(f"\nAll frames loaded. Size: {frames[0].size}, Mode: {frames[0].mode}")
print("=" * 70)

# ============================================================================
# METHOD 1: SIMPLE BLEND MODES
# ============================================================================
print("\n1. SIMPLE BLEND MODES:")
print("-" * 70)

def combine_blend_mode(frames, mode_name, mode_func):
    """Combine frames using a specific blend mode"""
    result = frames[0].copy()
    for i, frame in enumerate(frames[1:], 1):
        result = mode_func(result, frame)
    return result

# Try different blend modes
blend_modes = [
    ("add", lambda a, b: ImageChops.add(a, b)),
    ("subtract", lambda a, b: ImageChops.subtract(a, b)),
    ("multiply", lambda a, b: ImageChops.multiply(a, b)),
    ("screen", lambda a, b: ImageChops.screen(a, b)),
    ("difference", lambda a, b: ImageChops.difference(a, b)),
    ("lighter", lambda a, b: ImageChops.lighter(a, b)),
    ("darker", lambda a, b: ImageChops.darker(a, b)),
]

for mode_name, mode_func in blend_modes:
    try:
        combined = combine_blend_mode(frames, mode_name, mode_func)
        output_path = f"{output_dir}/1_blend_{mode_name}.png"
        combined.save(output_path)
        print(f"  Saved: {output_path}")
    except Exception as e:
        print(f"  Error with {mode_name}: {e}")

# ============================================================================
# METHOD 2: COMBINE AS RGB CHANNELS
# ============================================================================
print("\n2. COMBINE AS RGB CHANNELS:")
print("-" * 70)

# Try different RGB channel assignments
rgb_combinations = [
    (0, 1, 2),  # hawk, fox, wolf
    (1, 2, 3),  # fox, wolf, bear
    (2, 3, 4),  # wolf, bear, eagle
    (0, 2, 4),  # hawk, wolf, eagle
    (0, 3, 4),  # hawk, bear, eagle
]

for i, (r_idx, g_idx, b_idx) in enumerate(rgb_combinations):
    try:
        rgb_img = Image.merge('RGB', (frames[r_idx], frames[g_idx], frames[b_idx]))
        output_path = f"{output_dir}/2_rgb_channels_{frame_names[r_idx]}_{frame_names[g_idx]}_{frame_names[b_idx]}.png"
        rgb_img.save(output_path)
        print(f"  Saved: R={frame_names[r_idx]}, G={frame_names[g_idx]}, B={frame_names[b_idx]}")
    except Exception as e:
        print(f"  Error: {e}")

# ============================================================================
# METHOD 3: XOR OPERATIONS (Common steganography technique)
# ============================================================================
print("\n3. XOR OPERATIONS:")
print("-" * 70)

def xor_images(img1, img2):
    """XOR two images"""
    arr1 = np.array(img1, dtype=np.uint8)
    arr2 = np.array(img2, dtype=np.uint8)
    xor_arr = np.bitwise_xor(arr1, arr2)
    return Image.fromarray(xor_arr, mode='L')

# XOR all frames sequentially
result = frames[0].copy()
for i, frame in enumerate(frames[1:], 1):
    result = xor_images(result, frame)
    output_path = f"{output_dir}/3_xor_sequential_step_{i+1}.png"
    result.save(output_path)
    print(f"  Saved XOR step {i+1}: {output_path}")

# XOR pairs
for i in range(len(frames)):
    for j in range(i+1, len(frames)):
        xor_result = xor_images(frames[i], frames[j])
        output_path = f"{output_dir}/3_xor_pair_{frame_names[i]}_{frame_names[j]}.png"
        xor_result.save(output_path)
        print(f"  Saved XOR pair: {frame_names[i]} ^ {frame_names[j]}")

# ============================================================================
# METHOD 4: DIFFERENT ORDER PERMUTATIONS
# ============================================================================
print("\n4. DIFFERENT ORDER PERMUTATIONS:")
print("-" * 70)

# Try combining in different orders (but limit to most interesting)
key_orders = [
    list(range(5)),  # Original: hawk, fox, wolf, bear, eagle
    [4, 3, 2, 1, 0],  # Reversed: eagle, bear, wolf, fox, hawk
    [0, 2, 4, 1, 3],  # Alternate: hawk, wolf, eagle, fox, bear
    [2, 1, 0, 4, 3],  # Middle-out: wolf, fox, hawk, eagle, bear
]

for order_idx, order in enumerate(key_orders):
    ordered_frames = [frames[i] for i in order]
    
    # Combine using multiply (dark reveals overlaps)
    result = ordered_frames[0].copy()
    for frame in ordered_frames[1:]:
        result = ImageChops.multiply(result, frame)
    
    order_names = '-'.join([frame_names[i] for i in order])
    output_path = f"{output_dir}/4_order_multiply_{order_names}.png"
    result.save(output_path)
    print(f"  Saved order {order_idx+1}: {order_names}")

# ============================================================================
# METHOD 5: EXTRACT LSB FROM COMBINED IMAGES
# ============================================================================
print("\n5. EXTRACT LSB FROM COMBINED IMAGES:")
print("-" * 70)

def extract_lsb(image):
    """Extract LSB (Least Significant Bit) plane"""
    arr = np.array(image, dtype=np.uint8)
    lsb = (arr & 1) * 255  # Extract bit 0, scale to 0-255
    return Image.fromarray(lsb, mode='L')

# Extract LSB from each frame
for i, (frame, name) in enumerate(zip(frames, frame_names)):
    lsb = extract_lsb(frame)
    output_path = f"{output_dir}/5_lsb_{name}.png"
    lsb.save(output_path)

# Combine frames first, then extract LSB
for mode_name, mode_func in [("add", ImageChops.add), ("multiply", ImageChops.multiply)]:
    combined = frames[0].copy()
    for frame in frames[1:]:
        combined = mode_func(combined, frame)
    lsb = extract_lsb(combined)
    output_path = f"{output_dir}/5_lsb_from_combined_{mode_name}.png"
    lsb.save(output_path)
    print(f"  Saved LSB from combined ({mode_name})")

# ============================================================================
# METHOD 6: TILE THEM TOGETHER (Grid arrangement)
# ============================================================================
print("\n6. TILE IMAGES (Grid Arrangements):")
print("-" * 70)

# 2x3 grid (won't fit perfectly, but try)
def tile_images(frames, grid_cols):
    """Tile images in a grid"""
    img_width, img_height = frames[0].size
    cols = grid_cols
    rows = (len(frames) + cols - 1) // cols
    
    tiled = Image.new('L', (cols * img_width, rows * img_height), 255)
    
    for idx, frame in enumerate(frames):
        row = idx // cols
        col = idx % cols
        tiled.paste(frame, (col * img_width, row * img_height))
    
    return tiled

# Try different grid arrangements
grids = [(5, 1), (1, 5), (3, 2), (2, 3)]
for rows, cols in grids:
    try:
        tiled = tile_images(frames, cols)
        output_path = f"{output_dir}/6_tiled_{rows}x{cols}.png"
        tiled.save(output_path)
        print(f"  Saved tiled {rows}x{cols}")
    except Exception as e:
        print(f"  Error tiling {rows}x{cols}: {e}")

# ============================================================================
# METHOD 7: OVERLAY WITH TRANSPARENCY (Stack with different opacities)
# ============================================================================
print("\n7. OVERLAY WITH TRANSPARENCY:")
print("-" * 70)

def overlay_with_opacity(base, overlay, opacity):
    """Overlay with specific opacity"""
    overlay = overlay.convert('RGBA')
    overlay = ImageEnhance.Brightness(overlay).enhance(opacity)
    base = base.convert('RGBA')
    return Image.alpha_composite(base, overlay).convert('L')

# Stack all frames with decreasing opacity
result = frames[0].convert('RGBA')
for i, frame in enumerate(frames[1:], 1):
    opacity = 1.0 / (i + 1)  # Decreasing opacity
    frame_rgba = frame.convert('RGBA')
    alpha = int(255 * opacity)
    frame_rgba.putalpha(alpha)
    result = Image.alpha_composite(result, frame_rgba)

output_path = f"{output_dir}/7_overlay_transparency.png"
result.convert('RGB').save(output_path)
print(f"  Saved overlay with transparency")

# ============================================================================
# METHOD 8: AVERAGE ALL FRAMES
# ============================================================================
print("\n8. AVERAGE ALL FRAMES:")
print("-" * 70)

def average_images(images):
    """Average pixel values across all images"""
    arrays = [np.array(img, dtype=np.float32) for img in images]
    avg_array = np.mean(arrays, axis=0)
    avg_array = np.clip(avg_array, 0, 255).astype(np.uint8)
    return Image.fromarray(avg_array, mode='L')

averaged = average_images(frames)
output_path = f"{output_dir}/8_averaged_all_frames.png"
averaged.save(output_path)
print(f"  Saved averaged image")

# ============================================================================
# METHOD 9: EXTRACT TEXT FROM COMBINED (OCR attempt)
# ============================================================================
print("\n9. CHECKING FOR QR CODES / PATTERNS IN COMBINED:")
print("-" * 70)

# Try to detect QR codes in combined images
try:
    from pyzbar import pyzbar
    
    for filename in os.listdir(output_dir):
        if filename.endswith('.png'):
            img_path = os.path.join(output_dir, filename)
            img = Image.open(img_path)
            
            # Try to decode QR code
            qr_codes = pyzbar.decode(img)
            if qr_codes:
                for qr in qr_codes:
                    print(f"  *** QR CODE FOUND in {filename}: {qr.data.decode('utf-8')} ***")
except ImportError:
    print("  pyzbar not available, skipping QR detection")
except Exception as e:
    print(f"  Error checking QR codes: {e}")

# ============================================================================
# SUMMARY
# ============================================================================
print("\n" + "=" * 70)
print("ANALYSIS COMPLETE!")
print("=" * 70)
print(f"\nAll combined images saved to: {output_dir}/")
print(f"\nGenerated files:")
print(f"  1. Blend modes: add, subtract, multiply, screen, difference, etc.")
print(f"  2. RGB channel combinations")
print(f"  3. XOR operations (sequential and pairs)")
print(f"  4. Different order permutations")
print(f"  5. LSB extractions")
print(f"  6. Tiled arrangements")
print(f"  7. Overlays with transparency")
print(f"  8. Averaged image")
print(f"\nNext steps:")
print(f"  1. Manually inspect all generated images")
print(f"  2. Look for hidden text, patterns, QR codes")
print(f"  3. Check for steganographic messages in LSB planes")
print(f"  4. Try extracting passwords from combined images")


