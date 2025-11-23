#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
COMPREHENSIVE SEARCH - Find submission instructions in puzzle logic
Check EVERYTHING systematically
"""

import os
import re
import openpyxl
import binascii
import base64

print("=" * 80)
print("COMPREHENSIVE SEARCH - FIND SUBMISSION INSTRUCTIONS")
print("=" * 80)

xlsx_file = "Northern Forest Disappearances - 2024.xlsx"
wb = openpyxl.load_workbook(xlsx_file)

all_findings = []

# ============================================================================
# 1. CHECK ALL CELLS IN ALL SHEETS FOR SUBMISSION KEYWORDS
# ============================================================================
print("\n" + "=" * 80)
print("1. CHECKING ALL CELLS FOR SUBMISSION KEYWORDS")
print("=" * 80)

keywords = ['submit', 'send', 'email', 'contact', 'where', 'how', 'form', 'link', 'url', 
            'instruction', 'submission', 'send to', 'email to', 'contact', 'road leads']

for sheet_name in wb.sheetnames:
    ws = wb[sheet_name]
    
    for row in ws.iter_rows():
        for cell in row:
            if cell.value:
                cell_value = str(cell.value).lower()
                
                # Check for keywords
                found_keywords = [kw for kw in keywords if kw in cell_value]
                if found_keywords:
                    # Check if it's not just a header or label
                    if len(str(cell.value)) > 15:  # Substantial content
                        print(f"\n*** {sheet_name} - {cell.coordinate}:")
                        print(f"   Keywords: {found_keywords}")
                        print(f"   Content: {str(cell.value)[:200]}")
                        
                        # Check if it contains URL/email
                        urls = re.findall(r'https?://[^\s<>"{}|\\^`\[\]]+', str(cell.value), re.IGNORECASE)
                        emails = re.findall(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', str(cell.value))
                        
                        if urls:
                            print(f"   *** URLS: {urls} ***")
                            all_findings.append(('url', urls[0], f'{sheet_name}_{cell.coordinate}'))
                        if emails:
                            print(f"   *** EMAILS: {emails} ***")
                            all_findings.append(('email', emails[0], f'{sheet_name}_{cell.coordinate}'))

# ============================================================================
# 2. DECODE ALL HEX IN CAMERA RECOVERY - COMPLETE ANALYSIS
# ============================================================================
print("\n" + "=" * 80)
print("2. COMPLETE CAMERA RECOVERY ANALYSIS")
print("=" * 80)

ws = wb["Camera Recovery"]

print("\nAll rows in Camera Recovery:")
for row_num in range(1, 25):
    cell = ws.cell(row=row_num, column=2)  # Column B
    if cell.value:
        value = str(cell.value)
        print(f"\nB{row_num}: {value[:150]}...")
        
        # Extract ALL hex patterns
        hex_patterns = re.findall(r'([0-9A-Fa-f]{20,})', value)
        
        for hex_str in hex_patterns:
            even_hex = hex_str[:len(hex_str)//2*2]
            if len(even_hex) >= 20:
                try:
                    decoded = binascii.unhexlify(even_hex).decode('utf-8', errors='ignore')
                    
                    # Look for submission keywords
                    if any(kw in decoded.lower() for kw in ['submit', 'send', 'email', 'contact', 'where', 'how', 'form']):
                        print(f"  *** HEX DECODED: {decoded[:300]} ***")
                        
                        urls = re.findall(r'https?://[^\s<>"{}|\\^`\[\]]+', decoded, re.IGNORECASE)
                        emails = re.findall(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', decoded)
                        
                        if urls:
                            print(f"    *** URLS: {urls} ***")
                            all_findings.append(('url', urls[0], f'camera_recovery_B{row_num}'))
                        if emails:
                            print(f"    *** EMAILS: {emails} ***")
                            all_findings.append(('email', emails[0], f'camera_recovery_B{row_num}'))
                except:
                    pass

# ============================================================================
# 3. CHECK REFERENCE NUMBER D3N - ALL INTERPRETATIONS
# ============================================================================
print("\n" + "=" * 80)
print("3. CHECKING D3N - ALL POSSIBILITIES")
print("=" * 80)

ref_num = "H1D-D17-D29-D38-D3N_"
print(f"Reference: {ref_num}")

# D3N could mean:
# 1. Row 3, Column N (already checked - nothing)
# 2. D3 + N = Row 3, Column D + Column N?
# 3. D3N as hex?
# 4. D3N as code?

print("\nTrying D3N as hex:")
d3n_hex = ''.join([c for c in 'D3N' if c in '0123456789abcdefABCDEF'])
if d3n_hex:
    try:
        decoded = binascii.unhexlify(d3n_hex).decode('utf-8', errors='ignore')
        print(f"  D3N hex decoded: {decoded}")
    except:
        pass

# Check Row 3, Column D AND Column N together
print("\nChecking Row 3, Column D and N together:")
for sheet_name in wb.sheetnames:
    ws = wb[sheet_name]
    if ws.max_row >= 3:
        cell_d = ws.cell(row=3, column=4)  # Column D
        cell_n = ws.cell(row=3, column=14)  # Column N
        
        if cell_d.value or cell_n.value:
            combined = str(cell_d.value or '') + str(cell_n.value or '')
            if combined:
                print(f"\n  {sheet_name} - D3 + N3: {combined[:100]}")
                
                # Check if hex
                hex_match = re.search(r'([0-9A-Fa-f]{20,})', combined)
                if hex_match:
                    hex_str = hex_match.group(1)
                    even_hex = hex_str[:len(hex_str)//2*2]
                    try:
                        decoded = binascii.unhexlify(even_hex).decode('utf-8', errors='ignore')
                        if 'http' in decoded.lower() or '@' in decoded.lower():
                            print(f"    *** DECODED: {decoded[:200]} ***")
                            
                            urls = re.findall(r'https?://[^\s<>"{}|\\^`\[\]]+', decoded, re.IGNORECASE)
                            emails = re.findall(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', decoded)
                            
                            if urls:
                                print(f"    *** URLS: {urls} ***")
                                all_findings.append(('url', urls[0], f'{sheet_name}_D3N'))
                            if emails:
                                print(f"    *** EMAILS: {emails} ***")
                                all_findings.append(('email', emails[0], f'{sheet_name}_D3N'))
                    except:
                        pass

# ============================================================================
# 4. CHECK IF "thedenisopen" DECODES SOMETHING
# ============================================================================
print("\n" + "=" * 80)
print("4. USING 'thedenisopen' AS KEY TO DECODE")
print("=" * 80)

solution = "thedenisopen"

# Try using it to decode [REDACTED] or other hidden content
print(f"\nSolution: {solution}")

# Check journal [REDACTED] with solution as key
journal_file = "BRN_OBS47_Journal_Kessler_EXTRACTED.txt"
if os.path.exists(journal_file):
    with open(journal_file, 'r', encoding='utf-8', errors='ignore') as f:
        content = f.read()
    
    # Find [REDACTED] section
    redacted_match = re.search(r'(.{100})\[REDACTED\](.{100})', content, re.DOTALL)
    if redacted_match:
        before = redacted_match.group(1)
        after = redacted_match.group(2)
        
        # Try simple substitution cipher with solution
        print("\n[REDACTED] section found")
        print("Trying to decode with 'thedenisopen' as key...")
        
        # Maybe [REDACTED] is actually visible if we use solution?
        # Or maybe it's in the text between "words" and "Day"
        split_match = re.search(r'words[:\s]+(.+?)\s+Day\s+88', content, re.DOTALL | re.IGNORECASE)
        if split_match:
            between = split_match.group(1).strip()
            print(f"\nBetween 'words' and 'Day 88': {between[:200]}...")
            
            # Check if there's hex in between
            hex_match = re.search(r'([0-9A-Fa-f]{20,})', between)
            if hex_match:
                hex_str = hex_match.group(1)
                even_hex = hex_str[:len(hex_str)//2*2]
                try:
                    decoded = binascii.unhexlify(even_hex).decode('utf-8', errors='ignore')
                    print(f"\n  *** HEX IN BETWEEN DECODED: {decoded[:200]} ***")
                    
                    urls = re.findall(r'https?://[^\s<>"{}|\\^`\[\]]+', decoded, re.IGNORECASE)
                    emails = re.findall(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', decoded)
                    
                    if urls:
                        print(f"    *** URLS: {urls} ***")
                        all_findings.append(('url', urls[0], 'journal_redacted'))
                    if emails:
                        print(f"    *** EMAILS: {emails} ***")
                        all_findings.append(('email', emails[0], 'journal_redacted'))
                except:
                    pass

# ============================================================================
# 5. CHECK ALL ROWS IN LIST OF DISAPPEARANCES - COMPLETE
# ============================================================================
print("\n" + "=" * 80)
print("5. CHECKING ALL ROWS IN LIST OF DISAPPEARANCES")
print("=" * 80)

ws = wb["List of Disappearances"]

# Check ALL rows, ALL columns
for row_num in range(1, min(ws.max_row + 1, 50)):
    for col_num in range(1, min(ws.max_column + 1, 20)):
        cell = ws.cell(row=row_num, column=col_num)
        if cell.value:
            value = str(cell.value)
            
            # Check if it's hex
            hex_match = re.match(r'^([0-9A-Fa-f]{30,})$', value)
            if hex_match:
                hex_str = hex_match.group(1)
                even_hex = hex_str[:len(hex_str)//2*2]
                
                if len(even_hex) >= 30:
                    try:
                        decoded = binascii.unhexlify(even_hex).decode('utf-8', errors='ignore')
                        
                        # Look for submission keywords
                        if any(kw in decoded.lower() for kw in ['submit', 'send', 'email', 'contact', 'where', 'how', 'form', 'instruction']):
                            print(f"\n*** {cell.coordinate}:")
                            print(f"   Decoded: {decoded[:300]}")
                            
                            urls = re.findall(r'https?://[^\s<>"{}|\\^`\[\]]+', decoded, re.IGNORECASE)
                            emails = re.findall(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', decoded)
                            
                            if urls:
                                print(f"   *** URLS: {urls} ***")
                                all_findings.append(('url', urls[0], f'list_{cell.coordinate}'))
                            if emails:
                                print(f"   *** EMAILS: {emails} ***")
                                all_findings.append(('email', emails[0], f'list_{cell.coordinate}'))
                    except:
                        pass

# ============================================================================
# 6. CHECK "WHERE THE ROAD LEADS" - FIND COMPLETE ANSWER
# ============================================================================
print("\n" + "=" * 80)
print("6. FINDING COMPLETE ANSWER TO 'WHERE THE ROAD LEADS'")
print("=" * 80)

ws = wb["Camera Recovery"]

# B8: "WHERE THE ROAD LEADS"
# B9: "which road leads" (incomplete)
# Need to find what completes it

print("\nB8: WHERE THE ROAD LEADS")
print("B9: which road leads (incomplete)")

# Check if answer is in nearby cells
for row_num in range(8, 15):
    for col_num in range(1, 10):
        cell = ws.cell(row=row_num, column=col_num)
        if cell.value:
            value = str(cell.value)
            
            # Check if it looks like an answer to "which road leads to..."
            if any(kw in value.lower() for kw in ['@', 'http', 'submit', 'send', 'email', 'form', 'contact']):
                print(f"\n*** B{row_num} (col {col_num}): {value[:200]} ***")
                
                urls = re.findall(r'https?://[^\s<>"{}|\\^`\[\]]+', value, re.IGNORECASE)
                emails = re.findall(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', value)
                
                if urls:
                    print(f"  *** URLS: {urls} ***")
                    all_findings.append(('url', urls[0], f'camera_recovery_B{row_num}'))
                if emails:
                    print(f"  *** EMAILS: {emails} ***")
                    all_findings.append(('email', emails[0], f'camera_recovery_B{row_num}'))

# ============================================================================
# SUMMARY
# ============================================================================
print("\n" + "=" * 80)
print("SUMMARY - ALL FINDINGS")
print("=" * 80)

if all_findings:
    print(f"\n*** FOUND {len(all_findings)} POTENTIAL SUBMISSION LOCATIONS: ***\n")
    
    urls = [f for f in all_findings if f[0] == 'url']
    emails = [f for f in all_findings if f[0] == 'email']
    
    if urls:
        print("URLS:")
        for url in set([u[1] for u in urls]):
            print(f"  -> {url}")
    
    if emails:
        print("\nEMAILS:")
        for email in set([e[1] for e in emails]):
            print(f"  -> {email}")
else:
    print("\nNo submission locations found in puzzle files")

print("\n" + "=" * 80)

wb.close()

