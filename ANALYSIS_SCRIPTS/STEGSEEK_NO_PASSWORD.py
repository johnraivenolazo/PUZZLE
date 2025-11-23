#!/usr/bin/env python3
"""
Try stegseek WITHOUT password - sometimes data is not password-protected
"""

import os
import subprocess
import sys
from pathlib import Path

def find_stegseek():
    """Find stegseek binary"""
    locations = ["stegseek", "/usr/bin/stegseek", "/usr/local/bin/stegseek"]
    for loc in locations:
        try:
            test = subprocess.run([loc, "--help"], capture_output=True, text=True, timeout=5)
            if test.returncode == 0 or "stegseek" in (test.stderr + test.stdout).lower():
                return loc
        except:
            continue
    return None

def find_critical_images():
    """Find the most important images to check"""
    images = []
    
    # Original image (we KNOW has LSB steganography!)
    orig = "DOWNLOADED_FILES/u8x31u98x11xx12.png"
    if os.path.exists(orig):
        images.append(("Original Image", orig))
    
    # Frame 15 (the critical one with metadata)
    frame15 = "DOWNLOADED_FILES/Forest Road Incident – DO NOT OPEN/camera_frame_15.png"
    if os.path.exists(frame15):
        images.append(("Frame 15 (Creature)", frame15))
    
    # Other frames in poem order
    poem_frames = {
        1: "hawk",
        2: "fox", 
        3: "wolf",
        4: "bear",
        5: "eagle"
    }
    
    frames_dir = "DOWNLOADED_FILES/Forest Road Incident – DO NOT OPEN"
    for i in [1, 2, 3, 4, 5]:
        frame = os.path.join(frames_dir, f"camera_frame_{i:02d}.png")
        if os.path.exists(frame):
            images.append((f"Frame {i:02d} ({poem_frames[i]})", frame))
    
    # All frames 1-23
    for i in range(1, 24):
        frame = os.path.join(frames_dir, f"camera_frame_{i:02d}.png")
        if os.path.exists(frame) and frame not in [img[1] for img in images]:
            images.append((f"Frame {i:02d}", frame))
    
    return images

def run_stegseek_no_pass(image_path, output_path):
    """Run stegseek WITHOUT password (empty string)"""
    stegseek = find_stegseek()
    if not stegseek:
        return False, "stegseek not found"
    
    try:
        # Try with empty string as password
        result = subprocess.run(
            [stegseek, image_path, "", output_path],
            capture_output=True,
            text=True,
            timeout=60
        )
        
        if os.path.exists(output_path) and os.path.getsize(output_path) > 0:
            return True, "Success!"
        else:
            return False, result.stderr + result.stdout
    except subprocess.TimeoutExpired:
        return False, "Timeout"
    except Exception as e:
        return False, str(e)

def main():
    print("="*60)
    print("STEGSEEK - TRY WITHOUT PASSWORD")
    print("="*60)
    print()
    
    stegseek = find_stegseek()
    if not stegseek:
        print("✗ stegseek not found!")
        return
    print(f"✓ Found stegseek: {stegseek}")
    print()
    
    images = find_critical_images()
    print(f"Checking {len(images)} critical images WITHOUT password...")
    print()
    
    output_dir = "FINDINGS/STEGSEEK_EXTRACTED_NO_PASS"
    os.makedirs(output_dir, exist_ok=True)
    
    found_any = False
    
    for name, image_path in images:
        basename = os.path.splitext(os.path.basename(image_path))[0]
        output_path = os.path.join(output_dir, f"{basename}_nopass")
        
        print(f"Checking: {name}")
        print(f"  Image: {os.path.basename(image_path)}")
        
        success, message = run_stegseek_no_pass(image_path, output_path)
        
        if success:
            print(f"  ✓ FOUND HIDDEN DATA!")
            size = os.path.getsize(output_path)
            print(f"  File size: {size} bytes")
            
            # Try to identify and show contents
            try:
                result = subprocess.run(["file", output_path], capture_output=True, text=True)
                if result.returncode == 0:
                    print(f"  Type: {result.stdout.strip()}")
            except:
                pass
            
            # If it's text, show preview
            try:
                with open(output_path, 'rb') as f:
                    data = f.read(200)
                    if all(32 <= b <= 126 or b in [9, 10, 13] for b in data):
                        print(f"  Preview: {data[:100].decode('utf-8', errors='ignore')}")
            except:
                pass
            
            found_any = True
            print()
        else:
            print(f"  ✗ No data")
            # Clean up empty file
            if os.path.exists(output_path) and os.path.getsize(output_path) == 0:
                os.remove(output_path)
            print()
    
    if found_any:
        print("="*60)
        print("✓ FOUND HIDDEN DATA! Check files in:", output_dir)
    else:
        print("="*60)
        print("✗ No hidden data found without password")
        print("\nNext steps:")
        print("  1. Try other steganalysis tools (stegsolve, zsteg, binwalk)")
        print("  2. Try different bit planes manually")
        print("  3. Check if data is in different encoding")

if __name__ == "__main__":
    main()

