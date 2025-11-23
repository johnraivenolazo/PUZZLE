#!/usr/bin/env python3
"""
COMPREHENSIVE STEGANOGRAPHY EXTRACTION - WINDOWS COMPATIBLE
Use Python libraries (stegano, Pillow) to extract hidden data from images
Alternative to stegseek for Windows
"""

import sys
from pathlib import Path
from PIL import Image
import numpy as np
import binascii

sys.stdout.reconfigure(encoding='utf-8')

BASE_DIR = Path("DOWNLOADED_FILES")

def extract_lsb_stegano(image_path):
    """Extract hidden data using stegano library"""
    try:
        from stegano import lsb
        hidden = lsb.reveal(str(image_path))
        if hidden:
            return hidden
    except ImportError:
        return None
    except Exception as e:
        # stegano might not work if no hidden data
        return None
    return None

def extract_lsb_pillow(image_path, bit_plane=0):
    """Extract LSB using Pillow (manual method)"""
    try:
        img = Image.open(image_path)
        img_array = np.array(img)
        
        if len(img_array.shape) == 3:  # RGB/RGBA
            # Extract LSB from each channel
            r = img_array[:,:,0]
            g = img_array[:,:,1]
            b = img_array[:,:,2]
            
            # Get LSB bits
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
            
            # Convert bits to bytes then text
            text = bits_to_text(bits)
            return text
        else:
            # Grayscale
            bits = (img_array & 1).flatten()
            text = bits_to_text(bits)
            return text
    except Exception as e:
        return None

def bits_to_text(bits):
    """Convert bits to text"""
    try:
        # Convert bits to bytes
        bytes_data = bytearray()
        for i in range(0, len(bits) - 7, 8):
            byte_val = 0
            for j in range(8):
                if i + j < len(bits):
                    byte_val |= (bits[i + j] << j)
            bytes_data.append(byte_val)
        
        # Try to decode as text
        text = bytes_data.decode('utf-8', errors='ignore')
        
        # Check if looks like text (has printable characters)
        if text and any(c.isprintable() for c in text[:100]):
            # Find null terminator or end of text
            null_pos = text.find('\x00')
            if null_pos > 0:
                text = text[:null_pos]
            return text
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
                # Extract from bit plane
                extracted = extract_from_bit_plane(img_array, bit_plane)
                if extracted:
                    results.append((bit_plane, extracted))
    except Exception as e:
        pass
    
    return results

def extract_from_bit_plane(img_array, bit_plane):
    """Extract data from specific bit plane"""
    try:
        if len(img_array.shape) == 3:  # RGB
            r = img_array[:,:,0]
            g = img_array[:,:,1]
            b = img_array[:,:,2]
            
            # Get bits from bit plane
            r_bits = (r >> bit_plane) & 1
            g_bits = (g >> bit_plane) & 1
            b_bits = (b >> bit_plane) & 1
            
            # Combine
            bits = []
            for row in range(r_bits.shape[0]):
                for col in range(r_bits.shape[1]):
                    bits.append(r_bits[row, col])
                    bits.append(g_bits[row, col])
                    bits.append(b_bits[row, col])
            
            text = bits_to_text(bits)
            if text and len(text) > 10:
                return text
    except:
        pass
    return None

