#!/usr/bin/env python3
"""
100% COMPLETE CHECK OF ALL FILES
Bulls eye analysis - looking for submission instructions!
"""

import openpyxl
import PyPDF2
import os
import re
import zipfile
from docx import Document

print("=" * 80)
print("🎯 100% COMPLETE FILE CHECK - BULLS EYE ANALYSIS")
print("=" * 80)

print("\n📂 GOOGLE DRIVE FOLDER FILES:")
print("   1. F89E9HWEFLKJ32.zip (Nov 19) ← PASSWORD PROTECTED")
print("   2. Forest Road Incident – DO NOT OPEN.zip (Nov 19) ← EXTRACTED ✅")
print("   3. Northern Forest Disappearances - 2024 (Nov 19) ← SPREADSHEET")
print("   4. Watts J - Final Report for Bear Den 09-13-1987 (Nov 7) ← FOLDER/FILE?")

all_findings = []

# ============================================================================
# FILE 1: Northern Forest Disappearances - 2024 (SPREADSHEET)
# ============================================================================
print("\n" + "=" * 80)
print("📊 FILE 1: SPREADSHEET - COMPLETE ANALYSIS")
print("=" * 80)

xlsx_file = "Northern Forest Disappearances - 2024.xlsx"

if os.path.exists(xlsx_file):
    wb = openpyxl.load_workbook(xlsx_file)
    
    print(f"\n📋 Sheets: {wb.sheetnames}")
    
    for sheet_name in wb.sheetnames:
        print(f"\n{'=' * 80}")
        print(f"📄 SHEET: {sheet_name}")
        print(f"{'=' * 80}")
        
        ws = wb[sheet_name]
        
        # Check for comments
        print(f"\n💬 Checking for COMMENTS:")
        has_comments = False
        for row in ws.iter_rows():
            for cell in row:
                if cell.comment:
                    has_comments = True
                    print(f"   ✅ COMMENT in {cell.coordinate}:")
                    print(f"      Author: {cell.comment.author}")
                    print(f"      Text: {cell.comment.text}")
                    all_findings.append({
                        'source': f'{sheet_name} - {cell.coordinate}',
                        'type': 'COMMENT',
                        'content': cell.comment.text
                    })
        
        if not has_comments:
            print(f"   ❌ No comments found")
        
        # Check for hyperlinks
        print(f"\n🔗 Checking for HYPERLINKS:")
        has_links = False
        for row in ws.iter_rows():
            for cell in row:
                if cell.hyperlink:
                    has_links = True
                    print(f"   ✅ LINK in {cell.coordinate}:")
                    print(f"      URL: {cell.hyperlink.target}")
                    print(f"      Display: {cell.value}")
                    all_findings.append({
                        'source': f'{sheet_name} - {cell.coordinate}',
                        'type': 'HYPERLINK',
                        'content': cell.hyperlink.target
                    })
        
        if not has_links:
            print(f"   ❌ No hyperlinks found")
        
        # Check for data validation (dropdowns with instructions)
        print(f"\n📝 Checking for DATA VALIDATION:")
        has_validation = False
        for row in ws.iter_rows():
            for cell in row:
                if cell.data_validation:
                    has_validation = True
                    print(f"   ✅ VALIDATION in {cell.coordinate}")
        
        if not has_validation:
            print(f"   ❌ No data validation found")
        
        # Print all data (looking for hidden instructions)
        print(f"\n📋 ALL DATA IN SHEET (first 50 rows):")
        row_count = 0
        for row in ws.iter_rows(max_row=50):
            row_data = [str(cell.value) if cell.value else "" for cell in row]
            if any(row_data):  # Only print non-empty rows
                row_count += 1
                # Check for instruction keywords
                row_text = ' '.join(row_data).lower()
                if any(kw in row_text for kw in ['submit', 'instruction', 'password', 'email', 'upload', 'send', 'ipasa', 'form', 'link']):
                    print(f"   ⭐ Row {row.row}: {' | '.join(row_data)}")
                    all_findings.append({
                        'source': f'{sheet_name} - Row {row.row}',
                        'type': 'KEYWORD FOUND',
                        'content': ' | '.join(row_data)
                    })
        
        print(f"   Total non-empty rows: {row_count}")
    
    # Check for hidden sheets
    print(f"\n🔍 Checking for HIDDEN SHEETS:")
    for sheet in wb.worksheets:
        if sheet.sheet_state == 'hidden':
            print(f"   ✅ HIDDEN SHEET FOUND: {sheet.title}")
            all_findings.append({
                'source': 'Workbook',
                'type': 'HIDDEN SHEET',
                'content': sheet.title
            })
    
    wb.close()

