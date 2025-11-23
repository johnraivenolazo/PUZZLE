#!/usr/bin/env python3
"""
CHECK FRAME 18 IMAGE - Full Analysis
Check if image exists, has metadata, hidden data, etc.
"""

import sys
from pathlib import Path
from PIL import Image
from PIL.ExifTags import TAGS
import base64

sys.stdout.reconfigure(encoding='utf-8')

BASE_DIR = Path("DOWNLOADED_FILES")

def check_frame_18_image():
    print("\n" + "="*80)
    print("🔍 CHECKING FRAME 18 IMAGE - FULL ANALYSIS")
    print("="*80)
    
    # Search for Frame 18 in multiple locations
    search_paths = [
        BASE_DIR / "Forest Road Incident – DO NOT OPEN",
        BASE_DIR / "Forest_Road_Incident_Extracted_Final" / "Forest Road Incident – DO NOT OPEN",
    ]
    
    frame_18_patterns = [
        "frame18*",
        "frame_18*",
        "*frame18*",
        "*frame_18*",
        "bear_dashcam_frame18*",
        "camera_frame_18*",
        "*18.jpg",
        "*18.png",
        "*18.jpeg",
    ]
    
    print("\n📂 SEARCHING FOR FRAME 18 IMAGE...")
    
    found_files = []
    for search_path in search_paths:
        if search_path.exists():
            for pattern in frame_18_patterns:
                files = list(search_path.glob(pattern))
                found_files.extend(files)
    
    # Remove duplicates
    found_files = list(set(found_files))
    
    if found_files:
        print(f"\n✅ Found {len(found_files)} file(s):")
        for f in found_files:
            print(f"   - {f.name}")
        
        # Analyze each file
        for img_file in found_files:
            print("\n" + "="*80)
            print(f"📸 ANALYZING: {img_file.name}")
            print("="*80)
            
            try:
                # Open image
                img = Image.open(img_file)
                
                print(f"\n📊 IMAGE INFO:")
                print(f"   Format: {img.format}")
                print(f"   Mode: {img.mode}")
                print(f"   Size: {img.size}")
                print(f"   File Size: {img_file.stat().st_size / 1024:.2f} KB")
                
                # Check EXIF metadata
                print(f"\n📋 EXIF METADATA:")
                exifdata = img.getexif()
                if exifdata:
                    for tag_id in exifdata:
                        tag = TAGS.get(tag_id, tag_id)
                        data = exifdata.get(tag_id)
                        if data:
                            print(f"   {tag}: {data}")
                else:
                    print("   No EXIF metadata found")
                
                # Check XMP metadata (like Frame 15)
                print(f"\n🔍 XMP METADATA:")
                if hasattr(img, 'getxmp'):
                    xmp_data = img.getxmp()
                    if xmp_data:
                        print("   ✅ XMP metadata found!")
                        # Check for UserComment (like Frame 15)
                        if 'UserComment' in str(xmp_data):
                            print("   ⚠️ UserComment found - might contain hidden link!")
                            # Try to extract
                            try:
                                import xml.etree.ElementTree as ET
                                root = ET.fromstring(str(xmp_data))
                                for elem in root.iter():
                                    if 'UserComment' in str(elem.text) or 'usercomment' in str(elem.text).lower():
                                        print(f"      {elem.text}")
                            except:
                                pass
                    else:
                        print("   No XMP metadata found")
                else:
                    print("   XMP check not available")
                
                # Check if image has steganography potential
                print(f"\n🔍 STEGANOGRAPHY CHECK:")
                if img.mode in ['RGB', 'RGBA']:
                    print("   ✅ RGB/RGBA mode - good for steganography")
                    # Check LSB (Least Significant Bit)
                    if img.mode == 'RGB':
                        r, g, b = img.split()
                        # Sample first few pixels
                        print("   Can check LSB planes for hidden data")
                else:
                    print(f"   Mode: {img.mode} - might not be suitable for steganography")
                
            except Exception as e:
                print(f"   ❌ Error analyzing image: {e}")
    
    else:
        print("\n❌ Frame 18 image NOT FOUND in downloaded files!")
        print("\n🔍 CHECKING FOOTAGE INDEX...")
        
        # Check footage_index.csv
        footage_index = BASE_DIR / "Forest Road Incident – DO NOT OPEN" / "footage_index.csv"
        if not footage_index.exists():
            footage_index = BASE_DIR / "Forest_Road_Incident_Extracted_Final" / "Forest Road Incident – DO NOT OPEN" / "footage_index.csv"
        
        if footage_index.exists():
            with open(footage_index, 'r', encoding='utf-8', errors='ignore') as f:
                content = f.read()
                if 'frame18' in content.lower() or 'bear_dashcam_frame18' in content:
                    print("   ✅ Frame 18 mentioned in footage_index.csv")
                    # Extract filename
                    import re
                    match = re.search(r'(bear_dashcam_frame18[^,\s]+)', content, re.IGNORECASE)
                    if match:
                        filename = match.group(1)
                        print(f"   Filename from CSV: {filename}")
                        print(f"   ⚠️ Image file might need to be downloaded!")
                        print(f"   Check if this file exists in the ZIP or needs separate download")
    
    print("\n" + "="*80)
    print("💡 RECOMMENDATION:")
    print("="*80)
    
    if not found_files:
        print("\n⚠️ Frame 18 image is NOT in downloaded files!")
        print("   Possible reasons:")
        print("   1. Only Frame 15 was included in ZIP")
        print("   2. Frame 18 needs to be downloaded separately")
        print("   3. Frame 18 might be in a different location")
        print("\n🔍 Check:")
        print("   - Original ZIP file contents")
        print("   - Google Drive folder for Frame 18")
        print("   - If Frame 18 has important metadata like Frame 15!")
    
    print("\n" + "="*80)

if __name__ == "__main__":
    check_frame_18_image()


