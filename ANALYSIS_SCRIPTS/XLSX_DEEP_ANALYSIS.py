#!/usr/bin/env python3
"""
Deep XLSX Analysis - Extract all hidden data
"""
import zipfile
import xml.etree.ElementTree as ET
import re

def analyze_xlsx(filename):
    print(f"=== Deep Analysis of {filename} ===\n")
    
    with zipfile.ZipFile(filename, 'r') as z:
        # List all files
        print("Files in XLSX:")
        for name in z.namelist():
            print(f"  - {name}")
        
        # Analyze sharedStrings.xml
        print("\n=== Shared Strings (all text content) ===")
        try:
            shared_strings = z.read('xl/sharedStrings.xml').decode('utf-8', errors='ignore')
            root = ET.fromstring(shared_strings)
            ns = {'main': 'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
            
            for idx, si in enumerate(root.findall('.//main:si', ns)):
                t_elem = si.find('.//main:t', ns)
                if t_elem is not None and t_elem.text:
                    text = t_elem.text
                    # Check for keywords
                    if any(kw in text.upper() for kw in ['ROAD', 'PASSWORD', 'PASS', 'KEY', 'DEN', 'OPEN', 'BEAR', 'INCIDENT', 'HIDDEN']):
                        print(f"  [{idx}]: {text}")
        except Exception as e:
            print(f"Error: {e}")
        
        # Analyze each worksheet
        print("\n=== Worksheets Analysis ===")
        for sheet_file in z.namelist():
            if 'xl/worksheets/sheet' in sheet_file and sheet_file.endswith('.xml'):
                print(f"\n--- {sheet_file} ---")
                try:
                    sheet_xml = z.read(sheet_file).decode('utf-8', errors='ignore')
                    # Look for formulas, comments, hyperlinks
                    if 'formula' in sheet_xml.lower() or 'comment' in sheet_xml.lower() or 'hyperlink' in sheet_xml.lower():
                        print("  Contains formulas/comments/hyperlinks")
                    # Extract cell values with keywords
                    matches = re.findall(r'<c[^>]*><v>([^<]*)</v></c>', sheet_xml)
                    for match in matches:
                        if any(kw in match.upper() for kw in ['ROAD', 'PASSWORD', 'PASS', 'KEY']):
                            print(f"  Found: {match}")
                except Exception as e:
                    print(f"  Error: {e}")

if __name__ == '__main__':
    analyze_xlsx('DOWNLOADED_FILES/Northern Forest Disappearances - 2024.xlsx')