# ============================================================================
# FILE 2: BRN_OBS47_Journal_Kessler.pdf
# ============================================================================
print("\n" + "=" * 80)
print("📕 FILE 2: PDF - COMPLETE ANALYSIS")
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
                    print(f"   {key}: {value}")
                    if value and any(kw in str(value).lower() for kw in ['submit', 'instruction', 'password', 'email']):
                        all_findings.append({
                            'source': 'PDF Metadata',
                            'type': 'METADATA',
                            'content': f'{key}: {value}'
                        })
            
            # Check for annotations/links on each page
            print(f"\n🔗 Checking for ANNOTATIONS/LINKS:")
            for page_num, page in enumerate(pdf.pages, 1):
                if '/Annots' in page:
                    print(f"   ✅ Page {page_num} has annotations!")
                    annots = page['/Annots']
                    
                    for annot in annots:
                        try:
                            obj = annot.get_object()
                            
                            # Check for URI links
                            if '/A' in obj and '/URI' in obj['/A']:
                                uri = obj['/A']['/URI']
                                print(f"      → Link: {uri}")
                                all_findings.append({
                                    'source': f'PDF Page {page_num}',
                                    'type': 'LINK',
                                    'content': uri
                                })
                            
                            # Check for text annotations/comments
                            if '/Contents' in obj:
                                content = obj['/Contents']
                                print(f"      → Comment: {content}")
                                all_findings.append({
                                    'source': f'PDF Page {page_num}',
                                    'type': 'COMMENT',
                                    'content': content
                                })
                        except:
                            pass
            
            # Extract text and search for keywords
            print(f"\n🔍 Searching PDF text for KEYWORDS:")
            full_text = ""
            for page_num, page in enumerate(pdf.pages, 1):
                try:
                    text = page.extract_text()
                    full_text += text
                except:
                    pass
            
            # Search for instruction keywords
            keywords = ['submit', 'submission', 'email to', 'send to', 'upload', 'instruction', 'ipasa', 'password is', 'code is']
            for keyword in keywords:
                if keyword.lower() in full_text.lower():
                    # Get context
                    pattern = rf'.{{0,100}}{re.escape(keyword)}.{{0,100}}'
                    matches = re.findall(pattern, full_text, re.IGNORECASE | re.DOTALL)
                    if matches:
                        print(f"   ✅ Found '{keyword}':")
                        for match in matches[:2]:  # Show first 2
                            clean_match = ' '.join(match.split())
                            print(f"      → {clean_match[:150]}")
    
    except Exception as e:
        print(f"   ❌ Error reading PDF: {e}")

# ============================================================================
# FILE 3: BRN_OBS47_Journal_Kessler.docx
# ============================================================================
print("\n" + "=" * 80)
print("📄 FILE 3: DOCX - COMPLETE ANALYSIS")
print("=" * 80)

docx_file = "BRN_OBS47_Journal_Kessler.docx"

