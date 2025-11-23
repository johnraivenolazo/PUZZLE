#!/usr/bin/env python3
"""
Advanced Steganography Detection
Uses multiple techniques to find hidden data
"""
from PIL import Image
import numpy as np
import sys

def extract_lsb(image_path, output_path=None):
    """Extract data from Least Significant Bits"""
    img = Image.open(image_path)
    pixels = np.array(img)
    
    results = []
    
    if len(pixels.shape) == 3:
        for channel_idx in range(pixels.shape[2]):
            channel = pixels[:, :, channel_idx]
            # Extract LSB
            lsb = channel & 1
            # Convert to bytes
            lsb_bytes = np.packbits(lsb.flatten())
            
            # Try to find readable text
            try:
                text = lsb_bytes.tobytes().decode('utf-8', errors='ignore')
                # Look for password-like strings
                words = text.split()
                for word in words:
                    if 4 <= len(word) <= 30 and word.isalnum():
                        results.append(f"Channel {channel_idx} LSB: {word}")
            except:
                pass
    
    return results

def analyze_bit_planes(image_path):
    """Analyze each bit plane for hidden data"""
    img = Image.open(image_path)
    pixels = np.array(img.convert('RGB'))
    
    results = []
    
    for channel_idx in range(3):
        channel = pixels[:, :, channel_idx]
        for bit in range(8):
            bit_plane = (channel >> bit) & 1
            # Check if bit plane has patterns
            if bit_plane.sum() > 0:
                # Convert to text
                try:
                    bit_bytes = np.packbits(bit_plane.flatten())
                    text = bit_bytes[:500].tobytes().decode('utf-8', errors='ignore')
                    if any(c.isprintable() and c.isalnum() for c in text[:20]):
                        clean_text = ''.join(c for c in text[:100] if c.isprintable())
                        if len(clean_text) >= 4:
                            results.append(f"Channel {channel_idx}, Bit {bit}: {clean_text[:50]}")
                except:
                    pass
    
    return results

if __name__ == '__main__':
    images = [
        "DOWNLOADED_FILES/Forest Road Incident – DO NOT OPEN_EXTRACTED/Forest Road Incident – DO NOT OPEN/camera_frame_08.jpg",
        "DOWNLOADED_FILES/Forest Road Incident – DO NOT OPEN_EXTRACTED/Forest Road Incident – DO NOT OPEN/camera_frame_12.jpg",
        "DOWNLOADED_FILES/Forest Road Incident – DO NOT OPEN_EXTRACTED/Forest Road Incident – DO NOT OPEN/camera_frame_15.png"
    ]
    
    print("=== ADVANCED STEGANOGRAPHY ANALYSIS ===\n")
    
    for img_path in images:
        print(f"\n{'='*60}")
        print(f"Analyzing: {os.path.basename(img_path)}")
        print(f"{'='*60}")
        
        # LSB Analysis
        print("\n[LSB Analysis]")
        lsb_results = extract_lsb(img_path)
        for result in lsb_results[:10]:
            print(f"  {result}")
        
        # Bit Plane Analysis
        print("\n[Bit Plane Analysis]")
        bit_results = analyze_bit_planes(img_path)
        for result in bit_results[:10]:
            print(f"  {result}")
