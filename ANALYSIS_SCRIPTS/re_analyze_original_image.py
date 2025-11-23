#!/usr/bin/env python3
"""
RE-ANALYZE ORIGINAL IMAGE - Check for everything we might have missed!
"""

import os
from PIL import Image
import numpy as np

print("=" * 80)
print("🔍 RE-ANALYZING ORIGINAL IMAGE - CHECK EVERYTHING!")
print("=" * 80)

image_file = "u8x31u98x11xx12.png"

if not os.path.exists(image_file):
    print(f"❌ Image not found: {image_file}")
    exit()

print(f"\n📷 Image: {image_file}")

# Load image
img = Image.open(image_file)
print(f"✅ Image loaded: {img.size[0]}x{img.size[1]}, Mode: {img.mode}")

# ============================================================================
# CHECK 1: Image Metadata (EXIF, XMP, etc.)
# ============================================================================
print("\n" + "=" * 80)
print("🔍 CHECK 1: IMAGE METADATA")
print("=" * 80)

metadata = img.info
if metadata:
    print(f"\n✅ Found metadata:")
    for key, value in metadata.items():
        if 'http' in str(value).lower() or 'google' in str(value).lower() or 'form' in str(value).lower():
            print(f"   ⭐⭐⭐ {key}: {value}")
        elif len(str(value)) > 50:
            print(f"   {key}: {str(value)[:100]}...")
        else:
            print(f"   {key}: {value}")
else:
    print("\n❌ No metadata found")

# ============================================================================
# CHECK 2: Filename Analysis
# ============================================================================
print("\n" + "=" * 80)
print("🔍 CHECK 2: FILENAME ANALYSIS")
print("=" * 80)

filename = image_file.replace('.png', '')
print(f"\n📝 Filename: {filename}")

# Check if it's hex/encoded
try:
    import binascii
    # Try decoding as hex
    if all(c in '0123456789abcdefABCDEFx' for c in filename):
        try:
            decoded = bytes.fromhex(filename).decode('utf-8', errors='ignore')
            if any(c.isprintable() for c in decoded):
                print(f"   ✅ Hex decoded: {decoded}")
        except:
            pass
except:
    pass

# Check for patterns
print(f"\n💡 Filename patterns:")
print(f"   - u8x31u98x11xx12")
print(f"   - Possible: URL encoding? Hex? Code?")

# ============================================================================
# CHECK 3: Multiple QR Codes?
# ============================================================================
print("\n" + "=" * 80)
print("🔍 CHECK 3: MULTIPLE QR CODES?")
print("=" * 80)

try:
    from pyzbar import pyzbar
    import cv2
    
    # Convert PIL to OpenCV
    img_cv = cv2.cvtColor(np.array(img), cv2.COLOR_RGB2BGR)
    
    # Try different preprocessing
    gray = cv2.cvtColor(img_cv, cv2.COLOR_BGR2GRAY)
    
    # Try detecting QR codes
    qr_codes = pyzbar.decode(gray)
    
    if qr_codes:
        print(f"\n✅ Found {len(qr_codes)} QR code(s):")
        for i, qr in enumerate(qr_codes, 1):
            data = qr.data.decode('utf-8')
            print(f"\n   QR Code {i}:")
            print(f"      Data: {data}")
            if 'http' in data.lower() or 'google' in data.lower():
                print(f"      ⭐⭐⭐ URL FOUND: {data}")
    else:
        print("\n❌ No QR codes detected in original method")
        print("   → But we know there's one! Maybe need different detection method")
        
except ImportError:
    print("\n⚠️  pyzbar not available, skipping QR detection")
except Exception as e:
    print(f"\n⚠️  Error detecting QR codes: {e}")

# ============================================================================
# CHECK 4: Hidden Text/URLs in Image (OCR)
# ============================================================================
print("\n" + "=" * 80)
print("🔍 CHECK 4: HIDDEN TEXT/URLS (OCR)")
print("=" * 80)

try:
    import pytesseract
    
    # OCR on full image
    text = pytesseract.image_to_string(img)
    
    # Look for URLs
    import re
    urls = re.findall(r'https?://[^\s<>"{}|\\^`\[\]]+', text, re.IGNORECASE)
    
    if urls:
        print(f"\n✅✅✅ URLs FOUND IN IMAGE:")
        for url in set(urls):
            print(f"   → {url}")
    else:
        print("\n❌ No URLs found via OCR")
    
    # Look for interesting text
    if any(keyword in text.lower() for keyword in ['submit', 'form', 'email', 'google', 'link', 'url']):
        print(f"\n✅ Interesting text found:")
        for line in text.split('\n'):
            if any(keyword in line.lower() for keyword in ['submit', 'form', 'email', 'google', 'link', 'url']):
                print(f"   → {line.strip()}")
                
