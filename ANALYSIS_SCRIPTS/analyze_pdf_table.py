#!/usr/bin/env python3
"""
ANALYZE PDF TABLE AT THE END - This might contain submission instructions!
The PDF shows a table with many columns - maybe instructions are hidden there?
"""

import PyPDF2
import pdfplumber
import os
import re

pdf_path = "BRN_OBS47_Journal_Kessler.pdf"

print("=" * 70)
print("ANALYZING PDF TABLE FOR HIDDEN INSTRUCTIONS")
print("=" * 70)

# Method 1: Using pdfplumber (better for tables)
try:
    print("\nUsing pdfplumber to extract tables...")
    with pdfplumber.open(pdf_path) as pdf:
        print(f"Total pages: {len(pdf.pages)}")
        
        for page_num, page in enumerate(pdf.pages):
            print(f"\n{'='*70}")
            print(f"PAGE {page_num + 1}")
            print('='*70)
            
            # Extract text
            text = page.extract_text()
            if text:
                print(f"\nText length: {len(text)}")
                # Check for submission keywords
                if any(keyword in text.lower() for keyword in ['submit', 'send', 'form', 'email', 'link', 'instruction', 'how', 'where', 'ipapasa']):
                    print(f"\n⚠️  SUBMISSION KEYWORDS FOUND ON PAGE {page_num + 1}:")
                    # Extract sentences with keywords
                    sentences = re.split(r'[.!?]\s+', text)
                    for sentence in sentences:
                        if any(keyword in sentence.lower() for keyword in ['submit', 'send', 'form', 'email', 'link', 'instruction', 'how', 'where']):
                            print(f"  {sentence[:200]}...")
            
            # Extract tables
            tables = page.extract_tables()
            if tables:
                print(f"\n⚠️  TABLES FOUND ON PAGE {page_num + 1}: {len(tables)} table(s)")
                for table_idx, table in enumerate(tables):
                    print(f"\n  Table {table_idx + 1}:")
                    print(f"  Rows: {len(table)}, Columns: {len(table[0]) if table else 0}")
                    
                    # Print table content
                    for row_idx, row in enumerate(table):
                        if row:
                            # Check if row has any non-empty cells
                            non_empty = [str(cell) if cell else '' for cell in row]
                            if any(cell.strip() for cell in non_empty):
                                print(f"    Row {row_idx}: {non_empty}")
                                
                                # Check for URLs or submission keywords in cells
                                for cell_idx, cell in enumerate(row):
                                    if cell:
                                        cell_str = str(cell)
                                        if 'http' in cell_str.lower() or 'form' in cell_str.lower():
                                            print(f"      ⚠️  Cell [{row_idx}][{cell_idx}]: {cell_str}")
                                        if any(keyword in cell_str.lower() for keyword in ['submit', 'send', 'email', 'instruction']):
                                            print(f"      ⚠️  SUBMISSION KEYWORD in Cell [{row_idx}][{cell_idx}]: {cell_str}")
                    
                    # Try to extract pattern from table
                    # Maybe read columns vertically?
                    if len(table) > 0 and len(table[0]) > 0:
                        print(f"\n  Reading columns vertically:")
                        for col_idx in range(min(len(table[0]), 20)):  # First 20 columns
                            col_data = []
                            for row in table:
                                if col_idx < len(row) and row[col_idx]:
                                    col_data.append(str(row[col_idx]).strip())
                            if col_data:
                                combined_col = ''.join(col_data)
                                if len(combined_col) > 5:
                                    print(f"    Col {col_idx}: {combined_col[:100]}...")
                                    
                                    # Check if it forms a URL or instruction
                                    if 'http' in combined_col.lower():
                                        urls = re.findall(r'https?://[^\s<>"{}|\\^`\[\]]+', combined_col)
                                        if urls:
                                            print(f"      ⚠️  URL FOUND IN COLUMN {col_idx}: {urls[0]}")
                                    
                                    if any(keyword in combined_col.lower() for keyword in ['submit', 'send', 'form', 'email']):
                                        print(f"      ⚠️  SUBMISSION KEYWORD IN COLUMN {col_idx}!")
            
            # Check for images/embedded objects
            if page.images:
                print(f"\n⚠️  IMAGES FOUND ON PAGE {page_num + 1}: {len(page.images)}")
                for img_idx, img in enumerate(page.images):
                    print(f"  Image {img_idx + 1}: {img}")
            
            # Check for annotations/links
            if hasattr(page, 'annots') and page.annots:
                print(f"\n⚠️  ANNOTATIONS/LINKS FOUND ON PAGE {page_num + 1}")
                for annot in page.annots:
                    print(f"  {annot}")

except ImportError:
    print("pdfplumber not installed. Trying PyPDF2...")
    try:
        with open(pdf_path, 'rb') as file:
            reader = PyPDF2.PdfReader(file)
            print(f"Total pages: {len(reader.pages)}")
            
            for page_num, page in enumerate(reader.pages):
                text = page.extract_text()
                if text:
                    print(f"\nPage {page_num + 1} text length: {len(text)}")
                    # Check for submission keywords
                    if any(keyword in text.lower() for keyword in ['submit', 'send', 'form', 'email', 'link']):
                        print(f"\n⚠️  SUBMISSION KEYWORDS FOUND!")
                        print(text[:500])
    except Exception as e:
        print(f"Error: {e}")

# Check if table cells form a pattern when read diagonally or in specific order
print("\n" + "=" * 70)
print("CHECKING TABLE FOR PATTERNS")
print("=" * 70)

print("""
The PDF shows a table with many columns at the end.
Maybe the instructions are:
1. Read columns vertically to form text
2. Read diagonally
3. Extract specific cells based on a pattern
4. The table cells contain hidden text/links

Let's extract the table and analyze it!
""")

print("=" * 70)




