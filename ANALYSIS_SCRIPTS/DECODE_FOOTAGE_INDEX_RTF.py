#!/usr/bin/env python3
"""
DECODE FOOTAGE_INDEX.CSV - Extract actual CSV from RTF format
"""

import sys
import re
from pathlib import Path

sys.stdout.reconfigure(encoding='utf-8')

BASE_DIR = Path("DOWNLOADED_FILES")

def extract_csv_from_rtf(rtf_content):
    """Extract CSV data from RTF format"""
    # RTF files have text embedded between control codes
    # Look for the actual CSV content
    
    # Find the CSV header and data
    # Pattern: timestamp,filename,status,notes followed by data
    
    lines = rtf_content.split('\n')
    csv_data = []
    in_csv = False
    
    for line in lines:
        # Check if this is a CSV line (has comma and date)
        if ',' in line and ('2024-04' in line or 'bear_dashcam' in line):
            # Clean RTF codes
            clean_line = re.sub(r'\\[a-z]+\d*', '', line)  # Remove RTF commands
            clean_line = re.sub(r'[{}]', '', clean_line)  # Remove braces
            clean_line = clean_line.strip()
            if clean_line:
                csv_data.append(clean_line)
    
    return csv_data

def main():
    print("\n" + "="*80)
    print("📹 FOOTAGE_INDEX.CSV - COMPLETE DECODING")
    print("="*80)
    
    csv_file = BASE_DIR / "Forest Road Incident – DO NOT OPEN" / "footage_index.csv"
    
    if not csv_file.exists():
        csv_file = BASE_DIR / "Forest_Road_Incident_Extracted_Final" / "Forest Road Incident – DO NOT OPEN" / "footage_index.csv"
    
    if not csv_file.exists():
        print("\n❌ footage_index.csv not found!")
        return
    
    print(f"\n✅ Found: {csv_file.name}")
    
    # Read as text to handle RTF
    with open(csv_file, 'r', encoding='utf-8', errors='ignore') as f:
        rtf_content = f.read()
    
    print("\n📋 Extracting CSV from RTF format...")
    
    # Extract CSV data
    csv_lines = extract_csv_from_rtf(rtf_content)
    
    if not csv_lines:
        # Try simpler extraction - just look for lines with commas and dates
        all_lines = rtf_content.split('\n')
        csv_lines = []
        for line in all_lines:
            if ',' in line and ('2024' in line or 'bear' in line or 'frame' in line):
                # Try to clean it
                clean = line.replace('\\', '').replace('{', '').replace('}', '').strip()
                if clean and ',' in clean:
                    csv_lines.append(clean)
    
    print(f"\n✅ Extracted {len(csv_lines)} lines")
    
    if csv_lines:
        print("\n" + "="*80)
        print("📋 CSV DATA:")
        print("="*80)
        
        # Parse CSV
        if csv_lines:
            # First line is header
            header = csv_lines[0]
            print(f"\n📊 HEADER: {header}")
            
            print("\n" + "="*80)
            print("🎬 ALL FRAMES:")
            print("="*80)
            
            frames = []
            for i, line in enumerate(csv_lines[1:], 1):
                parts = line.split(',')
                if len(parts) >= 4:
                    timestamp = parts[0].strip()
                    filename = parts[1].strip()
                    status = parts[2].strip()
                    notes = ','.join(parts[3:]).strip()
                    
                    frames.append({
                        'num': i,
                        'timestamp': timestamp,
                        'filename': filename,
                        'status': status,
                        'notes': notes
                    })
                    
                    print(f"\n🎬 FRAME {i:02d}: {filename}")
                    print(f"   Timestamp: {timestamp}")
                    print(f"   Status: {status}")
                    print(f"   Notes: {notes}")
                    
                    # Check for frame number in filename
                    frame_match = re.search(r'frame(\d+)', filename, re.IGNORECASE)
                    if frame_match:
                        frame_num = int(frame_match.group(1))
                        if frame_num in [8, 12, 15]:
                            print(f"   ⭐ POEM FRAME! (mentioned in puzzle)")
            
            print("\n" + "="*80)
            print("🔍 KEY FINDINGS:")
            print("="*80)
            
            # Find critical frames
            print("\n⚠️ CRITICAL FRAMES:")
            for frame in frames:
                notes_lower = frame['notes'].lower()
                if 'creature' in notes_lower or 'warning' in notes_lower:
                    print(f"\n   🎬 FRAME {frame['num']:02d}: {frame['filename']}")
                    print(f"      ⚠️ {frame['notes']}")
                    print(f"      Timestamp: {frame['timestamp']}")
            
            # Frame 15 specifically
            frame_15 = None
            for frame in frames:
                if 'frame15' in frame['filename'].lower() or frame['num'] == 15:
                    frame_15 = frame
                    break
            
            if frame_15:
                print("\n⭐ FRAME 15 (MOST IMPORTANT):")
                print(f"   Filename: {frame_15['filename']}")
                print(f"   Timestamp: {frame_15['timestamp']}")
                print(f"   Status: {frame_15['status']}")
                print(f"   Notes: {frame_15['notes']}")
                print(f"   ⚠️ This frame contains XMP metadata with Google Docs link!")
            
            # Poem frames
            print("\n🎯 POEM FRAMES (8, 12, 15):")
            for frame in frames:
                frame_match = re.search(r'frame(\d+)', frame['filename'], re.IGNORECASE)
                if frame_match:
                    frame_num = int(frame_match.group(1))
                    if frame_num in [8, 12, 15]:
                        print(f"\n   Frame {frame_num:02d}: {frame['filename']}")
                        print(f"      Notes: {frame['notes']}")
            
            print("\n" + "="*80)
            print("📊 STATISTICS:")
            print("="*80)
            print(f"\n📹 Total Frames: {len(frames)}")
            print(f"📅 Date: {frames[0]['timestamp'] if frames else 'N/A'}")
            
            # Count critical
            critical = [f for f in frames if 'creature' in f['notes'].lower() or 'warning' in f['notes'].lower()]
            print(f"⚠️ Critical Frames: {len(critical)}")
    
    else:
        # Show raw data
        print("\n📋 RAW RTF CONTENT (first 1000 chars):")
        print(rtf_content[:1000])
        
        # Try to extract manually
        print("\n🔍 Searching for frame data...")
        # Look for the pattern in the original content
        if 'bear_dashcam_frame15' in rtf_content:
            print("✅ Found Frame 15 reference!")
        if 'Warning: Creature' in rtf_content:
            print("✅ Found Creature warning!")
    
    print("\n" + "="*80)

if __name__ == "__main__":
    main()


