#!/usr/bin/env python3
"""
Comprehensive spreadsheet analysis for hidden cells, comments, and submission instructions
Check ALL sheets, ALL cells (including empty), comments, hidden rows/columns
"""

import sys
sys.stdout.reconfigure(encoding='utf-8')

import openpyxl
import re
import binascii
import base64
from collections import defaultdict

def read_spreadsheet(file_path):
    """Read spreadsheet using openpyxl"""
    try:
        wb = openpyxl.load_workbook(file_path, data_only=True, keep_links=True)
        return wb
    except Exception as e:
        print(f"Error loading spreadsheet: {e}")
        return None

def check_all_sheets(wb):
    """Check all sheets thoroughly"""
    results = []
    
    for sheet_name in wb.sheetnames:
        print(f"\n{'='*60}")
        print(f"Checking sheet: {sheet_name}")
        print(f"{'='*60}")
        
        sheet = wb[sheet_name]
        sheet_results = analyze_sheet(sheet, sheet_name)
        results.append(sheet_results)
    
    return results

def analyze_sheet(sheet, sheet_name):
    """Analyze a single sheet comprehensively"""
    results = {
        'sheet_name': sheet_name,
        'cells': [],
        'comments': [],
        'hidden_rows': [],
        'hidden_cols': [],
        'formulas': [],
        'hyperlinks': [],
        'named_ranges': [],
        'hex_strings': [],
        'base64_strings': [],
        'urls': [],
        'keywords': []
    }
    
    # Check for hidden rows/columns
    for row_idx in range(1, sheet.max_row + 1):
        if sheet.row_dimensions[row_idx].hidden:
            results['hidden_rows'].append(row_idx)
    
    for col_idx in range(1, sheet.max_column + 1):
        col_letter = openpyxl.utils.get_column_letter(col_idx)
        if col_letter in sheet.column_dimensions and sheet.column_dimensions[col_letter].hidden:
            results['hidden_cols'].append(col_letter)
    
    print(f"  Hidden rows: {results['hidden_rows'][:10]}...")  # First 10
    print(f"  Hidden columns: {results['hidden_cols'][:10]}...")  # First 10
    
    # Check ALL cells (including empty ones)
    print(f"  Checking all cells (max_row={sheet.max_row}, max_column={sheet.max_column})...")
    
    keyword_patterns = [
        'submit', 'submission', 'instruction', 'email', 'send', 'answer',
        'thedenisopen', 'den', 'open', 'password', 'code',
        'malalaman', 'ipapasa', 'instructions'
    ]
    
    for row in sheet.iter_rows():
        for cell in row:
            if cell.value is not None:
                cell_str = str(cell.value)
                
                # Check for keywords
                for keyword in keyword_patterns:
                    if keyword.lower() in cell_str.lower():
                        results['keywords'].append({
                            'cell': cell.coordinate,
                            'keyword': keyword,
                            'value': cell_str[:100]
                        })
                
                # Check for hex strings
                hex_matches = re.findall(r'\b[0-9a-fA-F]{8,}\b', cell_str)
                for hex_str in hex_matches[:5]:
                    try:
                        decoded = binascii.unhexlify(hex_str).decode('utf-8', errors='ignore')
                        if any(c.isprintable() for c in decoded):
                            results['hex_strings'].append({
                                'cell': cell.coordinate,
                                'hex': hex_str[:50],
                                'decoded': decoded[:100]
                            })
                    except:
                        pass
                
                # Check for base64
                b64_matches = re.findall(r'\b[A-Za-z0-9+/=]{10,}\b', cell_str)
                for b64_str in b64_matches[:5]:
                    try:
                        padding = (4 - len(b64_str) % 4) % 4
                        decoded = base64.b64decode(b64_str + '='*padding).decode('utf-8', errors='ignore')
                        if any(c.isprintable() for c in decoded):
                            results['base64_strings'].append({
                                'cell': cell.coordinate,
                                'base64': b64_str[:50],
                                'decoded': decoded[:100]
                            })
                    except:
                        pass
                
                # Check for URLs
                url_matches = re.findall(r'https?://[^\s]+|www\.[^\s]+|drive\.google\.com/[^\s]+|docs\.google\.com/[^\s]+', cell_str, re.IGNORECASE)
                for url in url_matches:
                    results['urls'].append({
                        'cell': cell.coordinate,
                        'url': url
                    })
                
                # Store cell value
                results['cells'].append({
                    'cell': cell.coordinate,
                    'value': cell_str[:200]
                })
            
            # Check for comments
            if cell.comment:
                comment_text = cell.comment.text
                results['comments'].append({
                    'cell': cell.coordinate,
                    'comment': comment_text[:200]
                })
            
            # Check for hyperlinks
            if cell.hyperlink:
                results['hyperlinks'].append({
                    'cell': cell.coordinate,
                    'hyperlink': str(cell.hyperlink.target)
                })
            
            # Check for formulas
            if cell.data_type == 'f':  # Formula
                results['formulas'].append({
                    'cell': cell.coordinate,
                    'formula': cell.value
                })
    
    # Check named ranges (will be checked later with wb reference)
    # Named ranges are accessed differently in openpyxl
    
    # Print summary
    print(f"  Cells with data: {len(results['cells'])}")
    print(f"  Comments: {len(results['comments'])}")
    print(f"  Hidden rows: {len(results['hidden_rows'])}")
    print(f"  Hidden columns: {len(results['hidden_cols'])}")
    print(f"  Hyperlinks: {len(results['hyperlinks'])}")
    print(f"  Formulas: {len(results['formulas'])}")
    print(f"  Keyword matches: {len(results['keywords'])}")
    print(f"  Hex strings found: {len(results['hex_strings'])}")
    print(f"  Base64 strings found: {len(results['base64_strings'])}")
    print(f"  URLs found: {len(results['urls'])}")
    
    return results

