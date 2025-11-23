#!/usr/bin/env python3
"""
Download spreadsheet in different formats to find hidden cells
"""

import requests
import os

sheet_id = "1osKKmlCMDmtANJw8_CQ0dCx_eeE3m4vXy37UsKhWtUw"

print("=" * 70)
print("DOWNLOADING SPREADSHEET IN DIFFERENT FORMATS")
print("=" * 70)

# Try different export formats
formats = {
    "xlsx": "https://docs.google.com/spreadsheets/d/{}/export?format=xlsx&id={}",
    "ods": "https://docs.google.com/spreadsheets/d/{}/export?format=ods&id={}",
    "pdf": "https://docs.google.com/spreadsheets/d/{}/export?format=pdf&id={}",
}

for fmt, url_template in formats.items():
    try:
        url = url_template.format(sheet_id, sheet_id)
        print(f"\nTrying {fmt.upper()} format...")
        response = requests.get(url, allow_redirects=True)
        
        if response.status_code == 200:
            filename = f"spreadsheet_hidden_check.{fmt}"
            with open(filename, "wb") as f:
                f.write(response.content)
            print(f"✓ Downloaded: {filename} ({len(response.content)} bytes)")
        else:
            print(f"✗ Failed: Status {response.status_code}")
    except Exception as e:
        print(f"✗ Error: {e}")

print("\n" + "=" * 70)
print("Now checking XLSX/ODS for hidden cells...")
print("=" * 70)

# Try to read XLSX if available
try:
    import openpyxl
    if os.path.exists("spreadsheet_hidden_check.xlsx"):
        print("\nReading XLSX file...")
        wb = openpyxl.load_workbook("spreadsheet_hidden_check.xlsx")
        ws = wb.active
        
        print(f"Sheet name: {ws.title}")
        print(f"Max row: {ws.max_row}")
        print(f"Max column: {ws.max_column}")
        
        # Check for hidden rows/columns
        hidden_rows = []
        hidden_cols = []
        
        for row_idx in range(1, ws.max_row + 1):
            if ws.row_dimensions[row_idx].hidden:
                hidden_rows.append(row_idx)
        
        for col_idx in range(1, ws.max_column + 1):
            col_letter = openpyxl.utils.get_column_letter(col_idx)
            if ws.column_dimensions[col_letter].hidden:
                hidden_cols.append(col_letter)
        
        if hidden_rows:
            print(f"\n⚠ Hidden rows found: {hidden_rows}")
        if hidden_cols:
            print(f"⚠ Hidden columns found: {hidden_cols}")
        
        # Read all cells including hidden ones
        print("\nReading all cells (including hidden)...")
        print("\nRow 1 (Header):")
        for col in range(1, min(ws.max_column + 1, 20)):  # Check up to column T
            cell = ws.cell(row=1, column=col)
            if cell.value:
                col_letter = openpyxl.utils.get_column_letter(col)
                print(f"  {col_letter}1: {cell.value}")
        
        # Check specific cells mentioned in reference number
        print("\nChecking key cells:")
        key_cells = [
            ("H1", 8, 1),   # H1D -> maybe H1?
            ("D1", 4, 1),   # Header row, Column D
            ("D3", 4, 3),   # D3N -> Row 3, Column D
            ("D17", 4, 17),
            ("D29", 4, 29),
            ("D38", 4, 38),
        ]
        
        for name, col, row in key_cells:
            cell = ws.cell(row=row, column=col)
            if cell.value:
                print(f"  {name}: {cell.value}")
            else:
                # Check if it's formatted as hidden (white text)
                print(f"  {name}: (empty)")
        
        # Check columns beyond E
        print("\nChecking columns F onwards in Row 1:")
        for col in range(6, min(ws.max_column + 1, 15)):  # F to N
            cell = ws.cell(row=1, column=col)
            col_letter = openpyxl.utils.get_column_letter(col)
            if cell.value:
                print(f"  {col_letter}1: {cell.value}")
        
        wb.close()
        
except ImportError:
    print("\n⚠ openpyxl not installed. Installing...")
    os.system("pip install openpyxl")
    print("Please run the script again after installation.")
except Exception as e:
    print(f"\n⚠ Could not read XLSX: {e}")
    print("Trying alternative method...")

# Try reading ODS if available
try:
    import ezodf
    if os.path.exists("spreadsheet_hidden_check.ods"):
        print("\nReading ODS file...")
        doc = ezodf.opendoc("spreadsheet_hidden_check.ods")
        sheet = doc.sheets[0]
        
        print(f"Sheet name: {sheet.name}")
        print(f"Rows: {sheet.nrows()}")
        print(f"Columns: {sheet.ncols()}")
        
        # Check Row 1
        print("\nRow 1 cells:")
        for col_idx in range(min(sheet.ncols(), 15)):
            cell = sheet[0, col_idx]
            if cell.value:
                col_letter = chr(65 + col_idx)  # A=65
                print(f"  {col_letter}1: {cell.value}")
        
except ImportError:
    print("\n⚠ ezodf not installed. Skipping ODS.")
except Exception as e:
    print(f"\n⚠ Could not read ODS: {e}")

print("\n" + "=" * 70)




