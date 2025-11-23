#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Try to find hidden cells/data in spreadsheet using alternative methods
"""

import openpyxl
from openpyxl.utils import get_column_letter
import re

spreadsheet_file = "Northern Forest Disappearances - 2024.xlsx"

print("=" * 80)
print("CHECKING SPREADSHEET FOR HIDDEN DATA - ALTERNATIVE METHODS")
print("=" * 80)

# Method 1: Check for hidden columns/rows in Excel file
print("\n1. CHECKING FOR HIDDEN COLUMNS/ROWS IN EXCEL FILE:")
print("-" * 80)

try:
    wb = openpyxl.load_workbook(spreadsheet_file, data_only=True)
    
    print(f"\nSheets found: {wb.sheetnames}\n")
    
    for sheet_name in wb.sheetnames:
        sheet = wb[sheet_name]
        print(f"Sheet: {sheet_name}")
        print(f"  Max row: {sheet.max_row}")
        print(f"  Max column: {sheet.max_column}")
        print(f"  Max column letter: {get_column_letter(sheet.max_column)}")
        
        # Check for hidden columns
        hidden_cols = []
        for col in range(1, sheet.max_column + 1):
            col_letter = get_column_letter(col)
            col_dimension = sheet.column_dimensions[col_letter]
            if col_dimension.hidden:
                hidden_cols.append(col_letter)
                print(f"  ⚠️ Hidden column found: {col_letter}")
        
        # Check for hidden rows
        hidden_rows = []
        for row in range(1, sheet.max_row + 1):
            row_dimension = sheet.row_dimensions[row]
            if row_dimension.hidden:
                hidden_rows.append(row)
                print(f"  ⚠️ Hidden row found: Row {row}")
        
        # Check ALL cells (even if hidden - we can still read them)
        print(f"\n  Checking ALL cells (including potentially hidden ones)...")
        
        all_values = []
        for row in range(1, min(sheet.max_row + 1, 1000)):  # Limit to first 1000 rows
            for col in range(1, min(sheet.max_column + 1, 100)):  # Limit to first 100 cols
                cell = sheet.cell(row=row, column=col)
                value = cell.value
                
                # Skip empty cells
                if value is None or value == "":
                    continue
                
                value_str = str(value).strip()
                
                # Look for potential passwords
                if len(value_str) > 3 and len(value_str) < 50:
                    # Check if it looks like a password
                    if any(keyword in value_str.lower() for keyword in ['pass', 'key', 'code', 'open', 'den', 'zip', 'pdf']):
                        all_values.append((row, col, value_str))
                        print(f"    Row {row}, Col {get_column_letter(col)}: {value_str[:100]}")
                
                # Check for hidden text (white text on white background)
                if cell.fill and cell.fill.fgColor and cell.fill.fgColor.rgb:
                    fill_color = cell.fill.fgColor.rgb
                    if fill_color and fill_color == 'FFFFFFFF':  # White fill
                        print(f"    ⚠️ Row {row}, Col {get_column_letter(col)}: WHITE FILL (might be hidden text)")
                
                # Check for very small font
                if cell.font and cell.font.size:
                    if cell.font.size < 8:  # Very small font
                        print(f"    ⚠️ Row {row}, Col {get_column_letter(col)}: SMALL FONT ({cell.font.size}pt): {value_str[:100]}")
        
        # Check beyond max_row/max_column (sometimes data is there)
        print(f"\n  Checking beyond max_row/max_column...")
        # Try to read a bit beyond
        for row in range(sheet.max_row + 1, sheet.max_row + 20):
            for col in range(1, min(sheet.max_column + 1, 50)):
                cell = sheet.cell(row=row, column=col)
                if cell.value:
                    value_str = str(cell.value).strip()
                    if value_str:
                        print(f"    Beyond max - Row {row}, Col {get_column_letter(col)}: {value_str[:100]}")
        
        # Check comments
        print(f"\n  Checking cell comments...")
        for row in range(1, min(sheet.max_row + 1, 1000)):
            for col in range(1, min(sheet.max_column + 1, 50)):
                cell = sheet.cell(row=row, column=col)
                if cell.comment:
                    comment_text = cell.comment.text
                    print(f"    Row {row}, Col {get_column_letter(col)} COMMENT: {comment_text[:200]}")
                    # Check if comment contains password-like text
                    if any(keyword in comment_text.lower() for keyword in ['pass', 'key', 'code', 'open', 'den', 'zip', 'pdf', 'f89', 'hwef']):
                        print(f"      ⚠️ POTENTIAL PASSWORD IN COMMENT: {comment_text}")
        
        print()

except Exception as e:
    print(f"Error reading Excel file: {e}")
    import traceback
    traceback.print_exc()

# Method 2: Check for formulas that might contain hidden data
print("\n2. CHECKING FORMULAS (MIGHT CONTAIN HIDDEN DATA):")
print("-" * 80)

try:
    wb = openpyxl.load_workbook(spreadsheet_file, data_only=False)  # Load with formulas
    
    for sheet_name in wb.sheetnames:
        sheet = wb[sheet_name]
        print(f"\nSheet: {sheet_name}")
        
        formula_count = 0
        for row in range(1, min(sheet.max_row + 1, 1000)):
            for col in range(1, min(sheet.max_column + 1, 50)):
                cell = sheet.cell(row=row, column=col)
                if cell.value and str(cell.value).startswith('='):
                    formula = str(cell.value)
                    formula_count += 1
                    # Look for interesting formulas
                    if any(keyword in formula.lower() for keyword in ['char', 'code', 'mid', 'left', 'right', 'concat']):
                        print(f"  Row {row}, Col {get_column_letter(col)} FORMULA: {formula[:200]}")
                        # Try to evaluate result
                        try:
                            result = cell.value  # Get calculated value
                            if result and str(result).strip():
                                print(f"    Result: {result}")
                        except:
                            pass
        
        if formula_count > 0:
            print(f"  Total formulas: {formula_count}")
        else:
            print(f"  No formulas found")

except Exception as e:
    print(f"Error checking formulas: {e}")

# Method 3: Try to export as CSV and check
print("\n3. CHECKING CSV EXPORT (SOMETIMES REVEALS HIDDEN DATA):")
print("-" * 80)
print("  Note: CSV exports might include hidden cells")
print("  Check the downloaded .csv files if available")

# Method 4: Check for names/ranges (might contain hidden data)
print("\n4. CHECKING NAMED RANGES (MIGHT CONTAIN HIDDEN DATA):")
print("-" * 80)

try:
    wb = openpyxl.load_workbook(spreadsheet_file)
    if wb.defined_names:
        print(f"  Named ranges found: {len(wb.defined_names.definedName)}")
        for name in wb.defined_names.definedName:
            print(f"    Name: {name.name} = {name.value}")
    else:
        print("  No named ranges found")

except Exception as e:
    print(f"Error checking named ranges: {e}")

print("\n" + "=" * 80)
print("ALTERNATIVE METHODS SUMMARY")
print("=" * 80)
print("\n💡 OTHER WAYS TO ACCESS HIDDEN CELLS:")
print("1. ✅ Check Excel file directly (this script)")
print("2. Try Google Sheets API (if you have access)")
print("3. Check published/public view link (if available)")
print("4. Try 'Download as CSV' - sometimes includes hidden cells")
print("5. Try 'Download as TSV' - might reveal more")
print("6. Check HTML source of published sheet")
print("7. Try different export formats (ODS, XLSX)")
print("8. Use browser developer tools on the sheet page")
print("\n⚠️ Note: If owner restricted access, you might not be able to see hidden cells")
print("   But sometimes hidden cells are still exported in file downloads!")
print("=" * 80)

