#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CHECK EVERYTHING - Comments, Hyperlinks, Hidden Data
NO STONE UNTURNED!
"""

import os
import re
import openpyxl
import binascii

print("=" * 80)
print("CHECKING EVERYTHING - COMMENTS, HYPERLINKS, HIDDEN DATA")
print("=" * 80)

xlsx_file = "Northern Forest Disappearances - 2024.xlsx"
wb = openpyxl.load_workbook(xlsx_file)

all_findings = []

# ============================================================================
# 1. CHECK ALL COMMENTS IN SPREADSHEET
# ============================================================================
print("\n" + "=" * 80)
print("1. CHECKING ALL COMMENTS")
print("=" * 80)

for sheet_name in wb.sheetnames:
    ws = wb[sheet_name]
    
    print(f"\n{sheet_name}:")
    
    # Check comments
    if hasattr(ws, 'cell_comments'):
        for cell_coord, comment in ws.cell_comments.items():
            if comment:
                comment_text = comment.text
                print(f"\n  *** COMMENT IN {cell_coord}: {comment_text[:300]} ***")
                
                # Check for URLs/emails
                urls = re.findall(r'https?://[^\s<>"{}|\\^`\[\]]+', comment_text, re.IGNORECASE)
                emails = re.findall(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', comment_text)
                
                if urls:
                    for url in urls:
                        print(f"    *** URL IN COMMENT: {url} ***")
                        all_findings.append(('url', url, f'{sheet_name}_{cell_coord}_comment'))
                if emails:
                    for email in emails:
                        print(f"    *** EMAIL IN COMMENT: {email} ***")
                        all_findings.append(('email', email, f'{sheet_name}_{cell_coord}_comment'))
    
    # Check each cell for comments
    for row in ws.iter_rows():
        for cell in row:
            if cell.comment:
                comment_text = cell.comment.text
                print(f"\n  {cell.coordinate} COMMENT: {comment_text[:200]}")
                
                urls = re.findall(r'https?://[^\s<>"{}|\\^`\[\]]+', comment_text, re.IGNORECASE)
                emails = re.findall(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', comment_text)
                
                if urls:
                    for url in urls:
                        all_findings.append(('url', url, f'{sheet_name}_{cell.coordinate}_comment'))
                if emails:
                    for email in emails:
                        all_findings.append(('email', email, f'{sheet_name}_{cell.coordinate}_comment'))

# ============================================================================
# 2. CHECK ALL HYPERLINKS
# ============================================================================
print("\n" + "=" * 80)
print("2. CHECKING ALL HYPERLINKS")
print("=" * 80)

for sheet_name in wb.sheetnames:
    ws = wb[sheet_name]
    
    print(f"\n{sheet_name}:")
    
    # Check hyperlinks
    if hasattr(ws, 'hyperlinks'):
        for link in ws.hyperlinks:
            if link.target:
                print(f"\n  *** HYPERLINK: {link.target} ***")
                if 'http' in link.target.lower():
                    all_findings.append(('url', link.target, f'{sheet_name}_hyperlink'))
    
    # Check each cell for hyperlinks
    for row in ws.iter_rows():
        for cell in row:
            if cell.hyperlink:
                print(f"\n  {cell.coordinate} HYPERLINK: {cell.hyperlink.target}")
                if 'http' in str(cell.hyperlink.target).lower():
                    all_findings.append(('url', cell.hyperlink.target, f'{sheet_name}_{cell.coordinate}_hyperlink'))

# ============================================================================
# 3. CHECK ALL CELLS - EVEN IF THEY LOOK EMPTY
# ============================================================================
print("\n" + "=" * 80)
print("3. CHECKING ALL CELLS - COMPLETE SCAN")
print("=" * 80)

for sheet_name in wb.sheetnames:
    ws = wb[sheet_name]
    
    print(f"\n{sheet_name} - Checking all cells:")
    
    for row_num in range(1, min(ws.max_row + 1, 50)):
        for col_num in range(1, min(ws.max_column + 1, 20)):
            cell = ws.cell(row=row_num, column=col_num)
            
            # Check value
            if cell.value:
                value = str(cell.value)
                
                # Look for any URL/email pattern
                urls = re.findall(r'https?://[^\s<>"{}|\\^`\[\]]+', value, re.IGNORECASE)
                emails = re.findall(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', value)
                
                if urls:
                    for url in urls:
                        if url not in ['https://youtube.com/', 'https://drive.google.com/file/d/1Oea5K']:
                            print(f"\n  *** {cell.coordinate} URL: {url} ***")
                            all_findings.append(('url', url, f'{sheet_name}_{cell.coordinate}'))
                if emails:
                    for email in emails:
                        print(f"\n  *** {cell.coordinate} EMAIL: {email} ***")
                        all_findings.append(('email', email, f'{sheet_name}_{cell.coordinate}'))
                
                # Check if hex (even short ones)
                hex_match = re.match(r'^([0-9A-Fa-f]{10,})$', value)
                if hex_match:
                    hex_str = hex_match.group(1)
                    even_hex = hex_str[:len(hex_str)//2*2]
                    if len(even_hex) >= 10:
                        try:
                            decoded = binascii.unhexlify(even_hex).decode('utf-8', errors='ignore')
                            if any(kw in decoded.lower() for kw in ['submit', 'send', 'email', 'http', '@', 'form', 'contact', 'instruction']):
                                print(f"\n  *** {cell.coordinate} HEX: {decoded[:200]} ***")
                                
                                urls = re.findall(r'https?://[^\s<>"{}|\\^`\[\]]+', decoded, re.IGNORECASE)
                                emails = re.findall(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', decoded)
                                
                                if urls:
                                    for url in urls:
                                        all_findings.append(('url', url, f'{sheet_name}_{cell.coordinate}_hex'))
                                if emails:
                                    for email in emails:
                                        all_findings.append(('email', email, f'{sheet_name}_{cell.coordinate}_hex'))
                        except:
                            pass

# ============================================================================
# 4. CHECK CAMERA RECOVERY - ALL ROWS, ALL COLUMNS
# ============================================================================
print("\n" + "=" * 80)
print("4. CAMERA RECOVERY - COMPLETE CHECK")
print("=" * 80)

ws = wb["Camera Recovery"]

print("\nChecking ALL rows and columns:")

for row_num in range(1, ws.max_row + 1):
    for col_num in range(1, ws.max_column + 1):
        cell = ws.cell(row=row_num, column=col_num)
        
        if cell.value:
            value = str(cell.value)
            
            # Check for any submission keywords
            if any(kw in value.lower() for kw in ['submit', 'send', 'email', 'contact', 'where', 'how', 'instruction', 'form']):
                print(f"\n  B{row_num} (col {col_num}): {value[:200]}")
                
                urls = re.findall(r'https?://[^\s<>"{}|\\^`\[\]]+', value, re.IGNORECASE)
                emails = re.findall(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', value)
                
                if urls:
                    for url in urls:
                        all_findings.append(('url', url, f'camera_recovery_B{row_num}'))
                if emails:
                    for email in emails:
                        all_findings.append(('email', email, f'camera_recovery_B{row_num}'))

# ============================================================================
# SUMMARY
# ============================================================================
print("\n" + "=" * 80)
print("SUMMARY - ALL FINDINGS")
print("=" * 80)

if all_findings:
    print(f"\n*** FOUND {len(all_findings)} ITEMS: ***\n")
    
    urls = [f for f in all_findings if f[0] == 'url']
    emails = [f for f in all_findings if f[0] == 'email']
    
    if urls:
        print("URLS:")
        unique_urls = set([u[1] for u in urls])
        for url in unique_urls:
            sources = [u[2] for u in urls if u[1] == url]
            print(f"  -> {url}")
            print(f"     Sources: {', '.join(set(sources))}\n")
    
    if emails:
        print("EMAILS:")
        unique_emails = set([e[1] for e in emails])
        for email in unique_emails:
            sources = [e[2] for e in emails if e[1] == email]
            print(f"  -> {email}")
            print(f"     Sources: {', '.join(set(sources))}\n")
else:
    print("\nNo new URLs or emails found in comments/hyperlinks")

print("\n" + "=" * 80)

wb.close()

