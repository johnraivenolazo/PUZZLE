#!/usr/bin/env python3
"""
Extract data from zsteg results - get full output for each detection
"""

import subprocess
import os

def run_zsteg_full(image_path):
    """Run zsteg and extract full data for each detection"""
    
    print(f"Running zsteg on: {os.path.basename(image_path)}")
    print("="*60)
    
    # Run zsteg with all options
    cmd = ["zsteg", image_path, "-a"]
    
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
        
        print(result.stdout)
        
        if result.stderr:
            print("Errors:", result.stderr)
        
        # Also try extracting each detection
        print("\n" + "="*60)
        print("Trying to extract data from each detection...")
        print("="*60)
        
        detections = [
            "b1,bgr,lsb,xy",
            "b2,r,lsb,xy",
            "b2,g,lsb,xy",
            "b2,rgb,lsb,xy",
            "b2,bgr,lsb,xy",
            "b2,rgba,lsb,xy",
            "b4,r,lsb,xy",
            "b4,g,lsb,xy",
            "b4,b,lsb,xy",
            "b4,rgb,msb,xy",
            "b4,bgr,lsb,xy",
            "b4,bgr,msb,xy",
            "b4,rgba,lsb,xy",
            "b4,abgr,msb,xy",
        ]
        
        output_dir = "FINDINGS/ZSTEG_EXTRACTED"
        os.makedirs(output_dir, exist_ok=True)
        
        basename = os.path.splitext(os.path.basename(image_path))[0]
        
        for detection in detections:
            output_file = os.path.join(output_dir, f"{basename}_{detection.replace(',', '_')}.bin")
            output_txt = os.path.join(output_dir, f"{basename}_{detection.replace(',', '_')}.txt")
            
            # Extract with zsteg
            extract_cmd = ["zsteg", image_path, "-E", detection, output_file]
            
            try:
                result = subprocess.run(extract_cmd, capture_output=True, text=True, timeout=60)
                
                if os.path.exists(output_file) and os.path.getsize(output_file) > 0:
                    size = os.path.getsize(output_file)
                    print(f"\n✓ {detection}: {size} bytes -> {os.path.basename(output_file)}")
                    
                    # Try to read as text
                    try:
                        with open(output_file, 'rb') as f:
                            data = f.read(1000)  # First 1000 bytes
                            
                        # Check if it's text
                        if all(32 <= b <= 126 or b in [9, 10, 13] for b in data):
                            text = data.decode('utf-8', errors='ignore')
                            with open(output_txt, 'w', encoding='utf-8') as tf:
                                tf.write(text)
                            print(f"  Text preview: {text[:200]}")
                        else:
                            # Show hex preview
                            print(f"  Hex preview: {data[:100].hex()}")
                    except Exception as e:
                        print(f"  Could not read: {e}")
                else:
                    print(f"✗ {detection}: No data extracted")
                    
            except Exception as e:
                print(f"✗ {detection}: Error - {e}")
        
        print(f"\n✓ Extraction complete. Files in: {output_dir}/")
        
    except subprocess.TimeoutExpired:
        print("Timeout!")
    except Exception as e:
        print(f"Error: {e}")

def main():
    image = "DOWNLOADED_FILES/u8x31u98x11xx12.png"
    
    if os.path.exists(image):
        run_zsteg_full(image)
    else:
        print(f"Image not found: {image}")

if __name__ == "__main__":
    main()

