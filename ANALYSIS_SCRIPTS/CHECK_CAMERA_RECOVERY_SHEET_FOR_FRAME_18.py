#!/usr/bin/env python3
"""
CHECK CAMERA RECOVERY SHEET FOR FRAME 18 LINK
Read XLSX file and check Camera Recovery sheet specifically
"""

import sys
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

def main():
    print("\n" + "="*80)
    print("🔍 CHECKING CAMERA RECOVERY SHEET FOR FRAME 18")
    print("="*80)
    
    # Find XLSX file
    xlsx_file = BASE_DIR / "Northern Forest Disappearances - 2024.xlsx"
    
    if not xlsx_file.exists():
        print("\n❌ XLSX file not found!")
        return
    
    print(f"\n✅ Found: {xlsx_file.name}")
    
    # Try to read XLSX using openpyxl or pandas
    try:
        import openpyxl
        print("\n📖 Reading XLSX file with openpyxl...")
        
        wb = openpyxl.load_workbook(xlsx_file, data_only=True)
        
        print(f"\n📊 Sheets found: {wb.sheetnames}")
        
        # Find Camera Recovery sheet
        camera_recovery_sheet = None
        for sheet_name in wb.sheetnames:
            if 'Camera' in sheet_name or 'Recovery' in sheet_name:
                camera_recovery_sheet = wb[sheet_name]
                break
        
        if not camera_recovery_sheet:
            print("\n❌ Camera Recovery sheet not found!")
            print(f"   Available sheets: {wb.sheetnames}")
            return
        
        print(f"\n✅ Found Camera Recovery sheet: {camera_recovery_sheet.title}")
        
        print("\n" + "="*80)
        print("📋 CAMERA RECOVERY SHEET - ALL CELLS:")
        print("="*80)
        
        # Read all cells
        all_data = []
        max_row = camera_recovery_sheet.max_row
        max_col = camera_recovery_sheet.max_column
        
        print(f"\n📊 Sheet dimensions: {max_row} rows x {max_col} columns")
        
        print("\n🔍 Reading all cells...")
        for row in range(1, max_row + 1):
            row_data = []
            for col in range(1, max_col + 1):
                cell = camera_recovery_sheet.cell(row=row, column=col)
                cell_value = cell.value
                if cell_value:
                    row_data.append((row, col, cell_value))
            
            if row_data:
                all_data.append(row_data)
                print(f"\n   Row {row}:")
                for r, c, val in row_data:
                    col_letter = openpyxl.utils.get_column_letter(c)
                    print(f"      {col_letter}{r}: {val}")
                    
                    # Check if hex
                    if isinstance(val, str) and re.match(r'^[0-9a-fA-F]{10,}$', val):
                        decoded = decode_hex(val)
                        if decoded:
                            print(f"         🔢 HEX DECODED: {decoded[:100]}")
                            
                            # Check if Frame 18 related
                            if 'frame18' in decoded.lower() or 'frame_18' in decoded.lower() or 'bear_dashcam_frame18' in decoded.lower():
                                print(f"         ⚠️ MIGHT BE FRAME 18 LINK!")
                            
                            # Check if URL
                            if 'http' in decoded.lower() or 'drive' in decoded.lower() or 'google' in decoded.lower():
                                print(f"         🔗 MIGHT BE URL!")
        
        print("\n" + "="*80)
        print("🔍 SEARCHING FOR FRAME 18 REFERENCES:")
        print("="*80)
        
        frame_18_found = False
        for row_data in all_data:
            for r, c, val in row_data:
                val_str = str(val).lower()
                if any(ref in val_str for ref in ['frame18', 'frame_18', 'bear_dashcam_frame18', '18']):
                    col_letter = openpyxl.utils.get_column_letter(c)
                    print(f"\n   ⚠️ Found at {col_letter}{r}: {val}")
                    frame_18_found = True
        
        if not frame_18_found:
            print("\n   ❌ No direct Frame 18 references found")
        
        print("\n" + "="*80)
        print("🔢 DECODING ALL HEX STRINGS:")
        print("="*80)
        
        hex_decoded_count = 0
        for row_data in all_data:
            for r, c, val in row_data:
                if isinstance(val, str):
                    # Check if looks like hex
                    if re.match(r'^[0-9a-fA-F]{10,}$', val):
                        decoded = decode_hex(val)
                        if decoded:
                            col_letter = openpyxl.utils.get_column_letter(c)
                            print(f"\n   {col_letter}{r}: {val[:50]}...")
                            print(f"      Decoded: {decoded[:150]}")
                            hex_decoded_count += 1
                            
                            # Check if relevant
                            if any(keyword in decoded.lower() for keyword in ['frame', '18', 'drive', 'google', 'http', 'download', '.jpg', '.png']):
                                print(f"      ⚠️ RELEVANT TO FRAME 18!")
        
        if hex_decoded_count == 0:
            print("\n   ❌ No hex strings found to decode")
        
        print("\n" + "="*80)
        print("📋 KNOWN CAMERA RECOVERY DATA (from previous analysis):")
        print("="*80)
        
        print("\n   Row B8: 'WHERE THE ROAD LEADS' (2024-04-02 21:45)")
        print("   Row B9: Hex + 'ROAD6120' (2024-04-03 22:00)")
        print("   Row B11: 'what's incomprehensible?' (hex decoded)")
        
        print("\n💡 Checking if Row B9 or other rows have Frame 18 link...")
        
        # Check Row B9 specifically (where password was found)
        try:
            b9_cell = camera_recovery_sheet['B9']
            if b9_cell.value:
                print(f"\n   B9 value: {b9_cell.value[:100]}...")
                # Try to decode if hex
                if isinstance(b9_cell.value, str):
                    decoded = decode_hex(b9_cell.value)
                    if decoded:
                        print(f"   B9 decoded: {decoded[:200]}...")
        except:
            pass
        
    except ImportError:
        print("\n⚠️ openpyxl not installed. Trying to use pandas...")
        try:
            import pandas as pd
            print("\n📖 Reading XLSX with pandas...")
            
            # Read all sheets
            xls = pd.ExcelFile(xlsx_file)
            print(f"\n📊 Sheets: {xls.sheet_names}")
            
            # Find Camera Recovery sheet
            camera_sheet_name = None
            for sheet in xls.sheet_names:
                if 'Camera' in sheet or 'Recovery' in sheet:
                    camera_sheet_name = sheet
                    break
            
            if camera_sheet_name:
                df = pd.read_excel(xlsx_file, sheet_name=camera_sheet_name)
                print(f"\n✅ Found: {camera_sheet_name}")
                print(f"\n📊 Shape: {df.shape}")
                print(f"\n📋 Columns: {df.columns.tolist()}")
                print(f"\n📋 First few rows:")
                print(df.head(20))
                
                # Check all cells for Frame 18 or hex
                print("\n🔍 Checking all cells for Frame 18 references...")
                for col in df.columns:
                    for idx, val in df[col].items():
                        if pd.notna(val):
                            val_str = str(val).lower()
                            if 'frame18' in val_str or 'frame_18' in val_str or '18' in val_str:
                                print(f"\n   Found at {col}{idx+1}: {val}")
                            
                            # Check if hex
                            if isinstance(val, str) and re.match(r'^[0-9a-fA-F]{10,}$', val):
                                decoded = decode_hex(val)
                                if decoded and ('frame' in decoded.lower() or '18' in decoded.lower() or 'drive' in decoded.lower()):
                                    print(f"\n   {col}{idx+1} (hex decoded): {decoded[:150]}")
            else:
                print("\n❌ Camera Recovery sheet not found!")
        except ImportError:
            print("\n❌ Neither openpyxl nor pandas installed!")
            print("   Install with: pip install openpyxl pandas")
    except Exception as e:
        print(f"\n❌ Error reading XLSX: {e}")
        import traceback
        traceback.print_exc()
    
    print("\n" + "="*80)

if __name__ == "__main__":
    main()


