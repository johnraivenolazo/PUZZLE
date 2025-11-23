#!/usr/bin/env python3
"""
Run stegseek on all puzzle images to extract hidden data
Works on Windows/WSL
"""

import os
import subprocess
import sys
from pathlib import Path

def find_stegseek():
    """Find stegseek binary"""
    # Try common locations
    locations = [
        "stegseek",
        "/usr/bin/stegseek",
        "/usr/local/bin/stegseek",
        "~/bin/stegseek",
    ]
    
    for loc in locations:
        try:
            result = subprocess.run(
                ["which", loc] if not os.path.isfile(loc) else ["ls", loc],
                capture_output=True,
                text=True
            )
            if result.returncode == 0 or os.path.isfile(loc):
                # Test if it works
                test = subprocess.run([loc, "--help"], capture_output=True, text=True)
                if test.returncode == 0 or "stegseek" in test.stderr.lower() or "stegseek" in test.stdout.lower():
                    return loc
        except:
            continue
    
    return None

def find_images():
    """Find all image files in the puzzle"""
    images = []
    
    # Original image
    orig = "DOWNLOADED_FILES/u8x31u98x11xx12.png"
    if os.path.exists(orig):
        images.append(orig)
    
    # Camera frames directory
    frames_dir = "DOWNLOADED_FILES/Forest Road Incident – DO NOT OPEN"
    if os.path.exists(frames_dir):
        # Look for camera_frame_*.png
        for i in range(1, 24):
            frame = os.path.join(frames_dir, f"camera_frame_{i:02d}.png")
            if os.path.exists(frame):
                images.append(frame)
        
        # Look for bear_dashcam_frame*.jpg
        for i in range(1, 24):
            frame = os.path.join(frames_dir, f"bear_dashcam_frame{i:02d}.jpg")
            if os.path.exists(frame):
                images.append(frame)
        
        # Find any other images
        for ext in ["*.png", "*.jpg", "*.jpeg", "*.bmp"]:
            for img in Path(frames_dir).glob(ext):
                if str(img) not in images:
                    images.append(str(img))
    
    # Find images in DOWNLOADED_FILES
    if os.path.exists("DOWNLOADED_FILES"):
        for ext in ["*.png", "*.jpg", "*.jpeg", "*.bmp"]:
            for img in Path("DOWNLOADED_FILES").glob(f"**/{ext}"):
                if str(img) not in images:
                    images.append(str(img))
    
    return images

def run_stegseek(image_path, wordlist_path, output_path):
    """Run stegseek on an image"""
    stegseek = find_stegseek()
    if not stegseek:
        return False, "stegseek not found"
    
    try:
        result = subprocess.run(
            [stegseek, image_path, wordlist_path, output_path],
            capture_output=True,
            text=True,
            timeout=300  # 5 minute timeout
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
    print("STEGSEEK COMPREHENSIVE IMAGE ANALYSIS")
    print("="*60)
    print()
    
    # Find stegseek
    print("Looking for stegseek...")
    stegseek = find_stegseek()
    if not stegseek:
        print("✗ stegseek not found!")
        print("\nTo install stegseek in WSL:")
        print("  sudo apt update")
        print("  sudo apt install stegseek")
        print("\nOr download from: https://github.com/RickdeJager/stegseek")
        return
    else:
        print(f"✓ Found stegseek: {stegseek}")
    
    # Check wordlist
    wordlist = "FINDINGS/stegseek_wordlist.txt"
    if not os.path.exists(wordlist):
        print(f"\n✗ Wordlist not found: {wordlist}")
        print("Creating wordlist...")
        subprocess.run([sys.executable, "ANALYSIS_SCRIPTS/create_stegseek_wordlist.py"])
    
    if os.path.exists(wordlist):
        wordlist_size = os.path.getsize(wordlist)
        with open(wordlist, 'r') as f:
            wordlist_lines = len(f.readlines())
        print(f"✓ Wordlist found: {wordlist} ({wordlist_lines} words, {wordlist_size} bytes)")
    else:
        print("✗ Could not create wordlist!")
        return
    
    # Find images
    print("\nFinding images...")
    images = find_images()
    print(f"✓ Found {len(images)} image files")
    
    # Create output directory
    output_dir = "FINDINGS/STEGSEEK_EXTRACTED"
    os.makedirs(output_dir, exist_ok=True)
    
    # Analyze each image
    print(f"\nAnalyzing {len(images)} images...")
    print("="*60)
    
    results = []
    
    for i, image in enumerate(images, 1):
        basename = os.path.splitext(os.path.basename(image))[0]
        output_path = os.path.join(output_dir, f"{basename}_extracted")
        
        print(f"\n[{i}/{len(images)}] {os.path.basename(image)}")
        print(f"  Wordlist: {wordlist}")
        print(f"  Output: {output_path}")
        
        # Run stegseek
        success, message = run_stegseek(image, wordlist, output_path)
        
        if success:
            print(f"  ✓ SUCCESS! Hidden data extracted!")
            # Check what was extracted
            if os.path.exists(output_path):
                size = os.path.getsize(output_path)
                print(f"  File size: {size} bytes")
                # Try to identify file type
                try:
                    result = subprocess.run(["file", output_path], capture_output=True, text=True)
                    if result.returncode == 0:
                        print(f"  File type: {result.stdout.strip()}")
                except:
                    pass
                
                # Show first few bytes (if text)
                try:
                    with open(output_path, 'rb') as f:
                        first_bytes = f.read(100)
                        if all(32 <= b <= 126 or b in [9, 10, 13] for b in first_bytes):
                            print(f"  Preview (text): {first_bytes[:50].decode('utf-8', errors='ignore')}")
                except:
                    pass
            
            results.append((image, output_path, "SUCCESS"))
        else:
            print(f"  ✗ No hidden data found")
            results.append((image, None, "NO_DATA"))
    
    # Summary
    print("\n" + "="*60)
    print("ANALYSIS COMPLETE")
    print("="*60)
    
    successful = sum(1 for _, _, status in results if status == "SUCCESS")
    print(f"\nResults:")
    print(f"  Total images analyzed: {len(images)}")
    print(f"  Images with hidden data: {successful}")
    print(f"  Images without hidden data: {len(images) - successful}")
    
    if successful > 0:
        print(f"\n✓ Extracted files saved in: {output_dir}/")
        print("\nFiles with hidden data:")
        for image, output, status in results:
            if status == "SUCCESS":
                print(f"  - {os.path.basename(image)} → {os.path.basename(output)}")
    
    print("\nTo manually run stegseek on a specific image:")
    print(f"  stegseek <image_file> {wordlist} <output_file>")

if __name__ == "__main__":
    main()