def main():
    spreadsheet_path = "DOWNLOADED_FILES/Northern Forest Disappearances - 2024.xlsx"
    
    print("Comprehensive Spreadsheet Analysis")
    print("="*60)
    
    wb = read_spreadsheet(spreadsheet_path)
    if not wb:
        print("Failed to load spreadsheet")
        return
    
    print(f"\nFound {len(wb.sheetnames)} sheets: {wb.sheetnames}")
    
    results = check_all_sheets(wb)
    
    # Write results
    output_file = "FINDINGS/SPREADSHEET_COMPREHENSIVE_ANALYSIS.txt"
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write("Comprehensive Spreadsheet Analysis\n")
        f.write("="*60 + "\n\n")
        
        for sheet_results in results:
            f.write(f"\n{'='*60}\n")
            f.write(f"Sheet: {sheet_results['sheet_name']}\n")
            f.write(f"{'='*60}\n\n")
            
            # Keywords
            if sheet_results['keywords']:
                f.write("=== KEYWORD MATCHES ===\n")
                for item in sheet_results['keywords']:
                    f.write(f"{item['cell']}: {item['keyword']} - {item['value']}\n")
                f.write("\n")
            
            # Comments
            if sheet_results['comments']:
                f.write("=== COMMENTS ===\n")
                for item in sheet_results['comments']:
                    f.write(f"{item['cell']}: {item['comment']}\n")
                f.write("\n")
            
            # Hex strings
            if sheet_results['hex_strings']:
                f.write("=== HEX STRINGS (decoded) ===\n")
                for item in sheet_results['hex_strings'][:20]:
                    f.write(f"{item['cell']}: {item['hex']}... -> {item['decoded']}\n")
                f.write("\n")
            
            # URLs
            if sheet_results['urls']:
                f.write("=== URLs ===\n")
                for item in sheet_results['urls']:
                    f.write(f"{item['cell']}: {item['url']}\n")
                f.write("\n")
            
            # Hidden rows/columns
            if sheet_results['hidden_rows'] or sheet_results['hidden_cols']:
                f.write("=== HIDDEN ROWS/COLUMNS ===\n")
                if sheet_results['hidden_rows']:
                    f.write(f"Hidden rows: {sheet_results['hidden_rows']}\n")
                if sheet_results['hidden_cols']:
                    f.write(f"Hidden columns: {sheet_results['hidden_cols']}\n")
                f.write("\n")
            
            # Hyperlinks
            if sheet_results['hyperlinks']:
                f.write("=== HYPERLINKS ===\n")
                for item in sheet_results['hyperlinks']:
                    f.write(f"{item['cell']}: {item['hyperlink']}\n")
                f.write("\n")
    
    print(f"\n✓ Analysis complete. Results saved to {output_file}")

if __name__ == "__main__":
    main()

