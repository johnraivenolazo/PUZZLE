#!/usr/bin/env python3
"""
COMPLETE SUBMISSION SEARCH
Check ALL possible locations for submission instructions
"""

import os
import re

print("=" * 80)
print("COMPLETE SUBMISSION SEARCH")
print("=" * 80)

# Check all markdown files for submission info
markdown_files = [
    "FINAL_WHERE_TO_SUBMIT.md",
    "FINAL_SOLUTION_THEDENISOPEN.md",
    "FORM_SUBMISSION_GUIDE.md",
    "CONFIRMED_FORM_NOT_FOR_SUBMISSION.md",
    "QR_CODE_IS_RED_HERRING.md",
]

print("\nChecking markdown files for submission clues...")

for md_file in markdown_files:
    if os.path.exists(md_file):
        with open(md_file, 'r', encoding='utf-8', errors='ignore') as f:
            content = f.read()
            
            # Look for URLs
            urls = re.findall(r'https?://[^\s<>"{}|\\^`\[\]]+', content, re.IGNORECASE)
            if urls:
                print(f"\n{md_file} - URLs found:")
                for url in set(urls):
                    if 'google' in url.lower() or 'submit' in url.lower() or 'form' in url.lower():
                        print(f"  -> {url}")
            
            # Look for email addresses
            emails = re.findall(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', content)
            if emails:
                print(f"\n{md_file} - Emails found:")
                for email in set(emails):
                    print(f"  -> {email}")

# Check HIDDEN_GOOGLE_DRIVE_FOLDER_LINK.txt
hidden_link_file = "HIDDEN_GOOGLE_DRIVE_FOLDER_LINK.txt"
if os.path.exists(hidden_link_file):
    print(f"\n{hidden_link_file}:")
    with open(hidden_link_file, 'r', encoding='utf-8', errors='ignore') as f:
        content = f.read()
        print(f"  -> {content.strip()}")

# Check all text files for submission keywords
print("\n" + "=" * 80)
print("SEARCHING ALL FILES FOR SUBMISSION KEYWORDS")
print("=" * 80)

keywords = ['submit', 'submission', 'email', 'send', 'where to', 'submit to', 'thedenisopen', 'solution']

for root, dirs, files in os.walk('.'):
    # Skip hidden directories
    dirs[:] = [d for d in dirs if not d.startswith('.')]
    
    for file in files:
        if file.endswith(('.txt', '.md', '.py')):
            filepath = os.path.join(root, file)
            try:
                with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
                    content = f.read()
                    for keyword in keywords:
                        if keyword.lower() in content.lower():
                            # Find context
                            lines = content.split('\n')
                            for i, line in enumerate(lines):
                                if keyword.lower() in line.lower():
                                    print(f"\n{filepath} - Line {i+1}:")
                                    print(f"  -> {line.strip()[:150]}")
                                    break
            except:
                pass

print("\n" + "=" * 80)
print("SUMMARY")
print("=" * 80)
print("\nChecked all files for submission clues")
print("Check output above for URLs, emails, or instructions")

