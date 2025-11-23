#!/usr/bin/env python3
"""
Extract text from BRN_OBS47_Journal_Kessler.docx
This is the document from the Google Docs link!
"""

import os
import sys

docx_path = "BRN_OBS47_Journal_Kessler.docx"

print("=" * 70)
print("EXTRACTING TEXT FROM BRN_OBS47_Journal_Kessler.docx")
print("=" * 70)

try:
    # Try using python-docx
    from docx import Document
    
    doc = Document(docx_path)
    
    print(f"\nDocument has {len(doc.paragraphs)} paragraphs")
    
    print("\n" + "=" * 70)
    print("FULL DOCUMENT CONTENT:")
    print("=" * 70)
    
    full_text = []
    for i, para in enumerate(doc.paragraphs):
        text = para.text.strip()
        if text:
            full_text.append(text)
            print(text)
    
    # Also check tables
    if doc.tables:
        print("\n" + "=" * 70)
        print("TABLES FOUND:")
        print("=" * 70)
        for table_idx, table in enumerate(doc.tables):
            print(f"\nTable {table_idx + 1}:")
            for row in table.rows:
                row_data = [cell.text.strip() for cell in row.cells]
                print(f"  {' | '.join(row_data)}")
    
    # Save to text file
    output_path = "BRN_OBS47_Journal_Kessler_EXTRACTED.txt"
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(full_text))
    
    print("\n" + "=" * 70)
    print(f"✓ Text extracted and saved to: {output_path}")
    print("=" * 70)
    
    # Look for important clues
    print("\n" + "=" * 70)
    print("SEARCHING FOR KEYWORDS:")
    print("=" * 70)
    
    keywords = ['submit', 'password', 'link', 'url', 'http', 'form', 'reference', 'code', 'clue', 'instruction']
    full_text_lower = '\n'.join(full_text).lower()
    
    for keyword in keywords:
        if keyword in full_text_lower:
            print(f"\n⚠️  Found '{keyword}' in document!")
            # Find context
            lines_with_keyword = [line for line in full_text if keyword.lower() in line.lower()]
            for line in lines_with_keyword[:3]:  # Show first 3 matches
                print(f"  {line[:150]}...")
    
except ImportError:
    print("\n⚠️  python-docx not installed. Installing...")
    print("Please run: pip install python-docx")
    print("\nTrying alternative method...")
    
    # Try using zipfile (DOCX is a ZIP file)
    import zipfile
    import xml.etree.ElementTree as ET
    
    try:
        with zipfile.ZipFile(docx_path, 'r') as docx_zip:
            # Read main document
            xml_content = docx_zip.read('word/document.xml')
            root = ET.fromstring(xml_content)
            
            # Extract text from XML
            text_elements = []
            for elem in root.iter():
                if elem.text:
                    text_elements.append(elem.text)
            
            full_text = ' '.join(text_elements)
            
            print("\n" + "=" * 70)
            print("EXTRACTED TEXT (using ZIP method):")
            print("=" * 70)
            print(full_text[:2000])  # First 2000 chars
            
            if len(full_text) > 2000:
                print(f"\n... (total {len(full_text)} characters)")
            
            # Save to file
            output_path = "BRN_OBS47_Journal_Kessler_EXTRACTED.txt"
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write(full_text)
            
            print(f"\n✓ Text saved to: {output_path}")
            
    except Exception as e:
        print(f"\n✗ Error: {e}")
        print("\nPlease install python-docx: pip install python-docx")

print("\n" + "=" * 70)




