#!/usr/bin/env python3
"""
FIND MISSING FRAME 18 IMAGE
Frame 18 is mentioned in footage_index.csv but image is missing!
Need to find where it can be downloaded.
"""

import sys
from pathlib import Path
import zipfile
import re

sys.stdout.reconfigure(encoding='utf-8')

BASE_DIR = Path("DOWNLOADED_FILES")

def check_zip_contents():
    """Check ZIP file for Frame 18"""
    print("\n" + "="*80)
    print("🔍 CHECKING ZIP FILE FOR FRAME 18")
    print("="*80)
    
    zip_file = BASE_DIR / "Forest Road Incident – DO NOT OPEN.zip"
    
    if not zip_file.exists():
        print("\n❌ ZIP file not found!")
        return
    
    print(f"\n✅ ZIP file found: {zip_file.name}")
    
    try:
        with zipfile.ZipFile(zip_file, 'r') as zip_ref:
            all_files = zip_ref.namelist()
            
            print(f"\n📦 ZIP FILE CONTENTS ({len(all_files)} files):")
            print("="*80)
            
            frame_files = []
            for filename in all_files:
                print(f"   - {filename}")
                if 'frame' in filename.lower() or '18' in filename:
                    frame_files.append(filename)
            
            print("\n" + "="*80)
            print("🔍 FRAME-RELATED FILES:")
            print("="*80)
            
            if frame_files:
                for frame_file in frame_files:
                    print(f"   ✅ {frame_file}")
            else:
                print("   ❌ No frame-related files found in ZIP!")
            
            # Check specifically for frame 18
            frame_18_files = [f for f in all_files if '18' in f and ('frame' in f.lower() or 'bear' in f.lower())]
            
            print("\n" + "="*80)
            print("🔍 FRAME 18 SPECIFIC FILES:")
            print("="*80)
            
            if frame_18_files:
                for f18_file in frame_18_files:
                    print(f"   ✅ FOUND: {f18_file}")
                    # Try to extract info
                    try:
                        file_info = zip_ref.getinfo(f18_file)
                        print(f"      Size: {file_info.file_size / 1024:.2f} KB")
                        print(f"      Date: {file_info.date_time}")
                    except:
                        pass
            else:
                print("   ❌ Frame 18 image NOT in ZIP file!")
                print("   ⚠️ It might need to be downloaded separately!")
            
            # Check what frames ARE in the ZIP
            frames_in_zip = [f for f in all_files if 'frame' in f.lower() and (f.endswith('.jpg') or f.endswith('.png'))]
            
            print("\n" + "="*80)
            print("📋 FRAMES IN ZIP:")
            print("="*80)
            
            if frames_in_zip:
                for frame in sorted(frames_in_zip):
                    print(f"   ✅ {frame}")
                    # Extract frame number
                    match = re.search(r'frame(\d+)', frame, re.IGNORECASE)
                    if match:
                        frame_num = match.group(1)
                        print(f"      Frame Number: {frame_num}")
            else:
                print("   ❌ No frame images found in ZIP!")
            
    except Exception as e:
        print(f"\n❌ Error reading ZIP: {e}")

def check_footage_index_for_download_info():
    """Check if footage_index has download links"""
    print("\n" + "="*80)
    print("🔍 CHECKING FOOTAGE_INDEX.CSV FOR DOWNLOAD INFO")
    print("="*80)
    
    footage_index = BASE_DIR / "Forest Road Incident – DO NOT OPEN" / "footage_index.csv"
    
    if not footage_index.exists():
        footage_index = BASE_DIR / "Forest_Road_Incident_Extracted_Final" / "Forest Road Incident – DO NOT OPEN" / "footage_index.csv"
    
    if footage_index.exists():
        with open(footage_index, 'r', encoding='utf-8', errors='ignore') as f:
            content = f.read()
            
            # Find Frame 18 entry
            if 'frame18' in content.lower() or 'bear_dashcam_frame18' in content:
                print("\n✅ Frame 18 found in footage_index.csv")
                
                # Extract Frame 18 line
                lines = content.split('\n')
                for line in lines:
                    if 'frame18' in line.lower() or 'bear_dashcam_frame18' in line.lower():
                        print(f"\n📋 Frame 18 Entry:")
                        print(f"   {line}")
                        
                        # Check for URL or download link
                        if 'http' in line or 'drive' in line.lower() or 'google' in line.lower():
                            import re
                            url_match = re.search(r'https?://[^\s<>"{}|\\^`\[\]]+', line)
                            if url_match:
                                print(f"\n   🔗 URL FOUND: {url_match.group(0)}")
                        else:
                            print(f"   ⚠️ No download URL in footage_index")
                
                # Check for pattern - maybe all frames need separate download?
                frame_count = len([l for l in lines if 'bear_dashcam_frame' in l.lower()])
                print(f"\n📊 Total frames in index: {frame_count}")
                
                # Check what we have vs what's in index
                extracted_frames = ['08', '12', '15']  # Frames we have
                print(f"\n📦 Frames we have: {', '.join(extracted_frames)}")
                print(f"❌ Frame 18 is MISSING!")

def main():
    print("\n" + "="*80)
    print("🔍 FINDING MISSING FRAME 18 IMAGE")
    print("="*80)
    
    print("\n⚠️ ISSUE FOUND:")
    print("   - Frame 18 is mentioned in footage_index.csv")
    print("   - Notes: 'Creature partially visible'")
    print("   - But image file is NOT in extracted files!")
    print("   - This might be important - Frame 15 has hidden metadata!")
    
    check_zip_contents()
    check_footage_index_for_download_info()
    
    print("\n" + "="*80)
    print("💡 RECOMMENDATION:")
    print("="*80)
    
    print("\n⚠️ Frame 18 image is MISSING!")
    print("\n🔍 Check:")
    print("   1. Original ZIP file - maybe it wasn't extracted?")
    print("   2. Google Drive folder - might be separate file")
    print("   3. Spreadsheet - might have link to Frame 18")
    print("   4. Frame 18 might have hidden data like Frame 15!")
    
    print("\n📋 Frame 18 Details:")
    print("   - Filename: bear_dashcam_frame18.jpg")
    print("   - Notes: 'Creature partially visible'")
    print("   - Status: ok")
    print("   - Date: 2024-04-05 23:05")
    print("   - ⚠️ Second creature reference after Frame 15!")
    
    print("\n" + "="*80)

if __name__ == "__main__":
    main()


