#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
EXTRACT PDF ANNOTATIONS - Find submission links!
"""

import os
import pdfplumber
import re

print("=" * 80)
print("EXTRACTING PDF ANNOTATIONS - FIND SUBMISSION LINKS!")
print("=" * 80)

pdf_file = "BRN_OBS47_Journal_Kessler.pdf"

if not os.path.exists(pdf_file):
    print(f"ERROR: PDF not found: {pdf_file}")
    exit()

print(f"\nOpening PDF: {pdf_file}\n")

all_links = []

with pdfplumber.open(pdf_file) as pdf:
    print(f"Total pages: {len(pdf.pages)}\n")
    
    for page_num, page in enumerate(pdf.pages):
        print(f"{'='*80}")
        print(f"PAGE {page_num + 1}")
        print(f"{'='*80}")
        
        # Extract text
        text = page.extract_text()
        if text:
            # Look for URLs in text
            urls = re.findall(r'https?://[^\s<>"{}|\\^`\[\]]+', text, re.IGNORECASE)
            if urls:
                print(f"\n*** URLS IN TEXT: ***")
                for url in urls:
                    print(f"   -> {url}")
                    all_links.append(('text', url, page_num + 1))
            
            # Look for emails
            emails = re.findall(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', text)
            if emails:
                print(f"\n*** EMAILS IN TEXT: ***")
                for email in emails:
                    print(f"   -> {email}")
                    all_links.append(('email', email, page_num + 1))
        
        # Check annotations
        if hasattr(page, 'annots') and page.annots:
            print(f"\n*** PAGE {page_num + 1} HAS {len(page.annots)} ANNOTATIONS ***")
            
            for i, annot in enumerate(page.annots, 1):
                print(f"\n  Annotation #{i}:")
                print(f"    Type: {annot.get('Subtype', 'Unknown')}")
                
                # Check for URI
                if 'A' in annot:
                    action = annot['A']
                    if 'URI' in action:
                        uri = action['URI']
                        print(f"    *** URI: {uri} ***")
                        all_links.append(('annotation_uri', uri, page_num + 1))
                    
                    if 'S' in action:
                        print(f"    Action: {action['S']}")
                
                # Check for link destination
                if 'Dest' in annot:
                    print(f"    Destination: {annot['Dest']}")
                
                # Check for border
                if 'Rect' in annot:
                    print(f"    Position: {annot['Rect']}")
        
        # Check for hyperlinks in text
        if text and ('http' in text.lower() or '@' in text):
            print(f"\n*** HYPERLINK KEYWORDS FOUND IN TEXT ***")
            # Extract context around URLs/emails
            for match in re.finditer(r'https?://[^\s<>"{}|\\^`\[\]]+|[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', text, re.IGNORECASE):
                start = max(0, match.start() - 50)
                end = min(len(text), match.end() + 50)
                context = text[start:end]
                print(f"   Context: {context}")

print(f"\n{'='*80}")
print("SUMMARY - ALL LINKS FOUND")
print(f"{'='*80}\n")

if all_links:
    print(f"*** FOUND {len(all_links)} LINKS/EMAILS: ***\n")
    for i, (type_link, value, page) in enumerate(all_links, 1):
        print(f"{i}. {type_link.upper()}: {value}")
        print(f"   Page: {page}\n")
    
    # Filter for Google links
    google_links = [link for link in all_links if 'google' in link[1].lower()]
    if google_links:
        print(f"\n*** GOOGLE LINKS ({len(google_links)}): ***\n")
        for link in google_links:
            print(f"   -> {link[1]}")
    
    # Filter for emails
    emails = [link for link in all_links if link[0] == 'email']
    if emails:
        print(f"\n*** EMAILS ({len(emails)}): ***\n")
        for email in emails:
            print(f"   -> {email[1]}")
else:
    print("No links or emails found in PDF")

print(f"\n{'='*80}")

