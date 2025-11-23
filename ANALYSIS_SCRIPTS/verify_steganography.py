#!/usr/bin/env python3
"""
Verify steganographic data in the red glow areas of each frame
Extract hidden words from the 5 frames in order
"""

try:
    from PIL import Image, ImageEnhance
    import numpy as np
    import cv2
    
    img_path = "u8x31u98x11xx12.png"
    
    print("=" * 60)
    print("VERIFYING STEGANOGRAPHY IN RED GLOW AREAS")
    print("=" * 60)
    
    # Open image
    img = Image.open(img_path)
    print(f"\nImage size: {img.size}")
    print(f"Image mode: {img.mode}")
    
    # Convert to numpy array
    img_array = np.array(img)
    
    # Based on image description: 5 frames horizontally across upper-middle section
    # Image is 1920x1080
    # Frames are in the upper-middle section, horizontally arranged
    
    # Define approximate regions for each frame (need to adjust based on actual positions)
    # Frame regions should be in the center-top area
    frame_width = img.size[0] // 5  # Roughly 5 equal frames
    frame_height = 300  # Approximate height
    top_y = 100  # Starting from top
    bottom_y = top_y + frame_height
    
    print("\n" + "=" * 60)
    print("ANALYZING EACH FRAME FOR HIDDEN WORDS")
    print("=" * 60)
    
    # Expected words in order: SEND, YOUR, FULL, REAL, NAME
    expected_words = ["SEND", "YOUR", "FULL", "REAL", "NAME"]
    frame_names = ["Hawk (First)", "Fox (Next)", "Wolf (Third)", "Bear (Fourth)", "Eagle (Last)"]
    
    results = []
    
    for frame_idx in range(5):
        frame_name = frame_names[frame_idx]
        expected = expected_words[frame_idx]
        
        print(f"\n{'='*60}")
        print(f"FRAME {frame_idx + 1}: {frame_name}")
        print(f"Expected word: {expected}")
        print(f"{'='*60}")
        
        # Define frame region (adjust these coordinates based on actual frame positions)
        left = frame_idx * frame_width
        right = left + frame_width
        
        # Extract frame region
        frame_region = img_array[top_y:bottom_y, left:right]
        
        if frame_region.size == 0:
            print("  Frame region is empty, trying different coordinates...")
            continue
        
        print(f"  Frame region: ({left}, {top_y}) to ({right}, {bottom_y})")
        print(f"  Frame region shape: {frame_region.shape}")
        
        # Method 1: Extract LSB from red channel (most likely for red glow steganography)
        if frame_region.shape[2] >= 3:
            red_channel = frame_region[:, :, 0]
            
            print(f"\n  1. LSB Extraction from Red Channel:")
            
            # Extract LSB
            red_lsb = red_channel & 1
            
            # Try to extract text from LSB
            bits = red_lsb.flatten()
            
            # Extract bytes (8 bits per character)
            chars = []
            for i in range(0, min(len(bits), 1000), 8):
                byte_bits = bits[i:i+8]
                if len(byte_bits) < 8:
                    break
                byte_val = int(''.join(map(str, byte_bits)), 2)
                if 32 <= byte_val <= 126:  # Printable ASCII
                    chars.append(chr(byte_val))
                elif byte_val == 0:
                    break
                else:
                    # Allow some non-printable, might still be part of text
                    if byte_val == 10 or byte_val == 13:  # Newline/CR
                        chars.append(' ')
                    elif 0 <= byte_val < 32:
                        break
            
            text = ''.join(chars).strip()
            if text:
                print(f"     Extracted: '{text[:50]}...'")
                if expected.lower() in text.lower():
                    print(f"     ✓ FOUND '{expected}' in extracted text!")
                    results.append(expected)
                else:
                    print(f"     ✗ '{expected}' NOT found")
        
        # Method 2: Enhance brightness and check red channel for visible text
        print(f"\n  2. Brightness Enhancement (Red Channel):")
        
        # Extract red channel
        red_only = Image.fromarray(frame_region[:, :, 0], mode='L')
        
        # Enhance brightness
        enhancer = ImageEnhance.Brightness(red_only)
        bright_red = enhancer.enhance(5.0)  # 5x brightness
        
        # Convert back to array and look for patterns
        bright_array = np.array(bright_red)
        
        # Check for text-like patterns (high contrast regions)
        threshold = np.mean(bright_array) + np.std(bright_array)
        text_regions = bright_array > threshold
        
        print(f"     Brightness enhanced, looking for high-contrast regions...")
        print(f"     High-contrast pixels: {np.sum(text_regions)}")
        
        # Method 3: Extract LSB from all channels in red glow areas
        print(f"\n  3. Multi-channel LSB Extraction:")
        
        # Focus on pixels with high red values (the red glow)
        if frame_region.shape[2] >= 3:
            red_values = frame_region[:, :, 0]
            # Find pixels with high red (the glow)
            glow_mask = red_values > np.percentile(red_values, 75)
            
            if np.sum(glow_mask) > 0:
                print(f"     Red glow pixels found: {np.sum(glow_mask)}")
                
                # Extract LSB from red glow pixels
                r_glow = frame_region[:, :, 0][glow_mask]
                g_glow = frame_region[:, :, 1][glow_mask]
                b_glow = frame_region[:, :, 2][glow_mask]
                
                # Try extracting text from each channel
                for channel_name, channel_data in [("Red", r_glow), ("Green", g_glow), ("Blue", b_glow)]:
                    lsb = channel_data & 1
                    bits = lsb.flatten()
                    
                    chars = []
                    for i in range(0, min(len(bits), 500), 8):
                        byte_bits = bits[i:i+8]
                        if len(byte_bits) < 8:
                            break
                        byte_val = int(''.join(map(str, byte_bits)), 2)
                        if 32 <= byte_val <= 126:
                            chars.append(chr(byte_val))
                        elif byte_val == 0:
                            break
                    
                    text = ''.join(chars).strip()
                    if text and len(text) >= 3:
                        print(f"     {channel_name} channel LSB: '{text[:30]}...'")
                        if expected.lower() in text.lower():
                            print(f"     ✓ FOUND '{expected}' in {channel_name} channel!")
                            if frame_name not in [r[0] for r in results]:
                                results.append((frame_name, expected))
        
        # Method 4: Check alpha channel if present
        if frame_region.shape[2] == 4:
            print(f"\n  4. Alpha Channel Analysis:")
            alpha = frame_region[:, :, 3]
            
            # Extract LSB from alpha
            alpha_lsb = alpha & 1
            bits = alpha_lsb.flatten()
            
            chars = []
            for i in range(0, min(len(bits), 500), 8):
                byte_bits = bits[i:i+8]
                if len(byte_bits) < 8:
                    break
                byte_val = int(''.join(map(str, byte_bits)), 2)
                if 32 <= byte_val <= 126:
                    chars.append(chr(byte_val))
                elif byte_val == 0:
                    break
            
            text = ''.join(chars).strip()
            if text:
                print(f"     Alpha LSB: '{text[:30]}...'")
                if expected.lower() in text.lower():
                    print(f"     ✓ FOUND '{expected}' in alpha channel!")
    
    print("\n" + "=" * 60)
    print("VERIFICATION RESULTS")
    print("=" * 60)
    
    if len(results) == 5:
        print("\n✓ SUCCESS! All 5 words found:")
        solution = " ".join([r[1] if isinstance(r, tuple) else r for r in results])
        print(f"\n  SOLUTION: {solution}")
        print("\n✓ VERIFIED: SEND YOUR FULL REAL NAME")
    else:
        print(f"\n⚠ Found {len(results)} out of 5 words")
        print("  May need to adjust frame coordinates or extraction method")
    
    img.close()
    
