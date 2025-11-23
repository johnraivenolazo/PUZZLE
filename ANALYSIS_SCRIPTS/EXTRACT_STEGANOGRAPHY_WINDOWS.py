#!/usr/bin/env python3
"""
EXTRACT STEGANOGRAPHY DATA - WINDOWS COMPATIBLE
Use Python libraries to extract hidden data from images
"""

import sys
from pathlib import Path
from PIL import Image
import numpy as np

sys.stdout.reconfigure(encoding='utf-8')

BASE_DIR = Path("DOWNLOADED_FILES")

def extract_lsb(image_path, bit_plane=0):
    """Extract LSB data from image"""
    try:
        img = Image.open(image_path)
        img_array = np.array(img)
        
        # Extract LSB
        if len(img_array.shape) == 3:  # RGB/RGBA
            r, g, b = img_array[:,:,0], img_array[:,:,1], img_array[:,:,2]
            # Get LSB from each channel
            r_lsb = (r >> bit_plane) & 1
            g_lsb = (g >> bit_plane) & 1
            b_lsb = (b >> bit_plane) & 1
            
            # Combine bits
            bits = np.zeros((r_lsb.shape[0], r_lsb.shape[1], 24), dtype=np.uint8)
            for i in range(8):
                bits[:,:,i] = (r >> i) & 1
                bits[:,:,i+8] = (g >> i) & 1
                bits[:,:,i+16] = (b >> i) & 1
            
            return bits.flatten()
        else:
            # Grayscale
            bits = (img_array >> bit_plane) & 1
            return bits.flatten()
    except Exception as e:
        print(f"   Error: {e}")
        return None

def bits_to_text(bits):
    """Convert bits to text"""
    try:
        # Try to convert bits to bytes then text
        bytes_data = []
        for i in range(0, len(bits) - 7, 8):
            byte = 0
            for j in range(8):
                if i + j < len(bits):
                    byte |= (bits[i + j] << j)
            bytes_data.append(byte)
        
        # Try to decode as text
        text = bytes(bytes_data).decode('utf-8', errors='ignore')
        return text
    except:
        return None

def try_stegano(image_path):
    """Try using stegano library if available"""
    try:
        from stegano import lsb
        hidden = lsb.reveal(str(image_path))
        if hidden:
            return hidden
    except ImportError:
        return None
    except Exception:
        return None
    return None

def main():
    print("\n" + "="*80)
    print("🔍 EXTRACTING STEGANOGRAPHY DATA - WINDOWS METHOD")
    print("="*80)
    
    # Find images to check
    print("\n📂 Searching for images...")
    
    image_files = []
    search_paths = [
        BASE_DIR / "Forest Road Incident – DO NOT OPEN",
        BASE_DIR / "Forest_Road_Incident_Extracted_Final" / "Forest Road Incident – DO NOT OPEN",
    ]
    
    for search_path in search_paths:
        if search_path.exists():
            for ext in ['*.jpg', '*.jpeg', '*.png']:
                images = list(search_path.glob(ext))
                image_files.extend(images)
    
    # Check Frame 18 specifically
    frame_18_files = []
    for img_file in image_files:
        if '18' in img_file.name.lower() and 'frame' in img_file.name.lower():
            frame_18_files.append(img_file)
    
    if frame_18_files:
        print(f"\n✅ Found {len(frame_18_files)} Frame 18 image(s)")
        for img_file in frame_18_files:
            print(f"   - {img_file.name}")
    else:
        print("\n❌ Frame 18 image not found")
    
    # Check Frame 15 for comparison
    frame_15_files = [f for f in image_files if '15' in f.name.lower() and 'frame' in f.name.lower()]
    
    if frame_15_files:
        print(f"\n✅ Found {len(frame_15_files)} Frame 15 image(s) (for comparison)")
        for img_file in frame_15_files:
            print(f"   - {img_file.name}")
    
    print("\n" + "="*80)
    print("🔍 EXTRACTING HIDDEN DATA FROM IMAGES:")
    print("="*80)
    
    # Process images
    for img_file in image_files[:5]:  # Limit to first 5
        print(f"\n📸 Analyzing: {img_file.name}")
        
        # Try stegano first
        stegano_result = try_stegano(img_file)
        if stegano_result:
            print(f"   ✅ STEGANO found: {stegano_result[:200]}")
        
        # Try LSB extraction
        bits = extract_lsb(img_file, bit_plane=0)
        if bits is not None:
            text = bits_to_text(bits)
            if text and len(text) > 10:
                # Check if looks like text
                if text.isprintable():
                    print(f"   ✅ LSB extracted: {text[:200]}")
    
    print("\n" + "="*80)
    print("💡 RECOMMENDATION:")
    print("="*80)
    
    print("\n✅ Use Python libraries:")
    print("   1. stegano - for steghide-like functionality")
    print("   2. Pillow - for LSB extraction (already have!)")
    print("   3. opencv-python - for image analysis")
    
    print("\n" + "="*80)

if __name__ == "__main__":
    main()


