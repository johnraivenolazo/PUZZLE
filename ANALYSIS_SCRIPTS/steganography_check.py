#!/usr/bin/env python3
"""
Check for steganography and hidden text in the image
"""

try:
    from PIL import Image
    import numpy as np
    
    img_path = "u8x31u98x11xx12.png"
    
    print("=" * 60)
    print("STEGANOGRAPHY & HIDDEN DATA CHECK")
    print("=" * 60)
    
    img = Image.open(img_path)
    print(f"\nImage size: {img.size}")
    print(f"Image mode: {img.mode}")
    
    # Convert to numpy array
    img_array = np.array(img)
    print(f"Array shape: {img_array.shape}")
    
    # Check LSB (Least Significant Bit) steganography
    print("\n1. LSB (Least Significant Bit) Analysis:")
    if img.mode == 'RGBA':
        r, g, b, a = img_array[:,:,0], img_array[:,:,1], img_array[:,:,2], img_array[:,:,3]
        
        # Extract LSB from red channel
        r_lsb = r & 1
        # Extract LSB from green channel
        g_lsb = g & 1
        # Extract LSB from blue channel
        b_lsb = b & 1
        
        # Try to read LSB as text
        for channel_name, lsb_data in [("Red", r_lsb), ("Green", g_lsb), ("Blue", b_lsb)]:
            # Flatten and convert to bytes
            bits = lsb_data.flatten()
            # Try to extract ASCII characters
            if len(bits) >= 8:
                chars = []
                for i in range(0, min(len(bits), 1000), 8):
                    byte_val = int(''.join(map(str, bits[i:i+8])), 2)
                    if 32 <= byte_val <= 126:  # Printable ASCII
                        chars.append(chr(byte_val))
                    elif byte_val == 0:
                        break
                    else:
                        break  # Non-printable, stop
                text = ''.join(chars)
                if len(text) > 0:
                    print(f"  {channel_name} channel LSB: {text[:100]}")
    
    # Check alpha channel for hidden data
    print("\n2. Alpha Channel Analysis:")
    if img.mode == 'RGBA':
        # Check if alpha channel has variations (might hide data)
        unique_alpha = np.unique(a)
        print(f"  Unique alpha values: {len(unique_alpha)}")
        if len(unique_alpha) > 2:
            print("  Alpha channel has variations (might contain hidden data)")
            # Try to extract text from alpha channel LSB
            a_lsb = a & 1
            bits = a_lsb.flatten()
            if len(bits) >= 8:
                chars = []
                for i in range(0, min(len(bits), 1000), 8):
                    byte_val = int(''.join(map(str, bits[i:i+8])), 2)
                    if 32 <= byte_val <= 126:
                        chars.append(chr(byte_val))
                    elif byte_val == 0:
                        break
                    else:
                        break
                text = ''.join(chars)
                if len(text) > 0:
                    print(f"  Alpha channel LSB: {text[:100]}")
    
    # Try extracting text from specific regions (especially where text is visible)
    print("\n3. Text Region Analysis:")
    # Based on image description, text is in bottom right corner
    # Image is 1920x1080, so bottom right might be around (1400-1920, 800-1080)
    if img.size[0] == 1920 and img.size[1] == 1080:
        text_region = img_array[800:, 1400:]
        print(f"  Bottom right region shape: {text_region.shape}")
        
        # Check if there's readable text in this region
        # Convert to grayscale
        if text_region.shape[2] == 4:  # RGBA
            gray = np.mean(text_region[:,:,:3], axis=2)
            # Look for patterns that might be text
            print(f"  Average brightness in text region: {np.mean(gray)}")
    
    # Try extracting data from specific pixel positions based on numbers
    print("\n4. Pixel Position Extraction:")
    numbers = [8, 31, 98, 11, 12]
    
    # Try coordinates: (x, y) = (number, number*10) or similar patterns
    for i, num in enumerate(numbers):
        # Try various coordinate interpretations
        x1, y1 = num, num * 10
        x2, y2 = num * 100, num
        x3, y3 = num, num
        
        if x1 < img.size[0] and y1 < img.size[1]:
            pixel1 = img_array[y1, x1]
            if img.mode == 'RGBA':
                print(f"  Position ({x1}, {y1}): RGBA={pixel1}")
    
    img.close()
    
except ImportError:
    print("PIL/Pillow or numpy not available.")
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()

print("\n" + "=" * 60)




