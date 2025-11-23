#!/usr/bin/env python3
"""
Parse the extracted files and show what needs to be submitted
"""

import os
import re

extract_path = "Forest_Road_Incident_Extracted_Final/Forest Road Incident – DO NOT OPEN"

print("=" * 70)
print("ANALYZING EXTRACTED FILES - WHAT TO SUBMIT TO SIR")
print("=" * 70)

# Read incident_notes.txt (RTF format)
notes_path = os.path.join(extract_path, "incident_notes.txt")
if os.path.exists(notes_path):
    with open(notes_path, 'r', encoding='utf-8', errors='ignore') as f:
        notes_content = f.read()
    # Extract plain text from RTF
    notes_text = notes_content.split('\\cf0 ')[-1].replace('\\', '').replace('}', '').strip()
    print("\n" + "=" * 70)
    print("INCIDENT NOTES:")
    print("=" * 70)
    print(notes_text)

# Read footage_index.csv (it's RTF format)
csv_path = os.path.join(extract_path, "footage_index.csv")
if os.path.exists(csv_path):
    print("\n" + "=" * 70)
    print("FOOTAGE INDEX:")
    print("=" * 70)
    with open(csv_path, 'r', encoding='utf-8', errors='ignore') as f:
        content = f.read()
    
    # Extract CSV data from RTF
    # Find the CSV content after \cf0
    csv_match = re.search(r'\\cf0\s+(timestamp,filename,status,notes.*?)(?=\\})', content, re.DOTALL)
    if csv_match:
        csv_data = csv_match.group(1)
        # Clean RTF formatting
        csv_data = csv_data.replace('\\', '').replace('}', '').strip()
        print(csv_data)
        
        # Check for important frames
        if 'creature' in csv_data.lower() or 'warning' in csv_data.lower():
            print("\n" + "=" * 70)
            print("⚠️  IMPORTANT FRAMES FOUND:")
            print("=" * 70)
            lines = csv_data.split('\n')
            for line in lines:
                if 'creature' in line.lower() or 'warning' in line.lower():
                    print(f"  {line}")

# List image files
print("\n" + "=" * 70)
print("IMAGE FILES EXTRACTED:")
print("=" * 70)
image_files = ['camera_frame_08.jpg', 'camera_frame_12.jpg', 'camera_frame_15.png']
for img_file in image_files:
    img_path = os.path.join(extract_path, img_file)
    if os.path.exists(img_path):
        size = os.path.getsize(img_path)
        print(f"  - {img_file} ({size:,} bytes)")

print("\n" + "=" * 70)
print("🎉 SUMMARY - WHAT TO SUBMIT TO SIR:")
print("=" * 70)
print("""
Based on the extracted files, you need to submit:

1. **Incident Notes**: The warning message
   "It was waiting. Lights too bright.
   The shadows moved before the sound.
   Do not follow the road after dark."

2. **Footage Index**: The CSV file showing all camera frames
   - Frame 15 is important: "Warning: Creature appears in frame"

3. **Key Camera Frames**: 
   - camera_frame_08.jpg
   - camera_frame_12.jpg
   - camera_frame_15.png (creature appears!)

4. **Password Found**: ROAD6120
   (Likely from "ROAD" + frame numbers or timestamp)

This completes the entire puzzle! Submit all these files to sir!
""")

print("=" * 70)