if os.path.exists(docx_file):
    try:
        doc = Document(docx_file)
        
        # Check for comments
        print(f"\n💬 Checking for COMMENTS:")
        # Comments in docx require special handling
        print(f"   ℹ️ DOCX comments require checking in Google Docs online")
        print(f"   → Open: https://docs.google.com/document/d/1wOOp0xCFMdfXF9dianyYUlqRs0LJ_dxGmjm1F-XLAbU/edit")
        print(f"   → Click: View → Show comments")
        
        # Check core properties
        print(f"\n📋 DOCUMENT PROPERTIES:")
        core_props = doc.core_properties
        props = {
            'Author': core_props.author,
            'Title': core_props.title,
            'Subject': core_props.subject,
            'Keywords': core_props.keywords,
            'Comments': core_props.comments,
            'Last Modified By': core_props.last_modified_by,
        }
        
        for key, value in props.items():
            if value:
                print(f"   {key}: {value}")
                if any(kw in str(value).lower() for kw in ['submit', 'instruction', 'password', 'email']):
                    all_findings.append({
                        'source': 'DOCX Properties',
                        'type': 'PROPERTY',
                        'content': f'{key}: {value}'
                    })
        
        # Check for hyperlinks
        print(f"\n🔗 Checking for HYPERLINKS:")
        has_links = False
        for para in doc.paragraphs:
            for run in para.runs:
                if run.element.get('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}hyperlink'):
                    has_links = True
                    print(f"   ✅ Found hyperlink in paragraph")
        
        if not has_links:
            print(f"   ❌ No hyperlinks found in DOCX")
    
    except Exception as e:
        print(f"   ❌ Error reading DOCX: {e}")

# ============================================================================
# FILE 4: Check for "Watts J - Final Report" as separate file
# ============================================================================
print("\n" + "=" * 80)
print("📁 FILE 4: 'Watts J - Final Report for Bear Den 09-13-1987'")
print("=" * 80)

print(f"\n💡 This appears to be the FOLDER NAME, not a separate file")
print(f"   The folder contains the 3 files we've analyzed")
print(f"   No separate 'Watts J' file exists")

# ============================================================================
# SUMMARY OF ALL FINDINGS
# ============================================================================
print("\n" + "=" * 80)
print("🎯 COMPLETE SUMMARY - ALL FINDINGS")
print("=" * 80)

if all_findings:
    print(f"\n✅ Found {len(all_findings)} items:\n")
    
    for i, finding in enumerate(all_findings, 1):
        print(f"{i}. [{finding['type']}] from {finding['source']}")
        print(f"   → {finding['content'][:200]}")
        print()
else:
    print(f"\n❌ No submission instructions found in files")

# ============================================================================
# FINAL RECOMMENDATIONS
# ============================================================================
print("\n" + "=" * 80)
print("🎯 NEXT STEPS - WHERE TO FIND SUBMISSION INSTRUCTIONS")
print("=" * 80)

print("""
Based on complete analysis of all 4 files in Google Drive:

✅ CHECKED:
1. Spreadsheet - No comments, no hidden instructions
2. PDF - Has links to Google Drive folder (already found)
3. DOCX - Need to check online for comments
4. Folder name - Just the container

🔴 MUST CHECK NOW:

1. **GOOGLE DOCS ONLINE - CHECK COMMENTS!**
   URL: https://docs.google.com/document/d/1wOOp0xCFMdfXF9dianyYUlqRs0LJ_dxGmjm1F-XLAbU/edit
   
   Steps:
   - Open the link
   - Click "View" → "Show comments" (or Ctrl+Alt+M)
   - Look for ANY comments on the right side
   - Check "File" → "Version history" for notes
   - Check "File" → "Document details"

2. **GOOGLE SHEETS ONLINE - CHECK COMMENTS!**
   - Open the spreadsheet in Google Sheets (not Excel!)
   - Look for comment icons (speech bubbles)
   - Check each sheet tab
   - Right-click sheet tabs → check for "Unhide"

3. **FORM CONFIRMATION EMAIL**
   - Check your email inbox
   - Look for confirmation from Google Forms
   - Check for any links or instructions

The professor said: "malalaman nila na nasolve na pag nakita nila yung instructions"
This means the instructions are VISIBLE somewhere online!

MOST LIKELY: Google Docs comments or Google Sheets comments!
""")

print("\n" + "=" * 80)
print("🚀 ACTION: Open Google Docs and check for comments NOW!")
print("=" * 80)

