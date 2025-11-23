#!/usr/bin/env python3
"""
Deep XLSX/CSV Analysis Tool
Extracts all hidden data: formulas, comments, hyperlinks, hidden sheets, etc.
"""
import openpyxl
from openpyxl.utils import get_column_letter
import csv
import sys

def analyze_xlsx(filename):
    print(f"=== Analyzing {filename} ===")
    wb = openpyxl.load_workbook(filename, data_only=False)
    
    print(f"\nSheets: {wb.sheetnames}")
    
    for sheet_name in wb.sheetnames:
        print(f"\n{'='*60}")
        print(f"Sheet: {sheet_name}")
        print(f"{'='*60}")
        sheet = wb[sheet_name]
        
        # Check hidden
        if sheet.sheet_state == 'hidden':
            print("⚠️  SHEET IS HIDDEN!")
        
        # All cells
        for row in sheet.iter_rows():
            for cell in row:
                if cell.value is not None:
                    cell_ref = f"{get_column_letter(cell.column)}{cell.row}"
                    value = str(cell.value)
                    
                    # Check for keywords
                    keywords = ['ROAD', 'PASSWORD', 'PASS', 'KEY', 'DEN', 'OPEN', 'BEAR', 'INCIDENT']
                    if any(kw in value.upper() for kw in keywords):
                        print(f"\n📍 {cell_ref}: {value}")
                        
                        # Formula
                        if cell.data_type == 'f':
                            print(f"   Formula: {cell.value}")
                        
                        # Comment
                        if cell.comment:
                            print(f"   Comment: {cell.comment.text}")
                        
                        # Hyperlink
                        if cell.hyperlink:
                            print(f"   Hyperlink: {cell.hyperlink.target}")
                        
                        # Style (might indicate hidden)
                        if cell.font and cell.font.color:
                            if cell.font.color.rgb and cell.font.color.rgb == 'FFFFFFFF':
                                print(f"   ⚠️  WHITE TEXT (possibly hidden)")

if __name__ == '__main__':
    analyze_xlsx('DOWNLOADED_FILES/Northern Forest Disappearances - 2024.xlsx')
