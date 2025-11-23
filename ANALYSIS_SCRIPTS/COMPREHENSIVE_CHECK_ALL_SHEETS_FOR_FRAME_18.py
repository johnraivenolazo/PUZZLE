#!/usr/bin/env python3
"""
COMPREHENSIVE CHECK - ALL SHEETS FOR FRAME 18 LINK
Check every cell, every sheet, for Frame 18 references or links
"""

import sys
import binascii
import re
from pathlib import Path
import openpyxl
from openpyxl.utils import get_column_letter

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

def check_all_sheets():
    print("\n" + "="*80)
    print("🔍 COMPREHENSIVE CHECK - ALL SHEETS FOR FRAME 18")
    print("="*80)
    
    xlsx_file = BASE_DIR / "Northern Forest Disappearances - 2024.xlsx"
    
    if not xlsx_file.exists():
        print("\n❌ XLSX file not found!")
        return
    
    print(f"\n✅ Found: {xlsx_file.name}")
    
    wb = openpyxl.load_workbook(xlsx_file, data_only=True)
    
    print(f"\n📊 All Sheets: {wb.sheetnames}")
    
    # Check EACH sheet
    for sheet_name in wb.sheetnames:
        print("\n" + "="*80)
        print(f"📋 SHEET: {sheet_name}")
        print("="*80)
        
        sheet = wb[sheet_name]
        max_row = sheet.max_row
        max_col = sheet.max_column
        
        print(f"\n📊 Dimensions: {max_row} rows x {max_col} columns")
        
        # Check every cell
        frame_18_cells = []
        hex_cells = []
        url_cells = []
        
        for row in range(1, max_row + 1):
            for col in range(1, max_col + 1):
                cell = sheet.cell(row=row, column=col)
                cell_value = cell.value
                
                if cell_value:
                    col_letter = get_column_letter(col)
                    cell_ref = f"{col_letter}{row}"
                    val_str = str(cell_value).lower()
                    
                    # Check for Frame 18
                    if any(ref in val_str for ref in ['frame18', 'frame_18', 'bear_dashcam_frame18', 'creature partially']):
                        frame_18_cells.append((cell_ref, cell_value))
                        print(f"\n   ⚠️ FRAME 18 REFERENCE at {cell_ref}: {cell_value}")
                    
                    # Check for hex
                    if isinstance(cell_value, str) and re.match(r'^[0-9a-fA-F]{10,}$', cell_value):
                        decoded = decode_hex(cell_value)
                        if decoded:
                            hex_cells.append((cell_ref, cell_value, decoded))
                            # Check if Frame 18 related
                            if any(keyword in decoded.lower() for keyword in ['frame18', 'frame_18', 'bear_dashcam_frame18', '18']):
                                print(f"\n   🔢 HEX at {cell_ref} decodes to Frame 18 link:")
                                print(f"      Hex: {cell_value[:60]}...")
                                print(f"      Decoded: {decoded}")
                            
                            # Check if URL
                            if 'http' in decoded.lower() or 'drive' in decoded.lower() or 'google' in decoded.lower():
                                url_cells.append((cell_ref, cell_value, decoded))
                                print(f"\n   🔗 URL at {cell_ref}:")
                                print(f"      Hex: {cell_value[:60]}...")
                                print(f"      Decoded: {decoded}")
                    
                    # Check for URL pattern
                    if isinstance(cell_value, str):
                        url_match = re.search(r'https?://[^\s<>"{}|\\^`\[\]]+', cell_value, re.IGNORECASE)
                        if url_match:
                            url_cells.append((cell_ref, cell_value, url_match.group(0)))
                            print(f"\n   🔗 URL at {cell_ref}: {url_match.group(0)}")
        
        # Summary for this sheet
        if frame_18_cells:
            print(f"\n✅ Found {len(frame_18_cells)} Frame 18 reference(s)")
        else:
            print(f"\n❌ No Frame 18 references found in this sheet")
        
        if hex_cells:
            print(f"\n📊 Found {len(hex_cells)} hex string(s) - checking for Frame 18...")
        
        if url_cells:
            print(f"\n🔗 Found {len(url_cells)} URL(s) - checking for Frame 18...")
            for cell_ref, original, url in url_cells:
                if 'frame18' in url.lower() or '18' in url.lower():
                    print(f"   ⚠️ {cell_ref} might be Frame 18 link: {url}")
    
    # Special focus on Camera Recovery sheet
    print("\n" + "="*80)
    print("⭐ SPECIAL FOCUS: CAMERA RECOVERY SHEET")
    print("="*80)
    
    camera_sheet = wb['Camera Recovery']
    
    print("\n🔍 Checking B9 cell more carefully (where password was found)...")
    b9_cell = camera_sheet['B9']
    if b9_cell.value:
        b9_value = str(b9_cell.value)
        print(f"\n   B9 full value: {b9_value}")
        
        # Try to extract hex portion
        hex_match = re.search(r'([0-9a-fA-F]{20,})', b9_value, re.IGNORECASE)
        if hex_match:
            hex_portion = hex_match.group(1)
            print(f"\n   Hex portion found: {hex_portion[:60]}...")
            decoded = decode_hex(hex_portion)
            if decoded:
                print(f"   Hex decodes to: {decoded}")
                if 'frame' in decoded.lower() or '18' in decoded.lower():
                    print(f"   ⚠️ MIGHT BE FRAME 18 REFERENCE!")
        
        # Check for anything after hex
        parts = re.split(r'[0-9a-fA-F]{20,}', b9_value, flags=re.IGNORECASE)
        if len(parts) > 1:
            print(f"\n   Parts after hex: {parts[1:]}")
            for part in parts[1:]:
                if part.strip():
                    print(f"      Additional data: {part[:100]}")
    
    # Check Row 11 (B11) - "what's incomprehensible?"
    print("\n🔍 Checking B11 cell (what's incomprehensible?)...")
    b11_cell = camera_sheet['B11']
    if b11_cell.value:
        print(f"   B11 value: {b11_cell.value}")
        # Maybe "what's incomprehensible?" = Frame 18?
    
    print("\n" + "="*80)
    print("💡 ANALYSIS:")
    print("="*80)
    
    print("\n❌ No direct Frame 18 references found in spreadsheet")
    print("💡 Possible reasons:")
    print("   1. Frame 18 link is in a different location")
    print("   2. Frame 18 needs to be derived/calculated")
    print("   3. Frame 18 is in Google Drive folder (not spreadsheet)")
    print("   4. Frame 18 doesn't exist as separate file")
    
    print("\n" + "="*80)

if __name__ == "__main__":
    check_all_sheets()


