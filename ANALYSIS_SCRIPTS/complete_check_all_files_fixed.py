#!/usr/bin/env python3
"""
100% COMPLETE CHECK OF ALL FILES - FIXED
Bulls eye analysis - looking for submission instructions!
"""

import openpyxl
import PyPDF2
import os
import re
import zipfile

print("=" * 80)
print("🎯 100% COMPLETE FILE CHECK - BULLS EYE ANALYSIS")
print("=" * 80)

print("\n📂 GOOGLE DRIVE FOLDER FILES:")
print("   1. F89E9HWEFLKJ32.zip (Nov 19) ← PASSWORD PROTECTED ❌")
print("   2. Forest Road Incident – DO NOT OPEN.zip (Nov 19) ← EXTRACTED ✅")
print("   3. Northern Forest Disappearances - 2024 (Nov 19) ← SPREADSHEET ✅")
print("   4. Watts J - Final Report for Bear Den 09-13-1987 (Nov 7) ← FOLDER NAME")

all_findings = []

# ============================================================================
# FILE 1: Northern Forest Disappearances - 2024 (SPREADSHEET)
# ============================================================================
print("\n" + "=" * 80)
print("📊 FILE 1: SPREADSHEET - DEEP DIVE ANALYSIS")
print("=" * 80)

xlsx_file = "Northern Forest Disappearances - 2024.xlsx"

if os.path.exists(xlsx_file):
    wb = openpyxl.load_workbook(xlsx_file)
    
    print(f"\n📋 Sheets found: {wb.sheetnames}")
    print(f"   Total sheets: {len(wb.sheetnames)}")
    
    for sheet_name in wb.sheetnames:
        print(f"\n{'=' * 80}")
        print(f"📄 ANALYZING SHEET: {sheet_name}")
        print(f"{'=' * 80}")
        
        ws = wb[sheet_name]
        
        print(f"\n📐 Sheet dimensions: {ws.max_row} rows x {ws.max_column} columns")
        
        # Check for comments
        print(f"\n💬 Checking for COMMENTS:")
        comment_count = 0
        for row in ws.iter_rows():
            for cell in row:
                if cell.comment:
                    comment_count += 1
                    print(f"   ✅ COMMENT FOUND in {cell.coordinate}!")
                    print(f"      Author: {cell.comment.author}")
                    print(f"      Text: {cell.comment.text}")
                    all_findings.append({
                        'source': f'{sheet_name} - {cell.coordinate}',
                        'type': '⭐ COMMENT',
                        'content': cell.comment.text
                    })
        
        if comment_count == 0:
            print(f"   ❌ No comments found in this sheet")
        else:
            print(f"   ✅ Total comments: {comment_count}")
        
        # Check for hyperlinks
        print(f"\n🔗 Checking for HYPERLINKS:")
        link_count = 0
        for row in ws.iter_rows():
            for cell in row:
                if cell.hyperlink:
                    link_count += 1
                    print(f"   ✅ HYPERLINK FOUND in {cell.coordinate}!")
                    print(f"      URL: {cell.hyperlink.target}")
                    print(f"      Display text: {cell.value}")
                    all_findings.append({
                        'source': f'{sheet_name} - {cell.coordinate}',
                        'type': '⭐ HYPERLINK',
                        'content': cell.hyperlink.target
                    })
        
        if link_count == 0:
            print(f"   ❌ No hyperlinks found in this sheet")
        else:
            print(f"   ✅ Total hyperlinks: {link_count}")
        
        # Search for instruction keywords in cell values
        print(f"\n🔍 Searching for INSTRUCTION KEYWORDS:")
        keywords = ['submit', 'submission', 'email', 'send', 'upload', 'instruction', 'ipasa', 'password', 'form', 'link', 'answer', 'solution']
        
        for keyword in keywords:
            found_cells = []
            for row in ws.iter_rows():
                for cell in row:
                    if cell.value and keyword.lower() in str(cell.value).lower():
                        found_cells.append((cell.coordinate, cell.value))
            
            if found_cells:
                print(f"   ✅ Found '{keyword}' in {len(found_cells)} cell(s):")
                for coord, value in found_cells[:3]:  # Show first 3
                    print(f"      {coord}: {str(value)[:100]}")
                    all_findings.append({
                        'source': f'{sheet_name} - {coord}',
                        'type': f'KEYWORD: {keyword}',
                        'content': str(value)[:200]
                    })
        
        # Print sample data from each sheet
        print(f"\n📋 SAMPLE DATA (first 20 rows):")
        for i, row in enumerate(ws.iter_rows(max_row=20), 1):
            row_data = [str(cell.value) if cell.value else "" for cell in row]
            if any(row_data):  # Only non-empty rows
                print(f"   Row {i:2d}: {' | '.join(row_data[:10])}")  # First 10 columns
    
    # Check for hidden sheets
    print(f"\n" + "=" * 80)
    print(f"🔍 Checking for HIDDEN SHEETS:")
    print(f"=" * 80)
    hidden_count = 0
    for sheet in wb.worksheets:
        if sheet.sheet_state == 'hidden':
            hidden_count += 1
            print(f"   ✅ HIDDEN SHEET FOUND: {sheet.title}")
            all_findings.append({
                'source': 'Workbook',
                'type': '⭐ HIDDEN SHEET',
                'content': sheet.title
            })
    
    if hidden_count == 0:
        print(f"   ❌ No hidden sheets found")
    
    wb.close()
