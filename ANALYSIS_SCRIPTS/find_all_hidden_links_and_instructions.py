#!/usr/bin/env python3
"""
COMPLETE SEARCH FOR ALL HIDDEN LINKS AND INSTRUCTIONS
Check EVERYTHING - no stone unturned!
Focus on finding submission instructions, not just passwords
"""

import os
import re
import base64
from PIL import Image

print("=" * 80)
print("🔍 COMPLETE SEARCH: ALL HIDDEN LINKS & INSTRUCTIONS")
print("=" * 80)
print("\n💡 Looking for: Links, URLs, instructions, submission info")
print("   Not just passwords - ANY clue about 'pano ipapasa'\n")

folder_path = "C:/Users/aven/Downloads/Compressed/Forest Road Incident – DO NOT OPEN"

all_findings = []

# ============================================================================
# SEARCH 1: Text Files - URLs and Links
# ============================================================================
print("\n" + "=" * 80)
print("🔍 SEARCH 1: TEXT FILES - LOOKING FOR URLS/LINKS")
print("=" * 80)

text_files = ["incident_notes.txt", "footage_index.csv"]

for filename in text_files:
    filepath = os.path.join(folder_path, filename)
    if not os.path.exists(filepath):
        continue
    
    print(f"\n📄 Checking: {filename}")
    
    with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
        content = f.read()
    
    # Search for URLs
    url_patterns = [
        r'https?://[^\s<>"{}|\\^`\[\]]+',
        r'www\.[^\s<>"{}|\\^`\[\]]+',
        r'docs\.google\.com[^\s<>"{}|\\^`\[\]]*',
        r'drive\.google\.com[^\s<>"{}|\\^`\[\]]*',
        r'forms\.google\.com[^\s<>"{}|\\^`\[\]]*',
    ]
    
    for pattern in url_patterns:
        matches = re.findall(pattern, content, re.IGNORECASE)
        if matches:
            print(f"   ✅ Found URLs with pattern '{pattern}':")
            for match in matches:
                print(f"      → {match}")
                all_findings.append({
                    'source': filename,
                    'type': 'URL',
                    'content': match
                })
    
    # Search for email addresses
    email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
    emails = re.findall(email_pattern, content)
    if emails:
        print(f"   ✅ Found email addresses:")
        for email in emails:
            print(f"      → {email}")
            all_findings.append({
                'source': filename,
                'type': 'EMAIL',
                'content': email
            })
    
    # Search for instruction keywords
    instruction_keywords = [
        'submit', 'submission', 'ipasa', 'instruction', 'send to',
        'upload', 'email to', 'form', 'link', 'password is',
        'code is', 'answer is', 'solution is'
    ]
    
    for keyword in instruction_keywords:
        if keyword.lower() in content.lower():
            # Get context around keyword
            pattern = rf'.{{0,50}}{re.escape(keyword)}.{{0,50}}'
            matches = re.findall(pattern, content, re.IGNORECASE | re.DOTALL)
            if matches:
                print(f"   ✅ Found keyword '{keyword}':")
                for match in matches:
                    clean_match = ' '.join(match.split())
                    print(f"      → {clean_match[:100]}")

# ============================================================================
# SEARCH 2: Images - ALL Metadata
# ============================================================================
print("\n" + "=" * 80)
print("🔍 SEARCH 2: IMAGES - COMPLETE METADATA SCAN")
print("=" * 80)

image_files = ["camera_frame_08.jpg", "camera_frame_12.jpg", "camera_frame_15.png"]

