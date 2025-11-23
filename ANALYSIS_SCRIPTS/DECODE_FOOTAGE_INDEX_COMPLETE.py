#!/usr/bin/env python3
"""
DECODE FOOTAGE_INDEX.CSV COMPLETELY
Analyze every frame and extract all information
"""

import sys
import csv
import binascii
import base64
import re
from pathlib import Path

sys.stdout.reconfigure(encoding='utf-8')

BASE_DIR = Path("DOWNLOADED_FILES")

def decode_hex(hex_str):
    """Decode hex string"""
    try:
        clean = re.sub(r'[^0-9a-fA-F]', '', hex_str)
        if len(clean) % 2 == 0 and len(clean) > 0:
            decoded = binascii.unhexlify(clean).decode('utf-8', errors='ignore')
            return decoded
    except:
        pass
    return None

def decode_base64(b64_str):
    """Decode base64 string"""
    try:
        text = b64_str.strip()
        missing_padding = len(text) % 4
        if missing_padding:
            text += '=' * (4 - missing_padding)
        decoded = base64.b64decode(text).decode('utf-8', errors='ignore')
        return decoded
    except:
        pass
    return None

def analyze_footage_index():
    print("\n" + "="*80)
    print("📹 COMPLETE FOOTAGE_INDEX.CSV DECODING")
    print("="*80)
    
    # Find the CSV file
    csv_files = list(BASE_DIR.glob("**/footage_index.csv"))
    
    if not csv_files:
        print("\n❌ footage_index.csv not found!")
        return
    
    csv_file = csv_files[0]
    print(f"\n✅ Found: {csv_file}")
    
    print("\n" + "="*80)
    print("📋 RAW CSV DATA:")
    print("="*80)
    
    frames_data = []
    
    with open(csv_file, 'r', encoding='utf-8', errors='ignore') as f:
        reader = csv.DictReader(f)
        
        print("\n📊 Column Headers:")
        headers = reader.fieldnames
        for header in headers:
            print(f"   - {header}")
        
        print("\n" + "="*80)
        print("🎬 FRAME ANALYSIS:")
        print("="*80)
        
        for row in reader:
            frame_num = row.get('Frame', row.get('frame', ''))
            timestamp = row.get('Timestamp', row.get('timestamp', ''))
            notes = row.get('Notes', row.get('notes', row.get('Description', row.get('description', ''))))
            
            frames_data.append({
                'frame': frame_num,
                'timestamp': timestamp,
                'notes': notes,
                'raw': row
            })
            
            print(f"\n🎬 FRAME {frame_num}:")
            print(f"   Timestamp: {timestamp}")
            print(f"   Notes: {notes}")
            
            # Check if notes contain hex/base64
            if notes:
                # Try hex decode
                hex_decoded = decode_hex(notes)
                if hex_decoded and len(hex_decoded) > 5:
                    print(f"   🔢 HEX DECODED: {hex_decoded}")
                
                # Try base64 decode
                b64_decoded = decode_base64(notes)
                if b64_decoded and len(b64_decoded) > 5:
                    print(f"   📦 BASE64 DECODED: {b64_decoded}")
            
            # Check all columns for encoded data
            for key, value in row.items():
                if value and key not in ['Frame', 'frame', 'Timestamp', 'timestamp', 'Notes', 'notes']:
                    hex_decoded = decode_hex(value)
                    if hex_decoded and len(hex_decoded) > 3:
                        print(f"   🔢 {key} (hex): {hex_decoded}")
                    
                    b64_decoded = decode_base64(value)
                    if b64_decoded and len(b64_decoded) > 3:
                        print(f"   📦 {key} (base64): {b64_decoded}")
    
    print("\n" + "="*80)
    print("🔍 KEY FINDINGS:")
    print("="*80)
    
    # Find critical frames
    critical_frames = []
    for frame in frames_data:
        notes = frame.get('notes', '').lower()
        if 'creature' in notes or 'warning' in notes or 'den' in notes:
            critical_frames.append(frame)
    
    if critical_frames:
        print("\n⚠️ CRITICAL FRAMES:")
        for frame in critical_frames:
            print(f"   Frame {frame['frame']}: {frame['notes']}")
    
    # Find frame 15 specifically
    frame_15 = None
    for frame in frames_data:
        if frame['frame'] == '15' or '15' in str(frame['frame']):
            frame_15 = frame
            break
    
    if frame_15:
        print("\n⭐ FRAME 15 (Critical):")
        print(f"   Timestamp: {frame_15['timestamp']}")
        print(f"   Notes: {frame_15['notes']}")
        print(f"   ⚠️ This frame contains the creature warning!")
    
    print("\n" + "="*80)
    print("📊 STATISTICS:")
    print("="*80)
    
    print(f"\n📹 Total Frames: {len(frames_data)}")
    print(f"⚠️ Critical Frames: {len(critical_frames)}")
    
    # Frame number analysis
    frame_numbers = [int(f['frame']) for f in frames_data if f['frame'].isdigit()]
    if frame_numbers:
        print(f"📊 Frame Range: {min(frame_numbers)} - {max(frame_numbers)}")
        print(f"📊 Frames mentioned in poem: 8, 12, 15")
        poem_frames = [f for f in frames_data if f['frame'] in ['8', '12', '15']]
        if poem_frames:
            print(f"\n🎯 POEM FRAMES (8, 12, 15):")
            for frame in poem_frames:
                print(f"   Frame {frame['frame']}: {frame['notes']}")
    
    print("\n" + "="*80)
    print("💡 ANALYSIS:")
    print("="*80)
    
    print("\n✅ Frame 15 is the most important:")
    print("   - Contains 'Warning: Creature appears in frame'")
    print("   - Has XMP metadata with Google Docs link")
    print("   - This is the climax of the story")
    
    print("\n✅ Poem frames (8, 12, 15):")
    print("   - Mentioned in poem/story")
    print("   - Frame 15 is the 'Creature' frame")
    print("   - These frames are significant")
    
    print("\n" + "="*80)
    
    return frames_data

if __name__ == "__main__":
    analyze_footage_index()


