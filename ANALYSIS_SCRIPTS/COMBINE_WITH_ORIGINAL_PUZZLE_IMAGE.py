#!/usr/bin/env python3
"""
Combine Camera Frames with Original Puzzle Image
Creative approach - maybe they align or reveal something together
"""

import numpy as np
from PIL import Image, ImageChops
import os
import zipfile

output_dir = "DOWNLOADED_FILES/COMBINED_FRAMES_ANALYSIS"
original_image = "DOWNLOADED_FILES/u8x31u98x11xx12.png"

def try_password(password, zip_file):
    """Try to extract ZIP with password"""
    try:
        with zipfile.ZipFile(zip_file, 'r') as zf:
            zf.extractall("DOWNLOADED_FILES/F89E9HWEFLKJ32_Extracted", pwd=password.encode('utf-8'))
            print(f"\n{'='*70}")
            print(f"*** SUCCESS! PASSWORD FOUND: {password} ***")
            print(f"{'='*70}\n")
            return True
    except:
        return False

print("=" * 70)
print("COMBINING CAMERA FRAMES WITH ORIGINAL PUZZLE IMAGE")
print("=" * 70)

# Load original puzzle image
if not os.path.exists(original_image):
    print(f"ERROR: Original image not found: {original_image}")
    exit(1)

print(f"\nLoading original puzzle image: {original_image}")
original = Image.open(original_image)
print(f"  Size: {original.size}, Mode: {original.mode}")

# Convert to grayscale if needed
if original.mode != 'L':
    original_gray = original.convert('L')
else:
    original_gray = original

# Load camera frames
frame_files = [
    "DOWNLOADED_FILES/frame_1_hawk_enhanced.png",
    "DOWNLOADED_FILES/frame_2_fox_enhanced.png",
    "DOWNLOADED_FILES/frame_3_wolf_enhanced.png",
    "DOWNLOADED_FILES/frame_4_bear_enhanced.png",
    "DOWNLOADED_FILES/frame_5_eagle_enhanced.png"
]

frame_names = ["hawk", "fox", "wolf", "bear", "eagle"]
frames = []

print("\nLoading camera frames:")
for f in frame_files:
    if os.path.exists(f):
        img = Image.open(f).convert('L')
        frames.append(img)
        print(f"  {os.path.basename(f)}: {img.size}")
    else:
        print(f"  ERROR: {f} not found!")

if len(frames) != 5:
    print(f"ERROR: Expected 5 frames, got {len(frames)}")
    exit(1)

# Resize frames to match original if needed
original_size = original_gray.size
print(f"\nOriginal size: {original_size}")

# Method 1: Resize frames and overlay on original
print("\n1. RESIZING FRAMES TO MATCH ORIGINAL AND OVERLAYING:")
print("-" * 70)

for i, (frame, name) in enumerate(zip(frames, frame_names)):
    # Resize frame to match original
    frame_resized = frame.resize(original_size, Image.Resampling.LANCZOS)
    
    # Try different blend modes
    for mode_name, mode_func in [
        ("multiply", ImageChops.multiply),
        ("screen", ImageChops.screen),
        ("difference", ImageChops.difference),
        ("add", ImageChops.add),
    ]:
        combined = mode_func(original_gray, frame_resized)
        output_path = f"{output_dir}/original_with_{name}_{mode_name}.png"
        combined.save(output_path)
        print(f"  Saved: original + {name} ({mode_name})")

# Method 2: Extract regions from original and combine
print("\n2. EXTRACTING REGIONS FROM ORIGINAL AND COMBINING:")
print("-" * 70)

# Try different regions
regions = {
    "top_left": (0, 0, original_size[0]//2, original_size[1]//2),
    "top_right": (original_size[0]//2, 0, original_size[0], original_size[1]//2),
    "bottom_left": (0, original_size[1]//2, original_size[0]//2, original_size[1]),
    "bottom_right": (original_size[0]//2, original_size[1]//2, original_size[0], original_size[1]),
    "center": (original_size[0]//4, original_size[1]//4, 3*original_size[0]//4, 3*original_size[1]//4),
}

for region_name, region_coords in regions.items():
    region = original_gray.crop(region_coords)
    region_size = region.size
    
    # Resize each frame to match region and combine
    for i, (frame, name) in enumerate(zip(frames, frame_names)):
        frame_resized = frame.resize(region_size, Image.Resampling.LANCZOS)
        
        # Multiply mode (dark reveals overlaps)
        combined = ImageChops.multiply(region, frame_resized)
        output_path = f"{output_dir}/original_{region_name}_with_{name}.png"
        combined.save(output_path)

# Method 3: Combine averaged frames with original
print("\n3. AVERAGED FRAMES WITH ORIGINAL:")
print("-" * 70)

# Average all frames
arrays = [np.array(frame, dtype=np.float32) for frame in frames]
avg_array = np.mean(arrays, axis=0)
avg_array = np.clip(avg_array, 0, 255).astype(np.uint8)
averaged_frames = Image.fromarray(avg_array)

# Resize to match original
averaged_resized = averaged_frames.resize(original_size, Image.Resampling.LANCZOS)

# Combine with original using different modes
for mode_name, mode_func in [
    ("multiply", ImageChops.multiply),
    ("screen", ImageChops.screen),
    ("difference", ImageChops.difference),
    ("add", ImageChops.add),
]:
    combined = mode_func(original_gray, averaged_resized)
    output_path = f"{output_dir}/original_with_averaged_frames_{mode_name}.png"
    combined.save(output_path)
    print(f"  Saved: original + averaged frames ({mode_name})")

print("\n" + "=" * 70)
print("COMBINATIONS WITH ORIGINAL IMAGE COMPLETE!")
print("=" * 70)
print(f"\nGenerated files saved to: {output_dir}/")
print("\nNext: Extract text/data from these new combinations")


