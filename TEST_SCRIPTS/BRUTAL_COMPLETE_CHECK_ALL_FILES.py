#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
BRUTAL COMPLETE CHECK - ALL FILES
Check EVERYTHING - no stone unturned
Be honest about what we might have missed
"""

import os
import re
import binascii
import base64
from pathlib import Path

def decode_hex(hex_str):
    try:
        hex_clean = hex_str.replace(' ', '').replace('0x', '').replace('0X', '').replace('\n', '').replace('\t', '')
        if len(hex_clean) % 2 != 0:
            return None
        decoded = binascii.unhexlify(hex_clean)
        return decoded.decode('utf-8', errors='ignore')
    except:
        return None

def decode_base64(b64_str):
    try:
        padding = len(b64_str) % 4
        if padding:
            b64_str += '=' * (4 - padding)
        decoded = binascii.a2b_base64(b64_str)
        return decoded.decode('utf-8', errors='ignore')
    except:
        return None

def find_urls(text):
    if not isinstance(text, str):
        return []
    url_pattern = r'https?://[^\s<>"{}|\\^`\[\]]+'
    return re.findall(url_pattern, text)

def find_emails(text):
    if not isinstance(text, str):
        return []
    email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
    return re.findall(email_pattern, text)

def find_submission_keywords(text):
    keywords = ['submit', 'submission', 'instruction', 'email', 'contact', 'send', 
                'thedenisopen', 'elquilatan', 'neu.edu.ph', 'reference', 
                'form', 'google', 'drive', 'docs', 'road', 'leads', 'where',
                'malalaman', 'nasolve', 'ipapasa']
    found = []
    if isinstance(text, str):
        text_lower = text.lower()
        for keyword in keywords:
            if keyword in text_lower:
                found.append(keyword)
    return found

print("=" * 80)
print("BRUTAL COMPLETE CHECK - ALL FILES")
print("CHECKING EVERYTHING - BE HONEST AND THOROUGH")
print("=" * 80)

# List all files to check
files_to_check = []

# Current directory
current_dir = Path('.')

# Add all relevant files
for file_path in current_dir.rglob('*'):
    if file_path.is_file():
        # Skip very large files and binaries
        try:
            size = file_path.stat().st_size
            # Skip files larger than 50MB
            if size > 50 * 1024 * 1024:
                continue
            
            ext = file_path.suffix.lower()
            # Check text files, images, PDFs, documents, spreadsheets
            if ext in ['.txt', '.md', '.py', '.csv', '.json', '.xml', '.html', '.htm',
                      '.png', '.jpg', '.jpeg', '.pdf', '.docx', '.xlsx', '.rtf',
                      '.zip'] or 'extract' in file_path.name.lower() or 'journal' in file_path.name.lower():
                files_to_check.append(file_path)
        except:
            continue

print(f"\nFound {len(files_to_check)} files to check\n")

all_findings = []

for file_path in sorted(files_to_check):
    if file_path.is_dir():
        continue
    
    relative_path = file_path.relative_to('.')
    print(f"\n{'=' * 80}")
    print(f"CHECKING: {relative_path}")
    print(f"{'=' * 80}")
    
    try:
        # Try to read as text first
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
        except:
            try:
                with open(file_path, 'r', encoding='latin-1') as f:
                    content = f.read()
            except:
                # Binary file - skip detailed text analysis
                content = None
        
        if content:
            # Check for URLs
            urls = find_urls(content)
            if urls:
                for url in urls:
                    finding = {
                        'file': str(relative_path),
                        'type': 'url',
                        'value': url
                    }
                    all_findings.append(finding)
                    print(f"\n  [URL FOUND]: {url}")
            
            # Check for emails
            emails = find_emails(content)
            if emails:
                for email in emails:
                    finding = {
                        'file': str(relative_path),
                        'type': 'email',
                        'value': email
                    }
                    all_findings.append(finding)
                    print(f"\n  [EMAIL FOUND]: {email}")
            
            # Check for submission keywords
            keywords = find_submission_keywords(content)
            if keywords:
                finding = {
                    'file': str(relative_path),
                    'type': 'keyword',
                    'value': ', '.join(set(keywords))
                }
                all_findings.append(finding)
                print(f"\n  [KEYWORDS]: {', '.join(set(keywords))}")
            
            # Check for hex patterns
            hex_patterns = re.findall(r'\b[0-9a-fA-F]{20,}\b', content)
            for hex_pattern in hex_patterns[:5]:  # Limit to first 5
                decoded = decode_hex(hex_pattern)
                if decoded and len(decoded) > 5:
                    decoded_urls = find_urls(decoded)
                    decoded_emails = find_emails(decoded)
                    if decoded_urls or decoded_emails:
                        finding = {
                            'file': str(relative_path),
                            'type': 'hex_decoded',
                            'hex': hex_pattern[:50],
                            'decoded': decoded[:200]
                        }
                        all_findings.append(finding)
                        print(f"\n  [HEX DECODED]:")
                        print(f"    Hex: {hex_pattern[:50]}...")
                        print(f"    Decoded: {decoded[:200]}...")
                        if decoded_urls:
                            for url in decoded_urls:
                                print(f"    [URL]: {url}")
                        if decoded_emails:
                            for email in decoded_emails:
                                print(f"    [EMAIL]: {email}")
            
            # Check for base64 patterns
            base64_patterns = re.findall(r'\b[A-Za-z0-9+/]{30,}={0,2}\b', content)
            for b64_pattern in base64_patterns[:5]:  # Limit to first 5
                decoded = decode_base64(b64_pattern)
                if decoded and len(decoded) > 5:
                    decoded_urls = find_urls(decoded)
                    decoded_emails = find_emails(decoded)
                    if decoded_urls or decoded_emails:
                        finding = {
                            'file': str(relative_path),
                            'type': 'base64_decoded',
                            'base64': b64_pattern[:50],
                            'decoded': decoded[:200]
                        }
                        all_findings.append(finding)
                        print(f"\n  [BASE64 DECODED]:")
                        print(f"    Base64: {b64_pattern[:50]}...")
                        print(f"    Decoded: {decoded[:200]}...")
                        if decoded_urls:
                            for url in decoded_urls:
                                print(f"    [URL]: {url}")
                        if decoded_emails:
                            for email in decoded_emails:
                                print(f"    [EMAIL]: {email}")
        
        # Check file size - unusually large files might contain hidden data
        try:
            size = file_path.stat().st_size
            if size > 1 * 1024 * 1024:  # Larger than 1MB
                print(f"\n  [LARGE FILE]: {size / (1024*1024):.2f} MB - might contain hidden data")
        except:
            pass
            
    except Exception as e:
        print(f"\n  [ERROR]: {str(e)}")

# Summary
print(f"\n{'=' * 80}")
print("COMPLETE SUMMARY OF ALL FINDINGS")
print(f"{'=' * 80}")

if all_findings:
    print(f"\nTotal findings: {len(all_findings)}\n")
    
    urls = [f for f in all_findings if f['type'] == 'url']
    emails = [f for f in all_findings if f['type'] == 'email']
    keywords = [f for f in all_findings if f['type'] == 'keyword']
    hex_decoded = [f for f in all_findings if f['type'] == 'hex_decoded']
    base64_decoded = [f for f in all_findings if f['type'] == 'base64_decoded']
    
    print(f"URLs found: {len(urls)}")
    for url_finding in urls:
        print(f"  - {url_finding['file']}: {url_finding['value']}")
    
    print(f"\nEmails found: {len(emails)}")
    for email_finding in emails:
        print(f"  - {email_finding['file']}: {email_finding['value']}")
    
    print(f"\nKeyword matches: {len(keywords)}")
    for kw_finding in keywords:
        print(f"  - {kw_finding['file']}: {kw_finding['value']}")
    
    print(f"\nHex decoded with URLs/emails: {len(hex_decoded)}")
    for hx_finding in hex_decoded:
        print(f"  - {hx_finding['file']}: {hx_finding['decoded'][:100]}...")
    
    print(f"\nBase64 decoded with URLs/emails: {len(base64_decoded)}")
    for b64_finding in base64_decoded:
        print(f"  - {b64_finding['file']}: {b64_finding['decoded'][:100]}...")
else:
    print("\nNo additional findings beyond what we already know.")

print(f"\n{'=' * 80}")
print("HONEST ASSESSMENT - WHAT MIGHT HAVE BEEN MISSED")
print(f"{'=' * 80}")

print("""
POTENTIAL MISSING ITEMS (BE HONEST):

