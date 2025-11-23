#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
FINAL COMPLETE ANALYSIS - Check EVERYTHING one last time
Find submission instructions!
"""

import os
import re
import binascii
import openpyxl
from PIL import Image
import numpy as np

print("=" * 80)
print("FINAL COMPLETE ANALYSIS - FIND SUBMISSION INSTRUCTIONS!")
print("=" * 80)

all_findings = []

# ============================================================================
# 1. CHECK IF INCOMPLETE URL ACTUALLY WORKS
# ============================================================================
print("\n" + "=" * 80)
print("1. CHECKING INCOMPLETE URL - MIGHT BE COMPLETE!")
print("=" * 80)

incomplete_url = "https://drive.google.com/file/d/1Oea5K"
print(f"\nTrying URL: {incomplete_url}")
print(f"Note: This URL might actually be complete!")
print(f"Google Drive file IDs can be short")
print(f"\n*** TRY ACCESSING THIS URL: {incomplete_url} ***")
all_findings.append(('url', incomplete_url, 'row17_might_be_complete'))

# ============================================================================
# 2. CHECK ALL ROWS IN LIST OF DISAPPEARANCES FOR URLS
# ============================================================================
print("\n" + "=" * 80)
print("2. CHECKING ALL ROWS IN LIST OF DISAPPEARANCES")
print("=" * 80)

xlsx_file = "Northern Forest Disappearances - 2024.xlsx"
wb = openpyxl.load_workbook(xlsx_file)
ws = wb["List of Disappearances"]

print("\nChecking Rows 1-30, Column E (Reference No.)...")

for row_num in range(1, 31):
    cell = ws[f'E{row_num}']
    if cell.value:
        value = str(cell.value).strip()
        
        # Check if hex
        hex_match = re.match(r'^([0-9A-Fa-f]+)$', value)
        if hex_match:
            hex_str = hex_match.group(1)
            even_hex = hex_str[:len(hex_str)//2*2]
            
            if len(even_hex) >= 20:
                try:
                    decoded = binascii.unhexlify(even_hex).decode('utf-8', errors='ignore')
                    
                    # Look for Google links
                    if 'drive.google.com' in decoded.lower() or 'docs.google.com' in decoded.lower() or 'forms.google.com' in decoded.lower():
                        urls = re.findall(r'https?://[^\s<>"{}|\\^`\[\]]+', decoded, re.IGNORECASE)
                        if urls:
                            print(f"\n*** ROW {row_num}: {urls[0]} ***")
                            all_findings.append(('url', urls[0], f'row{row_num}'))
                except:
                    pass

# ============================================================================
# 3. CHECK CAMERA RECOVERY - ALL ROWS FOR COMPLETE MESSAGE
# ============================================================================
print("\n" + "=" * 80)
print("3. CHECKING CAMERA RECOVERY - ALL ROWS")
print("=" * 80)

ws = wb["Camera Recovery"]

# Get all hex data from Camera Recovery
all_hex_data = []

for row_num in range(1, 20):
    cell = ws[f'B{row_num}']
    if cell.value:
        value = str(cell.value).encode('ascii', errors='ignore').decode('ascii')
        hex_match = re.search(r'([0-9A-Fa-f]{30,})', value)
        if hex_match:
            all_hex_data.append((row_num, hex_match.group(1)))

print(f"\nFound {len(all_hex_data)} rows with hex data")

# Try combining all hex
if all_hex_data:
    combined_hex = ''.join([hex_data[1] for hex_data in all_hex_data])
    even_hex = combined_hex[:len(combined_hex)//2*2]
    
    if len(even_hex) >= 50:
        try:
            decoded = binascii.unhexlify(even_hex).decode('utf-8', errors='ignore')
            
            # Look for URLs/emails
            urls = re.findall(r'https?://[^\s<>"{}|\\^`\[\]]{20,}', decoded, re.IGNORECASE)
            emails = re.findall(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', decoded)
            
            if urls:
                print(f"\n*** URLS IN COMBINED CAMERA RECOVERY: ***")
                for url in urls:
                    print(f"   -> {url}")
                    all_findings.append(('url', url, 'camera_recovery_combined'))
            
            if emails:
                print(f"\n*** EMAILS IN COMBINED CAMERA RECOVERY: ***")
                for email in emails:
                    print(f"   -> {email}")
                    all_findings.append(('email', email, 'camera_recovery_combined'))
            
            # Check if completes "which road leads"
            if 'which road leads to' in decoded.lower():
                match = re.search(r'which road leads to\s*(.+)', decoded, re.IGNORECASE)
                if match:
                    answer = match.group(1).strip()
                    print(f"\n*** COMPLETE ANSWER: 'which road leads to {answer}' ***")
                    all_findings.append(('answer', answer, 'camera_recovery_combined'))
        except:
            pass

# ============================================================================
# 4. CHECK ALL SHEETS FOR ANY GOOGLE LINKS
# ============================================================================
print("\n" + "=" * 80)
print("4. CHECKING ALL SHEETS FOR GOOGLE LINKS")
print("=" * 80)

for sheet_name in wb.sheetnames:
    ws = wb[sheet_name]
    
    for row in ws.iter_rows():
        for cell in row:
            if cell.value:
                cell_value = str(cell.value)
                
                # Direct Google links
                if 'drive.google.com' in cell_value.lower() or 'docs.google.com' in cell_value.lower() or 'forms.google.com' in cell_value.lower():
                    urls = re.findall(r'https?://[^\s<>"{}|\\^`\[\]]+', cell_value, re.IGNORECASE)
                    if urls:
                        print(f"\n*** GOOGLE LINK IN {sheet_name} - {cell.coordinate}: {urls[0]} ***")
                        all_findings.append(('url', urls[0], f'{sheet_name}_{cell.coordinate}'))

# ============================================================================
# SUMMARY
# ============================================================================
print("\n" + "=" * 80)
print("FINAL SUMMARY - ALL FINDINGS")
print("=" * 80)

if all_findings:
    print(f"\n*** FOUND {len(all_findings)} POTENTIAL SUBMISSION LOCATIONS: ***\n")
    
    # Group by type
    urls = [f for f in all_findings if f[0] == 'url']
    emails = [f for f in all_findings if f[0] == 'email']
    answers = [f for f in all_findings if f[0] == 'answer']
    
    if urls:
        print(f"URLS ({len(urls)}):")
        for url in urls:
            print(f"  -> {url[1]}")
            print(f"     Location: {url[2]}\n")
    
    if emails:
        print(f"EMAILS ({len(emails)}):")
        for email in emails:
            print(f"  -> {email[1]}")
            print(f"     Location: {email[2]}\n")
    
    if answers:
        print(f"ANSWERS ({len(answers)}):")
        for answer in answers:
            print(f"  -> {answer[1]}")
            print(f"     Location: {answer[2]}\n")
else:
    print("\nNo URLs or emails found")

print("\n" + "=" * 80)
print("RECOMMENDED ACTION:")
print("=" * 80)

if all_findings:
    print("\n1. Try accessing the URLs found above")
    print("2. Check Google Drive files for submission instructions")
    print("3. If URLs don't work, submit 'thedenisopen' to form")
else:
    print("\n1. Submit 'thedenisopen' to the Campus Experience Feedback Survey")
    print("2. Put 'thedenisopen' in 'Which campus facility' field")
    print("3. Submit and check confirmation page for instructions")
    print("4. The instructions should appear once puzzle is solved correctly!")

print("\n" + "=" * 80)

wb.close()

