#!/usr/bin/env python3
"""
Extract data from specific cells in the Google Sheet
Using the cell references from the reference number
"""

import requests
import csv
import io

print("=" * 70)
print("EXTRACTING SPREADSHEET CELL DATA")
print("=" * 70)

# Google Sheets URL (export as CSV)
sheet_id = "1osKKmlCMDmtANJw8_CQ0dCx_eeE3m4vXy37UsKhWtUw"
sheet_url_csv = f"https://docs.google.com/spreadsheets/d/{sheet_id}/export?format=csv&gid=0"

print(f"\nSheet ID: {sheet_id}")
print(f"CSV Export URL: {sheet_url_csv}")

# Cell references from reference number
cells_to_check = [
    "H1",   # From H1D
    "D3",   # From D3N_
    "D17",  # From D17
    "D29",  # From D29
    "D38",  # From D38
]

print(f"\nCells to extract: {cells_to_check}")

print("\n" + "=" * 70)
print("ATTEMPTING TO DOWNLOAD SHEET DATA")
print("=" * 70)

try:
    print("\nDownloading sheet as CSV...")
    response = requests.get(sheet_url_csv, timeout=10)
    
    if response.status_code == 200:
        print("✓ Sheet downloaded successfully!")
        
        # Parse CSV
        csv_data = response.text
        reader = csv.reader(io.StringIO(csv_data))
        rows = list(reader)
        
        print(f"\nSheet dimensions: {len(rows)} rows")
        if rows:
            print(f"Columns: {len(rows[0])} columns")
        
        # Extract specific cells
        print("\n" + "=" * 70)
        print("EXTRACTING CELL DATA")
        print("=" * 70)
        
        # Convert letter to column index (A=0, B=1, ..., H=7, D=3)
        def col_letter_to_index(letter):
            return ord(letter.upper()) - ord('A')
        
        # Convert row number to index (row 1 = index 0)
        def row_num_to_index(row_num):
            return row_num - 1
        
        for cell_ref in cells_to_check:
            # Parse cell reference (e.g., "H1", "D17")
            import re
            match = re.match(r'([A-Z]+)(\d+)', cell_ref.upper())
            if match:
                col_letter = match.group(1)
                row_num = int(match.group(2))
                
                col_idx = col_letter_to_index(col_letter[-1])  # Use last letter for single column
                row_idx = row_num_to_index(row_num)
                
                print(f"\nCell {cell_ref}:")
                print(f"  Column: {col_letter} (index {col_idx})")
                print(f"  Row: {row_num} (index {row_idx})")
                
                # Extract data
                if row_idx < len(rows):
                    row = rows[row_idx]
                    if col_idx < len(row):
                        cell_value = row[col_idx]
                        if cell_value:
                            print(f"  ✓ Value: {cell_value}")
                        else:
                            print(f"  ✗ Empty")
                    else:
                        print(f"  ✗ Column index out of range")
                else:
                    print(f"  ✗ Row index out of range")
        
        # Save full sheet data
        with open("spreadsheet_data.csv", "w", encoding="utf-8", newline="") as f:
            writer = csv.writer(f)
            writer.writerows(rows)
        print("\n✓ Full sheet data saved to: spreadsheet_data.csv")
        
        # Display first few rows to see structure
        print("\n" + "=" * 70)
        print("SHEET PREVIEW (First 10 rows)")
        print("=" * 70)
        for i, row in enumerate(rows[:10], 1):
            print(f"Row {i}: {row}")
        
    else:
        print(f"✗ Failed to download: Status {response.status_code}")
        print("Note: Sheet might require authentication or be private")
        
except requests.exceptions.RequestException as e:
    print(f"✗ Error downloading sheet: {e}")
    print("\nAlternative: Manually check the cells in the browser")
    print(f"Go to: https://docs.google.com/spreadsheets/d/{sheet_id}/edit")
    print("\nCells to check:")
    for cell in cells_to_check:
        print(f"  - {cell}")

except Exception as e:
    print(f"✗ Error: {e}")
    import traceback
    traceback.print_exc()

print("\n" + "=" * 70)
print("MANUAL CHECK INSTRUCTIONS")
print("=" * 70)

print("\nIf automatic extraction fails, manually check:")
print(f"1. Open: https://docs.google.com/spreadsheets/d/{sheet_id}/edit")
print("\n2. Check these cells:")
for cell in cells_to_check:
    print(f"   - {cell}")
    print(f"     Click on {cell} or press Ctrl+G and type {cell}")

print("\n3. Look for any data in these cells")
print("   (They might appear empty but could have:")
print("   - Hidden text")
print("   - Comments")
print("   - Conditional formatting")
print("   - Hyperlinks")

print("\n" + "=" * 70)




