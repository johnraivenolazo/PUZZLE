#!/usr/bin/env python3
"""
Manually extract LSB from images (we know there's data in the original!)
"""

from PIL import Image
import numpy as np
import os

def extract_lsb_channels(image_path, output_dir):
    """Extract LSB from each color channel"""
    
    print(f"Processing: {os.path.basename(image_path)}")
    
    try:
        img = Image.open(image_path)
        pixels = np.array(img)
        
        print(f"  Image size: {img.size}")
        print(f"  Mode: {img.mode}")
        
        if img.mode == 'RGB':
            channels = 3
        elif img.mode == 'RGBA':
            channels = 4
        else:
            print(f"  Converting to RGB...")
            img = img.convert('RGB')
            pixels = np.array(img)
            channels = 3
        
        print(f"  Channels: {channels}")
        print()
        
        basename = os.path.splitext(os.path.basename(image_path))[0]
        
        # Extract LSB from each channel
        for ch in range(channels):
            lsb = (pixels[:,:,ch] & 1) * 255
            output_path = os.path.join(output_dir, f"{basename}_channel_{ch}_lsb.png")
            Image.fromarray(lsb.astype('uint8')).save(output_path)
            print(f"  Saved: {os.path.basename(output_path)}")
        
        # Combine all channels
        if channels == 3:
            lsb_r = (pixels[:,:,0] & 1) * 255
            lsb_g = (pixels[:,:,1] & 1) * 255
            lsb_b = (pixels[:,:,2] & 1) * 255
            combined = np.dstack([lsb_r, lsb_g, lsb_b])
            output_path = os.path.join(output_dir, f"{basename}_all_channels_lsb.png")
            Image.fromarray(combined.astype('uint8')).save(output_path)
            print(f"  Saved: {os.path.basename(output_path)}")
        
        # Extract LSB as binary data
        binary_output = os.path.join(output_dir, f"{basename}_lsb_binary.bin")
        with open(binary_output, 'wb') as f:
            for ch in range(channels):
                lsb_bits = (pixels[:,:,ch] & 1).flatten()
                # Convert bits to bytes
                for i in range(0, len(lsb_bits) - 7, 8):
                    byte = 0
                    for j in range(8):
                        byte |= (lsb_bits[i+j] << j)
                    f.write(bytes([byte]))
        print(f"  Saved: {os.path.basename(binary_output)}")
        print(f"  Binary size: {os.path.getsize(binary_output)} bytes")
        
        # Try to extract text from binary
        text_output = os.path.join(output_dir, f"{basename}_lsb_text.txt")
        with open(binary_output, 'rb') as f:
            data = f.read()
            # Try to decode as text
            try:
                text = data.decode('utf-8', errors='ignore')
                with open(text_output, 'w', encoding='utf-8') as tf:
                    tf.write(text)
                print(f"  Saved: {os.path.basename(text_output)}")
                if len(text.strip()) > 0:
                    print(f"  Preview: {text[:200]}")
            except:
                pass
        
        return True
        
    except Exception as e:
        print(f"  ✗ Error: {e}")
        return False

def main():
    print("="*60)
    print("MANUAL LSB EXTRACTION")
    print("="*60)
    print()
    
    output_dir = "FINDINGS/MANUAL_LSB_EXTRACTED"
    os.makedirs(output_dir, exist_ok=True)
    
    # Critical images
    images = [
        "DOWNLOADED_FILES/u8x31u98x11xx12.png",
        "DOWNLOADED_FILES/Forest Road Incident – DO NOT OPEN/camera_frame_15.png",
    ]
    
    # Also check poem order frames
    for i in [1, 2, 3, 4, 5]:
        frame = f"DOWNLOADED_FILES/Forest Road Incident – DO NOT OPEN/camera_frame_{i:02d}.png"
        if os.path.exists(frame):
            images.append(frame)
    
    print(f"Extracting LSB from {len(images)} images...")
    print()
    
    for image in images:
        if os.path.exists(image):
            extract_lsb_channels(image, output_dir)
            print()
    
    print("="*60)
    print(f"✓ Extraction complete. Check: {output_dir}/")

if __name__ == "__main__":
    main()