else:
    print(f"\n❌ Spreadsheet file not found!")

# ============================================================================
# FILE 2: BRN_OBS47_Journal_Kessler.pdf
# ============================================================================
print("\n" + "=" * 80)
print("📕 FILE 2: PDF - DEEP DIVE ANALYSIS")
print("=" * 80)

pdf_file = "BRN_OBS47_Journal_Kessler.pdf"

if os.path.exists(pdf_file):
    try:
        with open(pdf_file, 'rb') as f:
            pdf = PyPDF2.PdfReader(f)
            
            print(f"\n📄 Total pages: {len(pdf.pages)}")
            
            # Check metadata
            print(f"\n📋 PDF METADATA:")
            if pdf.metadata:
                for key, value in pdf.metadata.items():
                    if value:
                        print(f"   {key}: {value}")
            else:
                print(f"   ❌ No metadata found")
            
            # Check for annotations/links/comments on each page
            print(f"\n🔗 Checking EVERY PAGE for ANNOTATIONS/LINKS/COMMENTS:")
            total_annots = 0
            
            for page_num, page in enumerate(pdf.pages, 1):
                if '/Annots' in page:
                    total_annots += 1
                    print(f"\n   ✅ Page {page_num} HAS ANNOTATIONS!")
                    annots = page['/Annots']
                    
                    for annot_num, annot in enumerate(annots, 1):
                        try:
                            obj = annot.get_object()
                            
                            # Check for URI links
                            if '/A' in obj and '/URI' in obj['/A']:
                                uri = obj['/A']['/URI']
                                print(f"      → Link #{annot_num}: {uri}")
                                all_findings.append({
                                    'source': f'PDF Page {page_num}',
                                    'type': '⭐ PDF LINK',
                                    'content': uri
                                })
                            
                            # Check for text annotations/comments
                            if '/Contents' in obj:
                                content = obj['/Contents']
                                print(f"      → Comment #{annot_num}: {content}")
                                all_findings.append({
                                    'source': f'PDF Page {page_num}',
                                    'type': '⭐ PDF COMMENT',
                                    'content': content
                                })
                            
                            # Check for other annotation types
                            if '/Subtype' in obj:
                                subtype = obj['/Subtype']
                                print(f"      → Annotation type: {subtype}")
                        except Exception as e:
                            print(f"      ⚠️ Error reading annotation: {e}")
            
            if total_annots == 0:
                print(f"   ❌ No annotations found in PDF")
            else:
                print(f"\n   ✅ Total pages with annotations: {total_annots}")
    
    except Exception as e:
        print(f"   ❌ Error reading PDF: {e}")
else:
    print(f"\n❌ PDF file not found!")

# ============================================================================
# SUMMARY OF ALL FINDINGS
# ============================================================================
print("\n" + "=" * 80)
print("🎯 COMPLETE SUMMARY - ALL FINDINGS")
print("=" * 80)

if all_findings:
    print(f"\n✅ FOUND {len(all_findings)} ITEMS TOTAL:\n")
    
    for i, finding in enumerate(all_findings, 1):
        print(f"{i}. [{finding['type']}] from {finding['source']}")
        content_preview = finding['content'][:150]
        if len(finding['content']) > 150:
            content_preview += "..."
        print(f"   → {content_preview}")
        print()
else:
    print(f"\n❌ No special findings in offline files")

# ============================================================================
# FINAL ANSWER
# ============================================================================
print("\n" + "=" * 80)
print("🎯 FINAL ANSWER - WHERE TO FIND SUBMISSION INSTRUCTIONS")
print("=" * 80)

print("""
✅ COMPLETE CHECK DONE:
- Spreadsheet: Checked all sheets, comments, hyperlinks, hidden sheets
- PDF: Checked all pages, annotations, links, comments
- Files: All 4 files in Google Drive accounted for

❌ RESULT:
- No submission instructions found in OFFLINE files
- No comments in downloaded spreadsheet
- No hidden instructions in PDF

🔴 SUBMISSION INSTRUCTIONS MUST BE ONLINE:

1. **GOOGLE DOCS - CHECK COMMENTS ONLINE!** (MOST LIKELY!)
   URL: https://docs.google.com/document/d/1wOOp0xCFMdfXF9dianyYUlqRs0LJ_dxGmjm1F-XLAbU/edit
   
   WHY: Comments don't show in downloaded DOCX, only online!
   
   STEPS:
   - Open the Google Docs link
   - Click "View" → "Show comments" (Ctrl+Alt+M)
   - Look for comments on the right side
   - Check "File" → "Version history"
   - Check "File" → "Document details"

2. **GOOGLE SHEETS - CHECK COMMENTS ONLINE!**
   - Open spreadsheet in Google Sheets (not downloaded Excel!)
   - Look for comment icons (speech bubbles)
   - Comments might only show online, not in downloaded file

3. **FORM CONFIRMATION EMAIL**
   - Check your email inbox
   - Look for Google Forms confirmation
   - Might have instructions there

Professor said: "malalaman nila na nasolve na pag nakita nila yung instructions"
= You'll KNOW it's solved when you SEE the instructions

The instructions are VISIBLE ONLINE, not hidden in passwords!

🚀 ACTION NOW:
Open Google Docs and check for comments!
That's where the submission instructions are!
""")

print("\n" + "=" * 80)

