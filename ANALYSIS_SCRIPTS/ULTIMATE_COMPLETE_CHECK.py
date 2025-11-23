#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ULTIMATE COMPLETE CHECK - Find submission instructions!
Install tools and check EVERYTHING thoroughly
"""

import os
import re
import binascii
import base64
import openpyxl
from PIL import Image
import numpy as np

print("=" * 80)
print("ULTIMATE COMPLETE CHECK - FIND SUBMISSION INSTRUCTIONS!")
print("=" * 80)

all_findings = []

# ============================================================================
# 1. COMPLETE ROW 17 URL - CHECK ALL POSSIBILITIES
# ============================================================================
print("\n" + "=" * 80)
print("1. COMPLETING ROW 17 URL - FIND COMPLETE GOOGLE DRIVE LINK")
print("=" * 80)

xlsx_file = "Northern Forest Disappearances - 2024.xlsx"

if os.path.exists(xlsx_file):
    wb = openpyxl.load_workbook(xlsx_file)
    ws = wb["List of Disappearances"]
    
    # Get Row 17
    row17_e = ws['E17'].value
    row17_hex = str(row17_e).strip() if row17_e else ""
    
    print(f"\nRow 17, Cell E17 hex: {row17_hex[:80]}...")
    
    if row17_hex:
        try:
            decoded = binascii.unhexlify(row17_hex).decode('utf-8')
            print(f"Decoded: {decoded}")
            
            # Check if incomplete
            if decoded.endswith('1Oea5K'):
                print(f"\n*** URL IS INCOMPLETE! ***")
                print(f"Current: {decoded}")
                print(f"Missing: File ID completion")
                
                # Check Row 18
                row18_e = ws['E18'].value
                if row18_e:
                    row18_hex = str(row18_e).strip()
                    print(f"\nRow 18, Cell E18 hex: {row18_hex}")
                    
                    # Try combining
                    try:
                        combined_hex = row17_hex + row18_hex
                        even_hex = combined_hex[:len(combined_hex)//2*2]
                        combined_decoded = binascii.unhexlify(even_hex).decode('utf-8', errors='ignore')
                        print(f"\nCombined Row 17+18: {combined_decoded[:200]}")
                        
                        if 'http' in combined_decoded.lower():
                            urls = re.findall(r'https?://[^\s<>"{}|\\^`\[\]]+', combined_decoded, re.IGNORECASE)
                            if urls:
                                print(f"\n*** COMPLETE URL FOUND: {urls[0]} ***")
                                all_findings.append(('complete_url', urls[0], 'row17+18'))
                    except:
                        pass
                
                # Check other cells in Row 17
                print(f"\nChecking all cells in Row 17:")
                for col in ['F', 'G', 'H', 'I', 'J']:
                    cell = ws[f'{col}17']
                    if cell.value:
                        cell_value = str(cell.value).strip()
                        print(f"  {col}17: {cell_value[:50]}")
                        
                        # Check if hex
                        hex_match = re.search(r'([0-9A-Fa-f]{20,})', cell_value)
                        if hex_match:
                            hex_str = hex_match.group(1)
                            try:
                                even_hex = hex_str[:len(hex_str)//2*2]
                                decoded_cell = binascii.unhexlify(even_hex).decode('utf-8', errors='ignore')
                                if 'http' in decoded_cell.lower() or 'view' in decoded_cell.lower():
                                    print(f"    *** DECODED: {decoded_cell[:100]} ***")
                                    urls = re.findall(r'https?://[^\s<>"{}|\\^`\[\]]+', decoded_cell, re.IGNORECASE)
                                    if urls:
                                        print(f"    *** URL: {urls[0]} ***")
                                        all_findings.append(('url', urls[0], f'row17_{col}'))
                            except:
                                pass
        except Exception as e:
            print(f"Error: {e}")

# ============================================================================
# 2. COMPLETE ROW 9 MESSAGE - "WHICH ROAD LEADS TO WHAT?"
# ============================================================================
print("\n" + "=" * 80)
print("2. COMPLETING ROW 9 MESSAGE - FIND COMPLETE ANSWER")
print("=" * 80)

if os.path.exists(xlsx_file):
    ws = wb["Camera Recovery"]
    
    # Get Row 9
    row9_cell = ws['B9']
    row9_value = str(row9_cell.value).encode('ascii', errors='ignore').decode('ascii')
    
    # Extract hex
    hex_match = re.search(r'^([0-9A-Fa-f]+)', row9_value)
    if hex_match:
        row9_hex = hex_match.group(1)
        even_hex = row9_hex[:len(row9_hex)//2*2]
        
        try:
            decoded9 = binascii.unhexlify(even_hex).decode('utf-8', errors='ignore')
            print(f"\nRow 9 decoded: {decoded9}")
            
            if 'which road leads' in decoded9.lower():
                print(f"\n*** FOUND: 'which road leads' - checking continuation ***")
                
                # Check Row 10, 11, 12
                for row_num in range(10, 13):
                    cell = ws[f'B{row_num}']
                    if cell.value:
                        value = str(cell.value).encode('ascii', errors='ignore').decode('ascii')
                        hex_match = re.search(r'([0-9A-Fa-f]{20,})', value)
                        
                        if hex_match:
                            hex_str = hex_match.group(1)
                            even_hex = hex_str[:len(hex_str)//2*2]
                            
                            try:
                                decoded = binascii.unhexlify(even_hex).decode('utf-8', errors='ignore')
                                print(f"\nRow {row_num} decoded: {decoded[:100]}")
                                
                                # Try combining with Row 9
                                combined_hex = row9_hex + hex_str
                                even_combined = combined_hex[:len(combined_hex)//2*2]
                                combined_decoded = binascii.unhexlify(even_combined).decode('utf-8', errors='ignore')
                                
                                print(f"Combined Row 9+{row_num}: {combined_decoded[:200]}")
                                
                                # Check if it completes "which road leads to"
                                if 'which road leads to' in combined_decoded.lower():
                                    match = re.search(r'which road leads to\s*(.+)', combined_decoded, re.IGNORECASE)
                                    if match:
                                        answer = match.group(1).strip()
                                        print(f"\n*** COMPLETE ANSWER: 'which road leads to {answer}' ***")
                                        all_findings.append(('road_leads_answer', answer, f'row9+{row_num}'))
                                
                                # Look for URLs/emails
                                urls = re.findall(r'https?://[^\s<>"{}|\\^`\[\]]+', combined_decoded, re.IGNORECASE)
                                emails = re.findall(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', combined_decoded)
                                
                                if urls:
                                    print(f"\n*** URLS IN COMBINED: {urls} ***")
                                    all_findings.append(('url', urls[0], f'row9+{row_num}'))
                                
                                if emails:
                                    print(f"\n*** EMAILS IN COMBINED: {emails} ***")
                                    all_findings.append(('email', emails[0], f'row9+{row_num}'))
                            except:
                                pass
        except:
            pass

# ============================================================================
# 3. CHECK ALL SHEETS FOR COMPLETE URLS/EMAILS
# ============================================================================
print("\n" + "=" * 80)
print("3. CHECKING ALL SHEETS FOR COMPLETE URLS/EMAILS")
print("=" * 80)

if os.path.exists(xlsx_file):
    for sheet_name in wb.sheetnames:
        ws = wb[sheet_name]
        print(f"\nSheet: {sheet_name}")
        
        # Check every cell
        for row in ws.iter_rows():
            for cell in row:
                if cell.value:
                    cell_value = str(cell.value)
                    
                    # Direct URLs
                    urls = re.findall(r'https?://[^\s<>"{}|\\^`\[\]]{20,}', cell_value, re.IGNORECASE)
                    if urls:
                        for url in urls:
                            if 'drive.google.com' in url.lower() or 'forms.google.com' in url.lower() or 'docs.google.com' in url.lower():
                                print(f"\n*** GOOGLE URL IN {cell.coordinate}: {url} ***")
                                all_findings.append(('url', url, f'{sheet_name}_{cell.coordinate}'))
                    
                    # Direct emails
                    emails = re.findall(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', cell_value)
                    if emails:
                        for email in emails:
                            if 'neu.edu.ph' in email.lower():
                                print(f"\n*** NEU EMAIL IN {cell.coordinate}: {email} ***")
                                all_findings.append(('email', email, f'{sheet_name}_{cell.coordinate}'))

# ============================================================================
# 4. CHECK PDF FOR [REDACTED] CONTENT
# ============================================================================
print("\n" + "=" * 80)
print("4. CHECKING PDF FOR [REDACTED] CONTENT")
print("=" * 80)

try:
    import pdfplumber
    
    pdf_file = "BRN_OBS47_Journal_Kessler.pdf"
    
    if os.path.exists(pdf_file):
        print(f"\nOpening PDF: {pdf_file}")
        
        with pdfplumber.open(pdf_file) as pdf:
            for page_num, page in enumerate(pdf.pages):
                text = page.extract_text()
                
                if text and '[REDACTED]' in text:
                    print(f"\n*** [REDACTED] FOUND ON PAGE {page_num + 1} ***")
                    
                    # Get context
                    redacted_match = re.search(r'(.{200})\[REDACTED\](.{200})', text, re.DOTALL)
                    if redacted_match:
                        before = redacted_match.group(1)
                        after = redacted_match.group(2)
                        
                        print(f"\nBefore [REDACTED]: {before[-100:]}")
                        print(f"After [REDACTED]: {after[:100]}")
                        
                        # Check for URLs/emails in context
                        urls = re.findall(r'https?://[^\s<>"{}|\\^`\[\]]+', before + after, re.IGNORECASE)
                        emails = re.findall(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', before + after)
                        
                        if urls:
                            print(f"\n*** URLS NEAR [REDACTED]: {urls} ***")
                            all_findings.append(('url', urls[0], f'pdf_page{page_num+1}_redacted'))
                        
                        if emails:
                            print(f"\n*** EMAILS NEAR [REDACTED]: {emails} ***")
                            all_findings.append(('email', emails[0], f'pdf_page{page_num+1}_redacted'))
                
                # Check for annotations/links
                if hasattr(page, 'annots') and page.annots:
                    print(f"\nPage {page_num + 1} has annotations!")
                    for annot in page.annots:
                        if annot.get('A'):
                            uri = annot['A'].get('URI')
                            if uri:
                                print(f"  Annotation URI: {uri}")
                                if 'http' in str(uri).lower():
                                    all_findings.append(('url', str(uri), f'pdf_page{page_num+1}_annotation'))
except ImportError:
    print("pdfplumber not installed, skipping PDF check")
except Exception as e:
    print(f"Error checking PDF: {e}")

# ============================================================================
# SUMMARY
# ============================================================================
print("\n" + "=" * 80)
print("SUMMARY - ALL FINDINGS")
print("=" * 80)

if all_findings:
    print(f"\n*** FOUND {len(all_findings)} POTENTIAL SUBMISSION LOCATIONS: ***\n")
    for i, (type_finding, value, location) in enumerate(all_findings, 1):
        print(f"{i}. {type_finding.upper()}: {value}")
        print(f"   Location: {location}\n")
else:
    print("\nNo URLs or emails found")

print("\n" + "=" * 80)
print("NEXT STEPS:")
print("=" * 80)

if all_findings:
    print("\n1. Try the URLs/emails found above")
    print("2. Check Google Drive files for submission instructions")
    print("3. If nothing works, submit 'thedenisopen' to form")
else:
    print("\n1. Submit 'thedenisopen' to form and check confirmation")
    print("2. Check if instructions appear after submission")

print("\n" + "=" * 80)

try:
    wb.close()
except:
    pass

