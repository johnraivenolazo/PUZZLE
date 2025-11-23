#!/usr/bin/env python3
"""
COMPREHENSIVE SEARCH - Check ALL files for hidden links, instructions, submission methods
Searching for: URLs, forms, emails, submission instructions
"""

import os
import re
import zipfile
from PIL import Image
import binascii
import base64

print("=" * 70)
print("COMPREHENSIVE SEARCH - ALL FILES FOR HIDDEN LINKS & INSTRUCTIONS")
print("=" * 70)

# 1. Check all extracted files thoroughly
print("\n" + "=" * 70)
print("1. CHECKING EXTRACTED ZIP FILES")
print("=" * 70)

extract_path = "Forest_Road_Incident_Extracted_Final/Forest Road Incident – DO NOT OPEN"
if os.path.exists(extract_path):
    for root, dirs, files in os.walk(extract_path):
        for file in files:
            file_path = os.path.join(root, file)
            print(f"\n{'='*70}")
            print(f"FILE: {file}")
            print('='*70)
            
            # Check text files
            if file.endswith(('.txt', '.csv', '.md')):
                try:
                    with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                        content = f.read()
                    
                    print(f"Size: {len(content)} characters")
                    
                    # Search for URLs
                    urls = re.findall(r'https?://[^\s<>"{}|\\^`\[\]]+', content)
                    if urls:
                        print(f"\n⚠️  URLs FOUND:")
                        for url in set(urls):
                            print(f"  {url}")
                    
                    # Search for email addresses
                    emails = re.findall(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', content)
                    if emails:
                        print(f"\n⚠️  EMAIL ADDRESSES FOUND:")
                        for email in set(emails):
                            print(f"  {email}")
                    
                    # Search for submission-related text
                    submission_keywords = ['submit', 'send', 'email', 'form', 'link', 'instruction', 'how to', 'where to', 'pass', 'ipapasa']
                    found_keywords = []
                    for keyword in submission_keywords:
                        if keyword in content.lower():
                            # Get context
                            pattern = rf'.{{0,150}}{keyword}.{{0,150}}'
                            matches = re.findall(pattern, content, re.IGNORECASE | re.DOTALL)
                            for match in matches[:2]:
                                cleaned = re.sub(r'[^\w\s\.\,\!\?\-\:\;\(\)\[\]]', ' ', match)
                                cleaned = ' '.join(cleaned.split())
                                if len(cleaned.strip()) > 20:
                                    found_keywords.append((keyword, cleaned[:200]))
                    
                    if found_keywords:
                        print(f"\n⚠️  SUBMISSION-RELATED TEXT FOUND:")
                        for keyword, context in found_keywords:
                            print(f"  '{keyword}': {context}...")
                    
                    # Search for hex codes that might decode to URLs
                    hex_patterns = re.findall(r'\b[0-9a-fA-F]{20,}\b', content)
                    if hex_patterns:
                        print(f"\n⚠️  HEX PATTERNS FOUND ({len(hex_patterns)}):")
                        for hex_str in hex_patterns[:5]:
                            try:
                                if len(hex_str) % 2 == 0:
                                    decoded = binascii.unhexlify(hex_str).decode('utf-8', errors='ignore')
                                    if decoded.isprintable() and len(decoded) > 3:
                                        if 'http' in decoded.lower() or 'form' in decoded.lower():
                                            print(f"  {hex_str[:40]}... -> {decoded[:100]}...")
                            except:
                                pass
                    
                    # Search for base64
                    base64_patterns = re.findall(r'[A-Za-z0-9+/]{20,}={0,2}', content)
                    if base64_patterns:
                        print(f"\n⚠️  BASE64 PATTERNS FOUND:")
                        for b64 in base64_patterns[:3]:
                            try:
                                decoded = base64.b64decode(b64).decode('utf-8', errors='ignore')
                                if decoded.isprintable() and len(decoded) > 3:
                                    if 'http' in decoded.lower() or 'form' in decoded.lower():
                                        print(f"  {b64[:40]}... -> {decoded[:100]}...")
                            except:
                                pass
                    
                    # Print full content if it's short
                    if len(content) < 1000:
                        print(f"\nFull content:")
                        print(content)
                
                except Exception as e:
                    print(f"Error reading: {e}")
            
            # Check image files for hidden data
            elif file.endswith(('.jpg', '.jpeg', '.png')):
                try:
                    img = Image.open(file_path)
                    print(f"Size: {os.path.getsize(file_path):,} bytes")
                    print(f"Format: {img.format}, Mode: {img.mode}, Size: {img.size}")
                    
                    # Check XMP metadata
                    if 'xmp' in img.info:
                        xmp_data = img.info['xmp']
                        if isinstance(xmp_data, bytes):
                            xmp_text = xmp_data.decode('utf-8', errors='ignore')
                        else:
                            xmp_text = str(xmp_data)
                        
                        print(f"\n⚠️  XMP METADATA FOUND:")
                        # Search for URLs in XMP
                        urls = re.findall(r'https?://[^\s<>"{}|\\^`\[\]]+', xmp_text)
                        if urls:
                            print(f"  URLs in XMP:")
                            for url in set(urls):
                                print(f"    {url}")
                        
                        # Search for base64 in XMP
                        base64_in_xmp = re.findall(r'[A-Za-z0-9+/]{30,}={0,2}', xmp_text)
                        if base64_in_xmp:
                            print(f"  Base64 in XMP:")
                            for b64 in base64_in_xmp[:3]:
                                try:
                                    decoded = base64.b64decode(b64).decode('utf-8', errors='ignore')
                                    if decoded.isprintable() and len(decoded) > 3:
                                        print(f"    {b64[:40]}... -> {decoded[:100]}...")
                                except:
                                    pass
                    
                    # Check EXIF
                    if hasattr(img, '_getexif') and img._getexif():
                        exif = img._getexif()
                        for tag_id, value in list(exif.items())[:10]:
                            if isinstance(value, (str, bytes)):
                                val_str = value if isinstance(value, str) else value.decode('utf-8', errors='ignore')
                                if 'http' in val_str.lower() or len(val_str) > 50:
                                    print(f"\n⚠️  EXIF Tag {tag_id}: {val_str[:100]}...")
                
                except Exception as e:
                    print(f"Error reading image: {e}")

# 2. Check journal file
print("\n" + "=" * 70)
print("2. CHECKING JOURNAL FILE")
print("=" * 70)

journal_path = "BRN_OBS47_Journal_Kessler_EXTRACTED.txt"
if os.path.exists(journal_path):
    with open(journal_path, 'r', encoding='utf-8') as f:
        journal = f.read()
    
    print(f"Journal size: {len(journal)} characters")
    
    # Search for URLs
    urls = re.findall(r'https?://[^\s<>"{}|\\^`\[\]]+', journal)
    if urls:
        print(f"\n⚠️  URLs IN JOURNAL:")
        for url in set(urls):
            print(f"  {url}")
    
    # Search for submission instructions
    instruction_patterns = [
        r'submit.{0,200}',
        r'send.{0,200}',
        r'email.{0,200}',
        r'form.{0,200}',
        r'how to.{0,200}',
        r'where to.{0,200}',
        r'ipapasa.{0,200}',
        r'instruction.{0,200}',
    ]
    
    print(f"\n⚠️  SEARCHING FOR SUBMISSION INSTRUCTIONS:")
    for pattern in instruction_patterns:
        matches = re.findall(pattern, journal, re.IGNORECASE | re.DOTALL)
        if matches:
            print(f"\n  Pattern '{pattern}':")
            for match in matches[:2]:
                cleaned = re.sub(r'[^\w\s\.\,\!\?\-\:\;\(\)\[\]]', ' ', match)
                cleaned = ' '.join(cleaned.split())
                if len(cleaned.strip()) > 20:
                    print(f"    {cleaned[:250]}...")

# 3. Check spreadsheet for hidden links
print("\n" + "=" * 70)
print("3. CHECKING SPREADSHEET FOR HIDDEN LINKS")
print("=" * 70)

import openpyxl
xlsx_path = "Northern Forest Disappearances - 2024.xlsx"
if os.path.exists(xlsx_path):
    wb = openpyxl.load_workbook(xlsx_path, data_only=True)
    
    for sheet_name in wb.sheetnames:
        sheet = wb[sheet_name]
        print(f"\nSheet: {sheet_name}")
        
        # Check all cells for URLs
        found_urls = []
        for row_idx in range(1, min(sheet.max_row + 1, 200)):
            for col_idx in range(1, sheet.max_column + 1):
                cell_value = sheet.cell(row=row_idx, column=col_idx).value
                if cell_value:
                    cell_str = str(cell_value)
                    # Check for URLs
                    urls = re.findall(r'https?://[^\s<>"{}|\\^`\[\]]+', cell_str)
                    if urls:
                        col_letter = openpyxl.utils.get_column_letter(col_idx)
                        found_urls.append((row_idx, col_letter, urls[0]))
        
        if found_urls:
            print(f"  ⚠️  URLs FOUND:")
            for row, col, url in found_urls:
                print(f"    Row {row}, Col {col}: {url}")
        else:
            print(f"  No URLs found")

# 4. Check ZIP file itself for hidden data
print("\n" + "=" * 70)
print("4. CHECKING ZIP FILE FOR HIDDEN DATA")
print("=" * 70)

zip_path = "Forest Road Incident – DO NOT OPEN.zip"
if os.path.exists(zip_path):
    try:
        with zipfile.ZipFile(zip_path, 'r') as zf:
            # Check file comments
            for info in zf.infolist():
                if info.comment:
                    print(f"\n⚠️  File {info.filename} has comment:")
                    print(f"  {info.comment}")
            
            # Check ZIP comment
            if zf.comment:
                print(f"\n⚠️  ZIP FILE COMMENT:")
                print(f"  {zf.comment}")
    except Exception as e:
        print(f"Error: {e}")

# 5. Check all text files in current directory
print("\n" + "=" * 70)
print("5. CHECKING ALL TEXT FILES IN CURRENT DIRECTORY")
print("=" * 70)

for file in os.listdir('.'):
    if file.endswith(('.txt', '.md', '.csv')):
        try:
            with open(file, 'r', encoding='utf-8', errors='ignore') as f:
                content = f.read()
            
            # Search for URLs
            urls = re.findall(r'https?://[^\s<>"{}|\\^`\[\]]+', content)
            if urls and 'Forest' in file or 'Incident' in file or 'Road' in file:
                print(f"\n⚠️  {file} contains URLs:")
                for url in set(urls):
                    print(f"  {url}")
        except:
            pass

print("\n" + "=" * 70)
print("SUMMARY - ALL FINDINGS")
print("=" * 70)

print("""
Checked:
1. ✓ All extracted ZIP files (text and images)
2. ✓ Journal file
3. ✓ Spreadsheet
4. ✓ ZIP file comments
5. ✓ All text files

Look for:
- URLs/links
- Email addresses
- Submission instructions
- Form links
- Hidden base64/hex codes
""")

print("=" * 70)




