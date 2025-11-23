#!/usr/bin/env python3
"""
Check PDF for [REDACTED] text and other hidden clues
Maybe the REDACTED text is visible in PDF but not in extracted text
"""

import pdfplumber
import re
import os

pdf_path = "BRN_OBS47_Journal_Kessler.pdf"

print("=" * 70)
print("CHECKING PDF FOR [REDACTED] TEXT AND HIDDEN CLUES")
print("=" * 70)

if not os.path.exists(pdf_path):
    print(f"\n❌ PDF not found: {pdf_path}")
    exit(1)

try:
    with pdfplumber.open(pdf_path) as pdf:
        print(f"\nTotal pages: {len(pdf.pages)}")
        
        # Search all pages for REDACTED section
        print("\n" + "=" * 70)
        print("SEARCHING FOR [REDACTED] SECTION IN PDF")
        print("=" * 70)
        
        for page_num, page in enumerate(pdf.pages):
            text = page.extract_text()
            if text:
                # Check for REDACTED
                if 'REDACTED' in text or 'redacted' in text.lower():
                    print(f"\n⚠️  Found REDACTED on page {page_num + 1}")
                    
                    # Get context around REDACTED
                    redacted_match = re.search(r'(.{0,200})(\[?REDACTED\]?).{0,200}', text, re.IGNORECASE | re.DOTALL)
                    if redacted_match:
                        context = redacted_match.group(0)
                        print(f"\nContext:")
                        print(f"{context}")
                        
                        # Check if there's actual text where REDACTED is
                        # Maybe it's not actually redacted in PDF?
                        if '[REDACTED]' not in context:
                            print(f"\n⚠️  REDACTED text might be visible!")
                            print(f"Full text around it: {context}")
                
                # Check for any hidden text or annotations
                if hasattr(page, 'annots') and page.annots:
                    print(f"\n⚠️  Page {page_num + 1} has annotations:")
                    for annot in page.annots:
                        print(f"  {annot}")
                
                # Check for links
                if hasattr(page, 'hyperlinks') and page.hyperlinks:
                    print(f"\n⚠️  Page {page_num + 1} has hyperlinks:")
                    for link in page.hyperlinks:
                        print(f"  {link}")
        
        # Check page 4 specifically (where REDACTED should be based on Day 84)
        print("\n" + "=" * 70)
        print("CHECKING PAGE 4 (Day 84 - REDACTED section)")
        print("=" * 70)
        
        if len(pdf.pages) >= 4:
            page4 = pdf.pages[3]  # 0-indexed
            text4 = page4.extract_text()
            
            if text4:
                print(f"\nPage 4 text length: {len(text4)} characters")
                
                # Search for Day 84
                day84_match = re.search(r'Day 84.*?(there.*?hidden.*?split.*?words.*?REDACTED.*?Day 88)', text4, re.DOTALL | re.IGNORECASE)
                if day84_match:
                    section = day84_match.group(1)
                    print(f"\n⚠️  Day 84 section found:")
                    print(f"{section[:500]}...")
                    
                    # Check if REDACTED is actually visible text
                    if '[REDACTED]' in section:
                        # Try to extract what's between the parentheses
                        paren_match = re.search(r'\(.*?REDACTED.*?\)', section, re.DOTALL | re.IGNORECASE)
                        if paren_match:
                            redacted_content = paren_match.group(0)
                            print(f"\n⚠️  REDACTED in parentheses:")
                            print(f"{redacted_content}")
                            
                            # Maybe the actual text is there?
                            # Remove [REDACTED] and see what's left
                            cleaned = redacted_content.replace('[REDACTED]', '').replace('REDACTED', '')
                            cleaned = re.sub(r'[^\w\s]', ' ', cleaned)
                            cleaned = ' '.join(cleaned.split())
                            if cleaned and len(cleaned) > 3:
                                print(f"\n⚠️  Cleaned text: {cleaned}")
                                
                                # Try as password
                                import zipfile
                                zip_path = "F89E9HWEFLKJ32.zip"
                                if os.path.exists(zip_path):
                                    try:
                                        with zipfile.ZipFile(zip_path, 'r') as zf:
                                            zf.extractall("test_extract", pwd=cleaned.encode('utf-8'))
                                            print(f"  ✅✅✅ PASSWORD FOUND: {cleaned} ✅✅✅")
                                    except:
                                        pass

except Exception as e:
    print(f"\nError reading PDF: {e}")
    import traceback
    traceback.print_exc()

print("\n" + "=" * 70)
print("NEXT STEPS IF NOTHING FOUND")
print("=" * 70)
print("""
1. Check Google Docs document for:
   - Comments (View → Show comments)
   - Suggestions mode
   - Hidden text (Format → Text → Hidden)
   - Links in the document

2. Check Google Drive folder:
   - Folder description
   - Other files in the folder
   - Comments on files

3. The password for F89E9HWEFLKJ32.zip might be:
   - Very simple: watts, 1987, bearden
   - In another file in the folder
   - Given separately by professor

4. The [REDACTED] text might need to be extracted differently
""")

print("=" * 70)

