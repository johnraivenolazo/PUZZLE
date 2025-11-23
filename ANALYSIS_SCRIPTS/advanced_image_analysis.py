#!/usr/bin/env python3
"""
Advanced Image Analysis for Puzzle
Detects QR codes, hidden patterns, visual steganography
"""
import sys
import os

def analyze_image(image_path):
    """Comprehensive image analysis"""
    print(f"\n=== Analyzing {image_path} ===")
    
    # Try to import libraries
    try:
        from PIL import Image
        import numpy as np
        print("✅ PIL and numpy available")
        
        img = Image.open(image_path)
        print(f"  Size: {img.size}")
        print(f"  Mode: {img.mode}")
        print(f"  Format: {img.format}")
        
        # Convert to numpy array
        img_array = np.array(img)
        print(f"  Array shape: {img_array.shape}")
        
        # Check for QR codes
        try:
            from pyzbar import pyzbar
            qr_codes = pyzbar.decode(img)
            if qr_codes:
                print(f"  ✅ QR Codes found: {[qr.data.decode() for qr in qr_codes]}")
            else:
                print("  ❌ No QR codes found")
        except ImportError:
            print("  ⚠️  pyzbar not available for QR detection")
        except Exception as e:
            print(f"  ⚠️  QR detection error: {e}")
        
        # LSB analysis
        print("  Analyzing LSB (Least Significant Bit)...")
        if len(img_array.shape) == 3:
            # Extract LSB from each channel
            for channel in range(min(3, img_array.shape[2])):
                lsb = img_array[:, :, channel] & 1
                # Check if LSB pattern looks like text
                if lsb.sum() > 0:
                    print(f"    Channel {channel}: LSB data detected")
        
        # Check for hidden patterns
        print("  Checking for hidden patterns...")
        # Look for unusual pixel patterns
        if img_array.std() < 10:
            print("    ⚠️  Very uniform image - might have hidden data")
        
    except ImportError as e:
        print(f"❌ Missing library: {e}")
        print("   Install with: pip install --user pillow numpy pyzbar")
        return False
    except Exception as e:
        print(f"❌ Error: {e}")
        return False
    
    return True

if __name__ == "__main__":
    images = [
        "DOWNLOADED_FILES/camera_frame_15.png",
        "DOWNLOADED_FILES/u8x31u98x11xx12.png",
        "DOWNLOADED_FILES/Forest Road Incident – DO NOT OPEN_EXTRACTED/camera_frame_08.jpg",
        "DOWNLOADED_FILES/Forest Road Incident – DO NOT OPEN_EXTRACTED/camera_frame_12.jpg",
    ]
    
    for img in images:
        if os.path.exists(img):
            analyze_image(img)