except ImportError:
    print("\n⚠️  pytesseract not available, skipping OCR")
except Exception as e:
    print(f"\n⚠️  Error in OCR: {e}")

# ============================================================================
# CHECK 5: LSB Steganography - Check ALL channels
# ============================================================================
print("\n" + "=" * 80)
print("🔍 CHECK 5: LSB STEGANOGRAPHY - ALL CHANNELS")
print("=" * 80)

img_array = np.array(img)
print(f"\n📊 Image shape: {img_array.shape}")

# Check RGB channels
if len(img_array.shape) == 3:
    print(f"\n💡 Checking RGB channels for LSB steganography:")
    
    # Extract LSB from each channel
    for channel in range(min(3, img_array.shape[2])):
        lsb = img_array[:, :, channel] & 1
        lsb_string = ''.join(map(str, lsb.flatten()[:1000]))  # First 1000 bits
        
        # Check for patterns
        if '11111111' in lsb_string or '00000000' in lsb_string:
            print(f"   Channel {channel}: Pattern found in first 1000 bits")
        
        # Try extracting ASCII
        try:
            # Convert bits to bytes
            bytes_data = []
            for i in range(0, min(len(lsb_string), 8000), 8):
                byte_str = lsb_string[i:i+8]
                if len(byte_str) == 8:
                    bytes_data.append(int(byte_str, 2))
            
            # Try decoding as UTF-8
            text = ''.join([chr(b) if 32 <= b < 127 else '' for b in bytes_data[:1000]])
            if any(keyword in text.lower() for keyword in ['http', 'google', 'form', 'submit', 'email', '@']):
                print(f"   ⭐⭐⭐ Channel {channel}: URL/TEXT FOUND IN LSB:")
                print(f"      → {text[:200]}")
        except:
            pass

# ============================================================================
# CHECK 6: Different Regions - Maybe Multiple Hidden Areas?
# ============================================================================
print("\n" + "=" * 80)
print("🔍 CHECK 6: CHECK DIFFERENT REGIONS")
print("=" * 80)

width, height = img.size
print(f"\n📐 Image dimensions: {width}x{height}")

# Check corners and center
regions = {
    'top-left': (0, 0, width//4, height//4),
    'top-right': (3*width//4, 0, width, height//4),
    'bottom-left': (0, 3*height//4, width//4, height),
    'bottom-right': (3*width//4, 3*height//4, width, height),
    'center': (width//4, height//4, 3*width//4, 3*height//4),
}

print(f"\n💡 Checking different regions for hidden data:")
for region_name, (x1, y1, x2, y2) in regions.items():
    region = img.crop((x1, y1, x2, y2))
    # Save region for visual inspection
    region_file = f"region_{region_name}.png"
    region.save(region_file)
    print(f"   ✅ {region_name}: {x1},{y1} to {x2},{y2} - saved as {region_file}")

# ============================================================================
# CHECK 7: Alpha Channel (if exists)
# ============================================================================
print("\n" + "=" * 80)
print("🔍 CHECK 7: ALPHA CHANNEL CHECK")
print("=" * 80)

if img.mode == 'RGBA':
    print(f"\n✅ Image has alpha channel")
    alpha = np.array(img.split()[3])  # Get alpha channel
    
    # Check alpha for patterns
    alpha_lsb = alpha & 1
    alpha_string = ''.join(map(str, alpha_lsb.flatten()[:1000]))
    
    if '11111111' in alpha_string:
        print(f"   ⭐ Pattern found in alpha channel LSB")
        
else:
    print(f"\n❌ No alpha channel (image mode: {img.mode})")

# ============================================================================
# SUMMARY
# ============================================================================
print("\n" + "=" * 80)
print("🎯 SUMMARY - RE-ANALYSIS")
print("=" * 80)

print("""
✅ CHECKS COMPLETED:
   1. Image metadata (EXIF, XMP)
   2. Filename analysis
   3. Multiple QR codes
   4. OCR for hidden text/URLs
   5. LSB steganography (all channels)
   6. Different regions
   7. Alpha channel

🚀 NEXT STEPS:
   1. Check if filename encodes something
   2. Check if there are multiple QR codes we missed
   3. Check if OCR found any URLs
   4. Check if LSB in other channels has data
   5. Check different regions of image
""")

print("\n" + "=" * 80)

