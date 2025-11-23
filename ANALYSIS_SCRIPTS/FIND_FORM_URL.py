#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
FIND THE ORIGINAL FORM URL FROM QR CODE
That might be where to submit "thedenisopen"
"""

import os
import re

print("=" * 80)
print("FINDING ORIGINAL FORM URL")
print("=" * 80)

# Check all text files for form URLs
print("\n1. CHECKING TEXT FILES FOR FORM URLS:")

text_files = [
    "FINAL_CODE.txt",
    "HIDDEN_GOOGLE_DOCS_LINK.txt",
    "HIDDEN_GOOGLE_DRIVE_FOLDER_LINK.txt",
    "COMPLETE_PUZZLE_PATH_TO_GOOGLE_DOCS.md",
    "FINAL_SOLUTION_THEDENISOPEN.md",
]

for txt_file in text_files:
    if os.path.exists(txt_file):
        with open(txt_file, 'r', encoding='utf-8', errors='ignore') as f:
            content = f.read()
        
        # Look for form URLs
        form_urls = re.findall(r'https?://[^\s<>"{}|\\^`\[\]]*forms[^\s<>"{}|\\^`\[\]]*', content, re.IGNORECASE)
        if form_urls:
            print(f"\n*** {txt_file}:")
            for url in set(form_urls):
                print(f"   -> {url}")

# Check markdown files
print("\n2. CHECKING MARKDOWN FILES:")

md_files = [
    "FORM_SUBMISSION_GUIDE.md",
    "GOOGLE_FORMS_RESEARCH_ANALYSIS.md",
    "SUBMIT_THEDENISOPEN_NOW.md",
]

for md_file in md_files:
    if os.path.exists(md_file):
        with open(md_file, 'r', encoding='utf-8', errors='ignore') as f:
            content = f.read()
        
        form_urls = re.findall(r'https?://[^\s<>"{}|\\^`\[\]]*forms[^\s<>"{}|\\^`\[\]]*', content, re.IGNORECASE)
        if form_urls:
            print(f"\n*** {md_file}:")
            for url in set(form_urls):
                print(f"   -> {url}")

# Check if QR code was decoded
print("\n3. CHECKING FOR QR CODE DECODING:")

# Look for any QR code related files
qr_files = [f for f in os.listdir('.') if 'qr' in f.lower()]
if qr_files:
    print(f"\nQR code related files: {qr_files}")

print("\n" + "=" * 80)
print("CONCLUSION:")
print("=" * 80)

print("""
The original Google Form URL from QR code is where we started.
That form gave us the reference number.

Maybe:
- That form IS where to submit "thedenisopen"
- We need to submit/edit the form with "thedenisopen"
- Instructions appear after correct submission

OR

Maybe the submission is simply:
- Submit "thedenisopen" to the original form
- The form URL from QR code is the submission location
""")

print("\n" + "=" * 80)

