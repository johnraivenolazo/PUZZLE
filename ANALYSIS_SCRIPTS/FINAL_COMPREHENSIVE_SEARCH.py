#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
FINAL COMPREHENSIVE SEARCH - Find submission instructions
Focus on "WHERE THE ROAD LEADS" and all possible locations
"""

import os
import re
import binascii
import openpyxl
from PIL import Image
import numpy as np

print("=" * 80)
print("FINAL COMPREHENSIVE SEARCH - FIND SUBMISSION INSTRUCTIONS")
print("=" * 80)

# ============================================================================
# 1. CHECK CAMERA RECOVERY - ROW 9 CONTINUATION
# ============================================================================
print("\n" + "=" * 80)
print("1. CAMERA RECOVERY - FIND ROW 9 CONTINUATION")
print("=" * 80)

xlsx_file = "Northern Forest Disappearances - 2024.xlsx"

if os.path.exists(xlsx_file):
    wb = openpyxl.load_workbook(xlsx_file)
    ws = wb["Camera Recovery"]
    
    print("\nRow 8: WHERE THE ROAD LEADS")
    
    # Get Row 9
    row9_cell = ws['B9']
    row9_value = str(row9_cell.value).encode('ascii', errors='ignore').decode('ascii')
    
    # Extract hex
    hex_match = re.search(r'^([0-9A-Fa-f]+)', row9_value)
    if hex_match:
        hex_str = hex_match.group(1)
        even_hex = hex_str[:len(hex_str)//2*2]
        
        try:
            decoded9 = binascii.unhexlify(even_hex).decode('utf-8', errors='ignore')
            print(f"Row 9 decoded: {decoded9}")
            
            if 'which road leads' in decoded9.lower():
                print("\n*** FOUND: 'which road leads' - need continuation! ***")
        except:
            pass
    
    # Check ALL rows in Camera Recovery for continuation
    print("\nChecking ALL rows for continuation...")
    
    for row_num in range(5, 16):
        cell = ws[f'B{row_num}']
        if cell.value:
            value = str(cell.value).encode('ascii', errors='ignore').decode('ascii')
            
            # Check if hex
            hex_match = re.search(r'([0-9A-Fa-f]{20,})', value)
            if hex_match:
                hex_str = hex_match.group(1)
                even_hex = hex_str[:len(hex_str)//2*2]
                
                try:
                    decoded = binascii.unhexlify(even_hex).decode('utf-8', errors='ignore')
                    
                    # Look for URLs/emails
                    urls = re.findall(r'https?://[^\s<>"{}|\\^`\[\]]+', decoded, re.IGNORECASE)
                    emails = re.findall(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', decoded)
                    
                    if urls:
                        print(f"\n*** URL FOUND IN Row {row_num}:")
                        for url in urls:
                            print(f"   -> {url}")
                    
                    if emails:
                        print(f"\n*** EMAIL FOUND IN Row {row_num}:")
                        for email in emails:
                            print(f"   -> {email}")
                    
                    # Check if completes "which road leads"
                    if 'which road leads to' in decoded.lower():
                        match = re.search(r'which road leads to\s*(.+)', decoded, re.IGNORECASE)
                        if match:
                            answer = match.group(1).strip()
                            print(f"\n*** COMPLETE ANSWER IN Row {row_num}: ***")
                            print(f"   'which road leads to {answer}'")
                except:
                    pass
    
    # Try combining rows
    print("\n" + "-" * 80)
    print("TRYING TO COMBINE ROWS 9 + 10 + 11")
    print("-" * 80)
    
    combined_hex = ""
    for row_num in range(9, 12):
        cell = ws[f'B{row_num}']
        if cell.value:
            value = str(cell.value).encode('ascii', errors='ignore').decode('ascii')
            hex_match = re.search(r'([0-9A-Fa-f]+)', value)
            if hex_match:
                combined_hex += hex_match.group(1)
    
    if combined_hex:
        even_hex = combined_hex[:len(combined_hex)//2*2]
        if len(even_hex) >= 20:
            try:
                decoded = binascii.unhexlify(even_hex).decode('utf-8', errors='ignore')
                
                # Look for "which road leads to"
                if 'which road leads' in decoded.lower():
                    print(f"\nCombined decoded: {decoded[:300]}")
                    
                    match = re.search(r'which road leads to\s*(.+)', decoded, re.IGNORECASE)
                    if match:
                        answer = match.group(1).strip()
                        print(f"\n*** COMPLETE MESSAGE: ***")
                        print(f"   'which road leads to {answer}'")
                
                # Look for URLs/emails
                urls = re.findall(r'https?://[^\s<>"{}|\\^`\[\]]+', decoded, re.IGNORECASE)
                emails = re.findall(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', decoded)
                
                if urls:
                    print(f"\n*** URLS IN COMBINED: ***")
                    for url in urls:
                        print(f"   -> {url}")
                
                if emails:
                    print(f"\n*** EMAILS IN COMBINED: ***")
                    for email in emails:
                        print(f"   -> {email}")
            except Exception as e:
                print(f"Error: {e}")

# ============================================================================
# 2. CHECK ALL SHEETS FOR SUBMISSION EMAILS/LINKS
# ============================================================================
print("\n" + "=" * 80)
print("2. CHECKING ALL SHEETS FOR EMAILS/LINKS")
print("=" * 80)

if os.path.exists(xlsx_file):
    wb = openpyxl.load_workbook(xlsx_file)
    
    for sheet_name in wb.sheetnames:
        ws = wb[sheet_name]
        
        print(f"\nSheet: {sheet_name}")
        
        # Check every cell
        for row in ws.iter_rows():
            for cell in row:
                if cell.value:
                    cell_value = str(cell.value)
                    
                    # Check for emails
                    emails = re.findall(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', cell_value)
                    if emails:
                        for email in emails:
                            if 'neu.edu.ph' in email.lower():
                                print(f"\n*** NEU EMAIL IN {cell.coordinate}: {email}")
                            else:
                                print(f"\n*** EMAIL IN {cell.coordinate}: {email}")
                    
                    # Check for URLs
                    urls = re.findall(r'https?://[^\s<>"{}|\\^`\[\]]+', cell_value)
                    if urls:
                        for url in urls:
                            print(f"\n*** URL IN {cell.coordinate}: {url}")

# ============================================================================
# 3. CHECK JOURNAL [REDACTED] AND CONTEXT
# ============================================================================
print("\n" + "=" * 80)
print("3. CHECKING JOURNAL [REDACTED] SECTION")
print("=" * 80)

journal_file = "BRN_OBS47_Journal_Kessler_EXTRACTED.txt"

if os.path.exists(journal_file):
    with open(journal_file, 'r', encoding='utf-8', errors='ignore') as f:
        content = f.read()
    
    # Find [REDACTED]
    redacted_matches = list(re.finditer(r'\[REDACTED\]|REDACTED', content, re.IGNORECASE))
    
    if redacted_matches:
        print(f"\nFound {len(redacted_matches)} [REDACTED] sections")
        
        for i, match in enumerate(redacted_matches[:3], 1):
            start = max(0, match.start() - 300)
            end = min(len(content), match.end() + 300)
            context = content[start:end].encode('ascii', errors='ignore').decode('ascii')
            
            print(f"\n[REDACTED] #{i}:")
            print(f"Context: {context[:400]}")
            
            # Check for emails/URLs
            urls = re.findall(r'https?://[^\s<>"{}|\\^`\[\]]+', context, re.IGNORECASE)
            emails = re.findall(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', context)
            
            if urls:
                print(f"   URLs: {urls}")
            if emails:
                print(f"   Emails: {emails}")

# ============================================================================
# SUMMARY
# ============================================================================
print("\n" + "=" * 80)
print("SUMMARY")
print("=" * 80)
print("\nChecked all files for submission instructions")
print("Look for any URLs, emails, or instructions above!")

try:
    wb.close()
except:
    pass

print("\n" + "=" * 80)