except ImportError as e:
    print(f"Missing library: {e}")
    print("\nTrying alternative method without OpenCV...")
    
    from PIL import Image, ImageEnhance
    import numpy as np
    
    # Simplified version without cv2
    img_path = "u8x31u98x11xx12.png"
    img = Image.open(img_path)
    img_array = np.array(img)
    
    print(f"Image size: {img.size}")
    print("\nAnalyzing red channel LSB across entire image...")
    
    # Extract LSB from red channel
    red_channel = img_array[:, :, 0]
    red_lsb = red_channel & 1
    
    # Try to extract text
    bits = red_lsb.flatten()
    chars = []
    for i in range(0, min(len(bits), 2000), 8):
        byte_bits = bits[i:i+8]
        if len(byte_bits) < 8:
            break
        byte_val = int(''.join(map(str, byte_bits)), 2)
        if 32 <= byte_val <= 126:
            chars.append(chr(byte_val))
        elif byte_val == 0:
            break
    
    text = ''.join(chars).strip()
    print(f"\nExtracted text from red channel LSB:")
    print(f"  {text[:200]}...")
    
    # Check for expected words
    expected = ["SEND", "YOUR", "FULL", "REAL", "NAME"]
    found = []
    for word in expected:
        if word in text.upper():
            found.append(word)
            print(f"  ✓ Found: {word}")
    
    if len(found) == 5:
        print("\n✓ VERIFIED: SEND YOUR FULL REAL NAME")
    
    img.close()
    
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()

print("\n" + "=" * 60)