1. IMAGE STEGANOGRAPHY:
   - LSB (Least Significant Bit) steganography in images
   - We checked XMP metadata but might have missed LSB data
   - Files: u8x31u98x11xx12.png, camera_frame_*.png/jpg

2. PDF ANNOTATIONS/COMMENTS:
   - PDF files might have hidden annotations or comments
   - BRN_OBS47_Journal_Kessler.pdf needs deeper check
   - Hidden text layers or form fields

3. ZIP FILE NAMES/COMMENTS:
   - ZIP file comments or file name patterns
   - We extracted ZIP but didn't check metadata/comments

4. SPREADSHEET COMMENTS:
   - Excel cells might have comments or notes
   - We checked cell values but not comments/notes
   - Formula cells might contain hidden logic

5. DOCX HIDDEN DATA:
   - Word documents have revision history, comments, metadata
   - BRN_OBS47_Journal_Kessler.docx needs metadata check
   - Hidden text formatting

6. [REDACTED] SECTION:
   - Journal Day 84 has [REDACTED] content
   - Might be extractable via PDF annotation tools
   - Could contain submission instructions

7. FILE NAMING PATTERNS:
   - File names themselves might be codes
   - u8x31u98x11xx12.png - might be hex/encoded
   - Pattern analysis needed

8. COMBINATIONS WE HAVEN'T TRIED:
   - Combining data from multiple files
   - Cross-referencing patterns
   - Date/time patterns

9. THE GOOGLE DOCS DOCUMENT ITSELF:
   - If you can access it, check:
     - Comments in the document
     - Revision history
     - Hidden text/formatting
     - Document properties

10. FORM CONFIRMATION PAGE:
    - After submitting, check:
      - Page source HTML
      - Hidden form fields
      - JavaScript code
      - Network requests
""")

print(f"\n{'=' * 80}")
print("BRUTAL CHECK COMPLETE - BE HONEST ABOUT GAPS")
print(f"{'=' * 80}")

