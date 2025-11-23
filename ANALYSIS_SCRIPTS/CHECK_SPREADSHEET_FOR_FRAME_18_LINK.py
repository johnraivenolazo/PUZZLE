#!/usr/bin/env python3
"""
CHECK SPREADSHEET FOR FRAME 18 LINK
Check all sheets, especially Camera Recovery, for hex-encoded Frame 18 link
"""

import sys
import csv
import binascii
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

def check_all_cells_for_frame18():
    """Check all CSV files for Frame 18 references"""
    print("\n" + "="*80)
    print("🔍 CHECKING SPREADSHEET FOR FRAME 18 LINK")
    print("="*80)
    
    # Find all CSV files
    csv_files = list(BASE_DIR.glob("*Northern Forest*.csv"))
    
    if not csv_files:
        print("\n❌ CSV files not found!")
        return
    
    print(f"\n✅ Found {len(csv_files)} CSV file(s)")
    
    for csv_file in csv_files:
        print("\n" + "="*80)
        print(f"📊 ANALYZING: {csv_file.name}")
        print("="*80)
        
        with open(csv_file, 'r', encoding='utf-8', errors='ignore') as f:
            content = f.read()
            
            # Check if this is Camera Recovery sheet
            is_camera_recovery = 'Camera Recovery' in csv_file.name or 'Camera' in csv_file.name
            
            print(f"\n📋 Sheet Type: {'Camera Recovery' if is_camera_recovery else 'Other'}")
            
            # Check for Frame 18 references
            frame_18_refs = [
                'frame18',
                'frame_18',
                'bear_dashcam_frame18',
                'frame 18',
                '18',
            ]
            
            found_refs = []
            for ref in frame_18_refs:
                if ref.lower() in content.lower():
                    found_refs.append(ref)
            
            if found_refs:
                print(f"\n✅ Frame 18 references found: {found_refs}")
            else:
                print(f"\n❌ No direct Frame 18 references found")
            
            # Check for hex strings that might decode to Frame 18 link
            print("\n" + "="*80)
            print("🔢 CHECKING HEX STRINGS:")
            print("="*80)
            
            # Find all hex-like strings
            hex_pattern = r'[0-9a-fA-F]{10,}'
            hex_strings = re.findall(hex_pattern, content)
            
            print(f"\n📊 Found {len(hex_strings)} potential hex strings")
            
            # Decode and check for Frame 18 or download links
            relevant_hex = []
            for hex_str in hex_strings[:50]:  # Limit to first 50
                decoded = decode_hex(hex_str)
                if decoded:
                    # Check if decoded contains frame 18, drive, google, download, etc.
                    decoded_lower = decoded.lower()
                    if any(keyword in decoded_lower for keyword in [
                        'frame18', 'frame_18', 'bear_dashcam_frame18',
                        'drive.google.com', 'google.com/drive',
                        'download', 'file', '.jpg', '.png',
                        '18',
                    ]):
                        relevant_hex.append((hex_str, decoded))
                        print(f"\n   🔢 HEX: {hex_str[:50]}...")
                        print(f"   ✅ DECODED: {decoded[:100]}")
                        if len(decoded) > 100:
                            print(f"      ... (truncated, full length: {len(decoded)})")
            
            if not relevant_hex:
                print("\n   ❌ No hex strings decoded to Frame 18 links")
            
            # Read CSV properly
            print("\n" + "="*80)
            print("📋 CSV STRUCTURE:")
            print("="*80)
            
            f.seek(0)  # Reset file pointer
            reader = csv.DictReader(f)
            
            print(f"\n📊 Headers: {reader.fieldnames}")
            
            # Read all rows
            rows = list(reader)
            print(f"📊 Total rows: {len(rows)}")
            
            # Check Camera Recovery sheet structure
            if is_camera_recovery:
                print("\n" + "="*80)
                print("📹 CAMERA RECOVERY SHEET ANALYSIS:")
                print("="*80)
                
                # Look for Time and Log Entry columns
                print("\n🔍 Checking each row...")
                for i, row in enumerate(rows, 1):
                    # Check all columns
                    for col_name, col_value in row.items():
                        if col_value:
                            # Check if contains hex
                            if re.match(r'^[0-9a-fA-F]{10,}$', col_value):
                                decoded = decode_hex(col_value)
                                if decoded:
                                    print(f"\n   Row {i}, Column '{col_name}':")
                                    print(f"      Hex: {col_value[:60]}...")
                                    print(f"      Decoded: {decoded[:100]}")
                                    
                                    # Check if relevant to Frame 18
                                    if 'frame18' in decoded.lower() or 'frame_18' in decoded.lower() or '18' in decoded:
                                        print(f"      ⚠️ MIGHT BE FRAME 18 LINK!")
                            
                            # Check if mentions Frame 18
                            if 'frame18' in col_value.lower() or 'frame_18' in col_value.lower():
                                print(f"\n   ⚠️ Row {i}, Column '{col_name}': {col_value}")
            
            # Check for URL patterns
            print("\n" + "="*80)
            print("🔗 CHECKING FOR URL PATTERNS:")
            print("="*80)
            
            url_patterns = [
                r'https?://[^\s<>"{}|\\^`\[\]]+',
                r'drive\.google\.com/[^\s<>"{}|\\^`\[\]]+',
                r'google\.com/drive/[^\s<>"{}|\\^`\[\]]+',
            ]
            
            urls_found = []
            for pattern in url_patterns:
                matches = re.findall(pattern, content, re.IGNORECASE)
                urls_found.extend(matches)
            
            if urls_found:
                print(f"\n✅ Found {len(urls_found)} URL(s):")
                for url in set(urls_found):
                    print(f"   {url}")
                    if 'frame18' in url.lower() or '18' in url:
                        print(f"      ⚠️ MIGHT BE FRAME 18 LINK!")
            else:
                print("\n❌ No URLs found in CSV")

def main():
    print("\n" + "="*80)
    print("🔍 COMPREHENSIVE SPREADSHEET CHECK FOR FRAME 18")
    print("="*80)
    
    print("\n🎯 GOAL:")
    print("   Find hex-encoded link to Frame 18 image")
    print("   Check Camera Recovery sheet specifically")
    print("   Decode all hex strings")
    print("   Look for Frame 18 references")
    
    check_all_cells_for_frame18()
    
    print("\n" + "="*80)
    print("💡 SUMMARY:")
    print("="*80)
    
    print("\n✅ Checked all CSV files")
    print("✅ Decoded hex strings")
    print("✅ Looked for Frame 18 references")
    print("✅ Checked Camera Recovery sheet")
    
    print("\n" + "="*80)

if __name__ == "__main__":
    main()


