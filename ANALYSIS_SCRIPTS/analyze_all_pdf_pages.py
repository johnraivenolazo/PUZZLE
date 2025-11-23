#!/usr/bin/env python3
"""
Analyze all PDF pages for password clues
"""

import pdfplumber
import binascii

print("=" * 70)
print("ANALYZING ALL PDF PAGES FOR PASSWORD CLUES")
print("=" * 70)

pdf_path = "spreadsheet_hidden_check.pdf"

with pdfplumber.open(pdf_path) as pdf:
    print(f"Total pages: {len(pdf.pages)}\n")
    
    for page_num, page in enumerate(pdf.pages, 1):
        print("=" * 70)
        print(f"PAGE {page_num}")
        print("=" * 70)
        
        text = page.extract_text()
        print(f"\nText length: {len(text)}")
        print(f"First 300 chars:\n{text[:300]}\n")
        
        # Extract tables
        tables = page.extract_tables()
        if tables:
            print(f"Found {len(tables)} table(s)")
            for table_num, table in enumerate(tables, 1):
                print(f"\nTable {table_num}:")
                # Show first few rows
                for row_idx, row in enumerate(table[:5]):
                    print(f"  Row {row_idx}: {row}")
                
                # Check for hex strings in table
                print("\n  Checking for hex strings in table...")
                for row in table:
                    for cell in row:
                        if cell and isinstance(cell, str):
                            # Check if it looks like hex
                            cell_clean = cell.replace(" ", "").replace("\n", "")
                            if len(cell_clean) > 10 and all(c in "0123456789ABCDEFabcdef" for c in cell_clean):
                                try:
                                    decoded = binascii.unhexlify(cell_clean).decode('utf-8', errors='ignore')
                                    if decoded.isprintable() and len(decoded) > 5:
                                        print(f"    Found hex: {cell_clean[:30]}...")
                                        print(f"    Decoded: {decoded}")
                                except:
                                    pass

print("\n" + "=" * 70)
print("SUMMARY OF FINDINGS")
print("=" * 70)
print("""
Key clues found:
1. Page 3: "WHERE THE ROAD LEADS"
2. Page 3: "do you know which road leads" (from hex)
3. Page 3: "what's incomprehensible?" (from hex)
4. Page 3: "H1D1D9D2F3D" pattern
5. Page 3: "THEROADTHEROAD..." (repeated)

Possible password interpretations:
- The password might be related to "the road" or "where the road leads"
- "H1D1D9D2F3D" might be a cipher or code
- The question "what's incomprehensible?" might be asking what we can't understand
""")

print("=" * 70)