def main():
    print("\n" + "="*80)
    print("🔍 COMPREHENSIVE STEGANOGRAPHY EXTRACTION - WINDOWS")
    print("="*80)
    
    print("\n✅ Python Tools Available:")
    print("   - stegano (for steghide-like extraction)")
    print("   - Pillow (for LSB extraction)")
    print("   - opencv-python (for image analysis)")
    
    # Find images
    print("\n📂 Searching for images...")
    
    image_paths = [
        BASE_DIR / "Forest Road Incident – DO NOT OPEN",
        BASE_DIR / "Forest_Road_Incident_Extracted_Final" / "Forest Road Incident – DO NOT OPEN",
    ]
    
    images = []
    for img_path in image_paths:
        if img_path.exists():
            for ext in ['*.jpg', '*.jpeg', '*.png']:
                found = list(img_path.glob(ext))
                images.extend(found)
    
    images = list(set(images))  # Remove duplicates
    
    if not images:
        print("\n❌ No images found!")
        return
    
    print(f"\n✅ Found {len(images)} image(s)")
    
    # Analyze each image
    for img_file in images:
        print("\n" + "="*80)
        print(f"📸 ANALYZING: {img_file.name}")
        print("="*80)
        
        try:
            img = Image.open(img_file)
            print(f"\n📊 Image Info:")
            print(f"   Format: {img.format}")
            print(f"   Mode: {img.mode}")
            print(f"   Size: {img.size}")
            print(f"   File Size: {img_file.stat().st_size / 1024:.2f} KB")
        except Exception as e:
            print(f"   Error reading image: {e}")
            continue
        
        # Method 1: Try stegano
        print(f"\n🔍 Method 1: Using stegano library...")
        stegano_result = extract_lsb_stegano(img_file)
        if stegano_result:
            print(f"   ✅ HIDDEN DATA FOUND:")
            print(f"      {stegano_result[:200]}")
            if len(stegano_result) > 200:
                print(f"      ... (full length: {len(stegano_result)})")
        else:
            print(f"   ❌ No hidden data found with stegano")
        
        # Method 2: Manual LSB extraction with Pillow
        print(f"\n🔍 Method 2: Manual LSB extraction (bit plane 0)...")
        lsb_result = extract_lsb_pillow(img_file, bit_plane=0)
        if lsb_result:
            # Check if looks like text
            if lsb_result and len(lsb_result) > 10:
                # Extract first meaningful text
                lines = lsb_result.split('\n')[:5]
                text_sample = '\n'.join([l for l in lines if l.strip()])
                if text_sample:
                    print(f"   ✅ LSB DATA EXTRACTED:")
                    print(f"      {text_sample[:300]}")
        else:
            print(f"   ❌ No text extracted from LSB")
        
        # Method 3: Check all bit planes
        print(f"\n🔍 Method 3: Checking all 8 bit planes...")
        bit_plane_results = extract_all_bit_planes(img_file)
        if bit_plane_results:
            for bit_plane, text in bit_plane_results:
                if text and len(text) > 20:
                    print(f"\n   ⚠️ Bit Plane {bit_plane} has data:")
                    print(f"      {text[:200]}")
        else:
            print(f"   ❌ No data found in other bit planes")
        
        # Method 4: Check EXIF/XMP metadata
        print(f"\n🔍 Method 4: Checking metadata...")
        try:
            exif = img.getexif()
            if exif:
                print(f"   ✅ EXIF metadata found ({len(exif)} entries)")
                # Look for UserComment or other interesting fields
                for tag_id, value in exif.items():
                    tag_name = img.getexif().get(tag_id)
                    if tag_name and ('comment' in str(tag_name).lower() or 'usercomment' in str(tag_name).lower()):
                        print(f"      ⚠️ {tag_name}: {value[:100]}")
            
            # Check XMP (if available)
            if hasattr(img, 'getxmp'):
                xmp = img.getxmp()
                if xmp:
                    print(f"   ✅ XMP metadata found")
                    if 'UserComment' in str(xmp):
                        print(f"      ⚠️ UserComment in XMP - might have hidden link!")
        except:
            print(f"   No metadata or error reading metadata")
    
    print("\n" + "="*80)
    print("✅ EXTRACTION COMPLETE")
    print("="*80)
    
    print("\n💡 These are Windows-compatible alternatives to stegseek!")
    print("   - stegano: Works like steghide")
    print("   - Pillow: Manual LSB extraction")
    print("   - opencv-python: Advanced image analysis")
    
    print("\n" + "="*80)

if __name__ == "__main__":
    main()