for img_name in image_files:
    img_path = os.path.join(folder_path, img_name)
    if not os.path.exists(img_path):
        continue
    
    print(f"\n📸 Checking: {img_name}")
    
    try:
        img = Image.open(img_path)
        
        # Check ALL info keys
        if hasattr(img, 'info') and img.info:
            for key, value in img.info.items():
                value_str = str(value)
                
                # Search for URLs in metadata
                url_matches = re.findall(r'https?://[^\s<>"{}|\\^`\[\]]+', value_str)
                if url_matches:
                    print(f"   ✅ Found URL in metadata key '{key}':")
                    for url in url_matches:
                        print(f"      → {url}")
                        all_findings.append({
                            'source': img_name,
                            'type': 'URL in metadata',
                            'content': url
                        })
                
                # Search for Base64 strings
                base64_pattern = r'[A-Za-z0-9+/]{40,}={0,2}'
                base64_matches = re.findall(base64_pattern, value_str)
                
                for b64 in base64_matches:
                    try:
                        decoded = base64.b64decode(b64).decode('utf-8', errors='ignore')
                        
                        # Check if decoded contains URL or instruction
                        if any(kw in decoded.lower() for kw in ['http', 'google', 'submit', 'instruction', 'password']):
                            print(f"   ✅ Found Base64 in metadata key '{key}':")
                            print(f"      Encoded: {b64[:60]}...")
                            print(f"      Decoded: {decoded[:100]}")
                            all_findings.append({
                                'source': img_name,
                                'type': 'Base64 decoded',
                                'content': decoded
                            })
                    except:
                        pass
        
        img.close()
    except Exception as e:
        print(f"   ❌ Error: {e}")

# ============================================================================
# SEARCH 3: Check for Hidden Files
# ============================================================================
print("\n" + "=" * 80)
print("🔍 SEARCH 3: CHECKING FOR HIDDEN/ADDITIONAL FILES")
print("=" * 80)

print(f"\n📂 Folder: {folder_path}")
print(f"\n📋 All files in folder:")

if os.path.exists(folder_path):
    all_files = os.listdir(folder_path)
    for i, file in enumerate(all_files, 1):
        filepath = os.path.join(folder_path, file)
        size = os.path.getsize(filepath) if os.path.isfile(filepath) else 0
        print(f"   {i}. {file} ({size:,} bytes)")
        
        # Check if there are files we haven't analyzed
        if file not in ['incident_notes.txt', 'footage_index.csv', 
                       'camera_frame_08.jpg', 'camera_frame_12.jpg', 'camera_frame_15.png']:
            print(f"      ⚠️ This file hasn't been fully analyzed!")

# ============================================================================
# SEARCH 4: Journal - Look for Links/Instructions
# ============================================================================
print("\n" + "=" * 80)
print("🔍 SEARCH 4: JOURNAL - LOOKING FOR LINKS/INSTRUCTIONS")
print("=" * 80)

journal_file = "BRN_OBS47_Journal_Kessler_EXTRACTED.txt"
if os.path.exists(journal_file):
    print(f"\n📄 Checking: {journal_file}")
    
    with open(journal_file, 'r', encoding='utf-8', errors='ignore') as f:
        journal_content = f.read()
    
    # Search for URLs
    urls = re.findall(r'https?://[^\s<>"{}|\\^`\[\]]+', journal_content)
    if urls:
        print(f"   ✅ Found {len(urls)} URLs:")
        for url in urls:
            print(f"      → {url}")
            all_findings.append({
                'source': journal_file,
                'type': 'URL',
                'content': url
            })
    else:
        print(f"   ❌ No URLs found")
    
    # Search for specific instruction phrases
    instruction_phrases = [
        r'submit.{0,50}',
        r'send.{0,50}',
        r'upload.{0,50}',
        r'instruction.{0,50}',
        r'password.{0,50}',
        r'code.{0,50}',
        r'link.{0,50}',
        r'ipasa.{0,50}',
    ]
    
    print(f"\n   🔍 Searching for instruction phrases:")
    for phrase_pattern in instruction_phrases:
        matches = re.findall(phrase_pattern, journal_content, re.IGNORECASE)
        if matches:
            print(f"      ✅ Found matches for pattern '{phrase_pattern}':")
            for match in matches[:3]:  # Show first 3
                print(f"         → {match.strip()}")

# ============================================================================
# SEARCH 5: Spreadsheet - Check for Links
# ============================================================================
print("\n" + "=" * 80)
print("🔍 SEARCH 5: SPREADSHEET - LOOKING FOR ADDITIONAL LINKS")
print("=" * 80)

