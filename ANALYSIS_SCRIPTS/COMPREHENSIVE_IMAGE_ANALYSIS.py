#!/usr/bin/env python3
"""
Comprehensive Image Analysis for Puzzle Solving
Detects: QR codes, hidden text, patterns, steganography, metadata
"""
import sys
import os
from PIL import Image
import numpy as np
try:
    from pyzbar import pyzbar
    PYZBAR_AVAILABLE = True
except:
    PYZBAR_AVAILABLE = False
try:
    import cv2
    OPENCV_AVAILABLE = True
except:
    OPENCV_AVAILABLE = False

def analyze_image(image_path):
    print(f"\n{'='*60}")
    print(f"ANALYZING: {os.path.basename(image_path)}")
    print(f"{'='*60}")
    
    try:
        img = Image.open(image_path)
        print(f"Format: {img.format}, Size: {img.size}, Mode: {img.mode}")
        
        # 1. QR Code Detection
        if PYZBAR_AVAILABLE:
            print("\n[1] QR CODE DETECTION:")
            qr_img = cv2.imread(image_path) if OPENCV_AVAILABLE else None
            if qr_img is not None:
                qr_codes = pyzbar.decode(qr_img)
                if qr_codes:
                    for qr in qr_codes:
                        print(f"  ✅ FOUND QR CODE: {qr.data.decode('utf-8')}")
                else:
                    print("  No QR codes found")
            else:
                print("  OpenCV not available for QR detection")
        
        # 2. LSB Analysis (extract hidden data from least significant bits)
        print("\n[2] LSB STEGANOGRAPHY ANALYSIS:")
        try:
            pixels = np.array(img)
            if len(pixels.shape) == 3:
                # Extract LSB from each channel
                for channel in range(min(3, pixels.shape[2])):
                    lsb_data = pixels[:, :, channel] & 1
                    # Convert to bytes
                    lsb_bytes = np.packbits(lsb_data.flatten())
                    # Look for readable text
                    try:
                        text = lsb_bytes[:1000].tobytes().decode('utf-8', errors='ignore')
                        if any(c.isprintable() and c.isalnum() for c in text[:50]):
                            print(f"  Channel {channel} LSB: {text[:100]}")
                    except:
                        pass
        except Exception as e:
            print(f"  LSB analysis error: {e}")
        
        # 3. Color Channel Analysis
        print("\n[3] COLOR CHANNEL ANALYSIS:")
        if img.mode == 'RGB':
            r, g, b = img.split()
            for name, channel in [('Red', r), ('Green', g), ('Blue', b)]:
                data = np.array(channel)
                # Check for patterns
                unique, counts = np.unique(data, return_counts=True)
                if len(unique) < 50:  # Limited colors might indicate hidden data
                    print(f"  {name} channel: {len(unique)} unique values (possible steganography)")
        
        # 4. Metadata Analysis
        print("\n[4] METADATA ANALYSIS:")
        exif = img.getexif()
        if exif:
            for tag_id, value in exif.items():
                try:
                    tag = Image.ExifTags.TAGS.get(tag_id, tag_id)
                    if any(keyword in str(tag).lower() for keyword in ['comment', 'description', 'user', 'artist', 'copyright']):
                        print(f"  {tag}: {value}")
                except:
                    pass
        
        # 5. Image Statistics
        print("\n[5] IMAGE STATISTICS:")
        if img.mode == 'RGB':
            pixels = np.array(img)
            print(f"  Mean RGB: {pixels.mean(axis=(0,1))}")
            print(f"  Std RGB: {pixels.std(axis=(0,1))}")
        
        # 6. Pattern Detection (check for unusual patterns)
        print("\n[6] PATTERN DETECTION:")
        pixels = np.array(img.convert('RGB'))
        # Check for repeating patterns
        if pixels.shape[0] > 100 and pixels.shape[1] > 100:
            sample = pixels[::10, ::10]  # Sample every 10th pixel
            unique_samples = len(np.unique(sample.reshape(-1, 3), axis=0))
            print(f"  Unique colors in sample: {unique_samples}")
        
    except Exception as e:
        print(f"ERROR analyzing {image_path}: {e}")
        import traceback
        traceback.print_exc()

if __name__ == '__main__':
    images = [
        "DOWNLOADED_FILES/Forest Road Incident – DO NOT OPEN_EXTRACTED/Forest Road Incident – DO NOT OPEN/camera_frame_08.jpg",
        "DOWNLOADED_FILES/Forest Road Incident – DO NOT OPEN_EXTRACTED/Forest Road Incident – DO NOT OPEN/camera_frame_12.jpg",
        "DOWNLOADED_FILES/Forest Road Incident – DO NOT OPEN_EXTRACTED/Forest Road Incident – DO NOT OPEN/camera_frame_15.png"
    ]
    
    for img_path in images:
        if os.path.exists(img_path):
            analyze_image(img_path)
        else:
            print(f"File not found: {img_path}")
