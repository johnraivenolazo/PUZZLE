#!/usr/bin/env python3
"""
CHECK ORIGINAL PUZZLE IMAGE FOR STEGANOGRAPHY
Analyze u8x31u98x11xx12.png for hidden data
"""

import sys
from pathlib import Path
from PIL import Image
import numpy as np
import re

sys.stdout.reconfigure(encoding='utf-8')

BASE_DIR = Path("DOWNLOADED_FILES")
PUZZLE_IMAGE = BASE_DIR / "u8x31u98x11xx12.png"

def extract_with_stegano(image_path):
    """Extract hidden data using stegano library"""
    try:
        from stegano import lsb
        hidden = lsb.reveal(str(image_path))
        if hidden:
            return hidden.strip()
    except Exception:
        pass
    return None

def extract_lsb_pillow(image_path):
    """Extract LSB data using Pillow"""
    try:
        img = Image.open(image_path)
        img_array = np.array(img)
        
        if len(img_array.shape) == 3:  # RGB/RGBA
            r = img_array[:,:,0]
            g = img_array[:,:,1]
            b = img_array[:,:,2]
            
            # Extract LSB from each channel
            r_lsb = r & 1
            g_lsb = g & 1
            b_lsb = b & 1
            
            # Combine bits (R, G, B, R, G, B...)
            bits = []
            for row in range(r_lsb.shape[0]):
                for col in range(r_lsb.shape[1]):
                    bits.append(r_lsb[row, col])
                    bits.append(g_lsb[row, col])
                    bits.append(b_lsb[row, col])
            
            # Convert bits to text
            return bits_to_text(bits)
    except Exception as e:
        print(f"   ⚠️ Error: {e}")
        return None

def bits_to_text(bits):
    """Convert bits to text"""
    try:
        bytes_data = bytearray()
        for i in range(0, len(bits) - 7, 8):
            byte_val = 0
            for j in range(8):
                if i + j < len(bits):
                    byte_val |= (bits[i + j] << j)
            if byte_val != 0:
                bytes_data.append(byte_val)
            if byte_val == 0 and len(bytes_data) > 0:
                break
        
        if len(bytes_data) > 0:
            text = bytes_data.decode('utf-8', errors='ignore')
            text = text.replace('\x00', '')
            lines = text.split('\n')
            meaningful = [l for l in lines if l.strip() and len(l.strip()) > 3]
            if meaningful:
                return '\n'.join(meaningful[:20])
    except:
        pass
    return None

def extract_all_bit_planes(image_path):
    """Extract data from all 8 bit planes"""
    results = []
    try:
        img = Image.open(image_path)
        img_array = np.array(img)
        
        if len(img_array.shape) == 3:  # RGB
            for bit_plane in range(8):
                text = extract_from_bit_plane(img_array, bit_plane)
                if text and len(text) > 20:
                    results.append((bit_plane, text))
    except:
        pass
    return results

def extract_from_bit_plane(img_array, bit_plane):
    """Extract data from specific bit plane"""
    try:
        if len(img_array.shape) == 3:  # RGB
            r = img_array[:,:,0]
            g = img_array[:,:,1]
            b = img_array[:,:,2]
            
            r_bits = (r >> bit_plane) & 1
            g_bits = (g >> bit_plane) & 1
            b_bits = (b >> bit_plane) & 1
            
            bits = []
            for row in range(r_bits.shape[0]):
                for col in range(r_bits.shape[1]):
                    bits.append(r_bits[row, col])
                    bits.append(g_bits[row, col])
                    bits.append(b_bits[row, col])
            
            return bits_to_text(bits)
    except:
        pass
    return None

def main():
    print("\n" + "="*80)
    print("🔍 CHECK ORIGINAL PUZZLE IMAGE STEGANOGRAPHY")
    print("="*80)
    
    if not PUZZLE_IMAGE.exists():
        print(f"\n❌ Image not found: {PUZZLE_IMAGE}")
        return
    
    print(f"\n📸 Analyzing: {PUZZLE_IMAGE.name}")
    
    try:
        img = Image.open(PUZZLE_IMAGE)
        print(f"\n📊 Image Info:")
        print(f"   Format: {img.format}")
        print(f"   Mode: {img.mode}")
        print(f"   Size: {img.size}")
        print(f"   File Size: {PUZZLE_IMAGE.stat().st_size / 1024:.2f} KB")
    except Exception as e:
        print(f"   ⚠️ Error reading image: {e}")
        return
    
    # Method 1: stegano
    print(f"\n🔍 Method 1: stegano library...")
    try:
        stegano_result = extract_with_stegano(PUZZLE_IMAGE)
        if stegano_result:
            print(f"   ✅ HIDDEN DATA FOUND:")
            print(f"      {stegano_result[:500]}")
            if len(stegano_result) > 500:
                print(f"      ... (full length: {len(stegano_result)})")
        else:
            print(f"   ❌ No hidden data with stegano")
    except Exception as e:
        print(f"   ⚠️ Error with stegano: {e}")
    
    # Method 2: Manual LSB extraction
    print(f"\n🔍 Method 2: Manual LSB extraction (bit plane 0)...")
    try:
        lsb_result = extract_lsb_pillow(PUZZLE_IMAGE)
        if lsb_result:
            print(f"   ✅ LSB DATA EXTRACTED:")
            print(f"      {lsb_result[:500]}")
            if len(lsb_result) > 500:
                print(f"      ... (truncated)")
        else:
            print(f"   ❌ No text extracted from LSB")
    except Exception as e:
        print(f"   ⚠️ Error with LSB extraction: {e}")
    
    # Method 3: All bit planes
    print(f"\n🔍 Method 3: Checking all 8 bit planes...")
    try:
        bit_plane_results = extract_all_bit_planes(PUZZLE_IMAGE)
        if bit_plane_results:
            print(f"   ✅ Data found in {len(bit_plane_results)} bit plane(s):")
            for bit_plane, text in bit_plane_results:
                print(f"\n      Bit Plane {bit_plane}:")
                print(f"         {text[:300]}")
        else:
            print(f"   ❌ No data found in other bit planes")
    except Exception as e:
        print(f"   ⚠️ Error checking bit planes: {e}")
    
    # Method 4: Metadata
    print(f"\n🔍 Method 4: Checking metadata...")
    try:
        exif = img.getexif()
        if exif:
            print(f"   ✅ EXIF metadata found ({len(exif)} entries)")
            for tag_id, value in exif.items():
                tag = img.getexif().get(tag_id)
                if 'comment' in str(tag).lower() or 'usercomment' in str(tag).lower():
                    print(f"      ⚠️ {tag}: {str(value)[:200]}")
    except Exception as e:
        print(f"   ⚠️ Error reading EXIF: {e}")
    
    print("\n" + "="*80)
    print("✅ ANALYSIS COMPLETE")
    print("="*80)

if __name__ == "__main__":
    main()