xlsx_file = "Northern Forest Disappearances - 2024.xlsx"
if os.path.exists(xlsx_file):
    print(f"\n📊 Checking: {xlsx_file}")
    
    import openpyxl
    wb = openpyxl.load_workbook(xlsx_file)
    
    for sheet_name in wb.sheetnames:
        ws = wb[sheet_name]
        print(f"\n   📄 Sheet: {sheet_name}")
        
        # Check for hyperlinks
        for row in ws.iter_rows():
            for cell in row:
                if cell.hyperlink:
                    print(f"      ✅ Found hyperlink in {cell.coordinate}:")
                    print(f"         → {cell.hyperlink.target}")
                    all_findings.append({
                        'source': f'{xlsx_file} - {sheet_name}',
                        'type': 'Hyperlink',
                        'content': cell.hyperlink.target
                    })
                
                # Check cell values for URLs
                if cell.value:
                    cell_str = str(cell.value)
                    urls = re.findall(r'https?://[^\s<>"{}|\\^`\[\]]+', cell_str)
                    if urls:
                        for url in urls:
                            print(f"      ✅ Found URL in {cell.coordinate}:")
                            print(f"         → {url}")
                            all_findings.append({
                                'source': f'{xlsx_file} - {sheet_name}',
                                'type': 'URL in cell',
                                'content': url
                            })

# ============================================================================
# SEARCH 6: PDF - Check for Links and Annotations
# ============================================================================
print("\n" + "=" * 80)
print("🔍 SEARCH 6: PDF - CHECKING FOR LINKS/ANNOTATIONS")
print("=" * 80)

pdf_file = "BRN_OBS47_Journal_Kessler.pdf"
if os.path.exists(pdf_file):
    print(f"\n📕 Checking: {pdf_file}")
    
    try:
        import PyPDF2
        
        with open(pdf_file, 'rb') as f:
            pdf = PyPDF2.PdfReader(f)
            
            print(f"   Pages: {len(pdf.pages)}")
            
            # Check each page for annotations/links
            for page_num, page in enumerate(pdf.pages, 1):
                if '/Annots' in page:
                    annots = page['/Annots']
                    print(f"   ✅ Page {page_num} has annotations!")
                    
                    for annot in annots:
                        obj = annot.get_object()
                        if '/A' in obj and '/URI' in obj['/A']:
                            uri = obj['/A']['/URI']
                            print(f"      → Link: {uri}")
                            all_findings.append({
                                'source': f'{pdf_file} - Page {page_num}',
                                'type': 'PDF Link',
                                'content': uri
                            })
    except Exception as e:
        print(f"   ❌ Error reading PDF: {e}")

# ============================================================================
# SUMMARY OF ALL FINDINGS
# ============================================================================
print("\n" + "=" * 80)
print("📋 COMPLETE SUMMARY OF ALL FINDINGS")
print("=" * 80)

if all_findings:
    print(f"\n✅ Found {len(all_findings)} items total:\n")
    
    for i, finding in enumerate(all_findings, 1):
        print(f"{i}. [{finding['type']}] from {finding['source']}")
        print(f"   → {finding['content'][:150]}")
        print()
else:
    print("\n❌ No new links or instructions found")

# ============================================================================
# FINAL RECOMMENDATIONS
# ============================================================================
print("\n" + "=" * 80)
print("🎯 NEXT STEPS - WHERE TO FIND SUBMISSION INSTRUCTIONS")
print("=" * 80)

print("""
Based on "malalaman nila na nasolve na pag nakita nila yung instructions kung pano ipapasa":

The submission instructions MUST be visible somewhere. Check:

1. 🔴 Google Drive Folder:
   - Folder description (right-click → details)
   - Other files in the folder (not just the 3 you downloaded)
   - Folder name itself might contain a clue

2. 🔴 Google Docs (Journal):
   - Check for COMMENTS (click View → Show comments)
   - Check for SUGGESTIONS
   - Check document DESCRIPTION/DETAILS
   - Check SHARING settings for notes

3. 🔴 Google Forms (Original submission):
   - Check confirmation page again
   - Check for any links in the confirmation
   - Check your email for confirmation with instructions

4. 🔴 Spreadsheet:
   - Check for COMMENTS in cells
   - Check for NOTES in cells
   - Check sheet tabs for hidden sheets
   - Check for cell LINKS (blue underlined text)

5. 🔴 The ZIP filename itself:
   - "F89E9HWEFLKJ32" might decode to something
   - Try hex, base64, or other decoding

The professor said you'll know it's solved when you see the submission instructions.
This means the instructions are VISIBLE somewhere, not hidden in a password.
""")

print("\n" + "=" * 80)

