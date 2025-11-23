#!/usr/bin/env python3
"""
FIND ALL SUBMISSION EMAILS AND LINKS
Search all files for email addresses, submission links, or instructions
"""

import os
import re

print("=" * 80)
print("FINDING ALL SUBMISSION EMAILS AND LINKS")
print("=" * 80)

# Files that might contain submission info
important_files = [
    "BRN_OBS47_Journal_Kessler.pdf",
    "BRN_OBS47_Journal_Kessler.docx",
    "Northern Forest Disappearances - 2024.xlsx",
    "Northern Forest Disappearances - 2024.pdf",
    "incident_notes.txt",
    "footage_index.csv",
    "FINAL_CODE.txt",
]

print("\nChecking important files for submission emails/links...\n")

all_emails = set()
all_urls = set()
submission_keywords = []

for file_path in important_files:
    if os.path.exists(file_path):
        print(f"\n{'='*80}")
        print(f"FILE: {file_path}")
        print("="*80)
        
        try:
            if file_path.endswith('.pdf'):
                # Skip PDF for now - need special library
                print("  (PDF - skipping for now)")
                continue
            
            with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                content = f.read()
            
            # Find email addresses
            emails = re.findall(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', content, re.IGNORECASE)
            if emails:
                print(f"\n  EMAILS FOUND:")
                for email in set(emails):
                    print(f"    -> {email}")
                    all_emails.add(email)
            
            # Find URLs
            urls = re.findall(r'https?://[^\s<>"{}|\\^`\[\]]+', content, re.IGNORECASE)
            if urls:
                print(f"\n  URLS FOUND:")
                for url in set(urls):
                    print(f"    -> {url}")
                    all_urls.add(url)
            
            # Find submission keywords with context
            keywords = ['submit', 'submission', 'email', 'send to', 'contact', 'send', 'ipasa']
            for keyword in keywords:
                matches = re.finditer(rf'.{{0,50}}{re.escape(keyword)}.{{0,50}}', content, re.IGNORECASE)
                for match in matches:
                    context = match.group(0)
                    if any(word in context.lower() for word in ['thedenisopen', 'solution', 'answer', 'code']):
                        print(f"\n  SUBMISSION KEYWORD FOUND ({keyword}):")
                        print(f"    -> {context.strip()[:150]}")
                        submission_keywords.append(context.strip())
        
        except Exception as e:
            print(f"  Error reading file: {e}")

# Check all markdown files
print("\n" + "=" * 80)
print("CHECKING ALL MARKDOWN FILES")
print("=" * 80)

for root, dirs, files in os.walk('.'):
    for file in files:
        if file.endswith('.md'):
            filepath = os.path.join(root, file)
            try:
                with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
                    content = f.read()
                
                # Look for email addresses
                emails = re.findall(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', content, re.IGNORECASE)
                if emails:
                    for email in set(emails):
                        if email.lower() not in ['johnraiven.olazo@neu.edu.ph']:  # Skip your own email
                            if email not in all_emails:
                                print(f"\n{filepath}:")
                                print(f"  -> {email}")
                                all_emails.add(email)
                
                # Look for neu.edu.ph emails specifically
                neu_emails = re.findall(r'[a-zA-Z0-9._%+-]+@neu\.edu\.ph', content, re.IGNORECASE)
                if neu_emails:
                    for email in set(neu_emails):
                        if email.lower() != 'johnraiven.olazo@neu.edu.ph':
                            print(f"\n{filepath}:")
                            print(f"  NEU EMAIL: -> {email}")
                            all_emails.add(email)
            
            except:
                pass

# Summary
print("\n" + "=" * 80)
print("SUMMARY - ALL FOUND EMAILS")
print("=" * 80)

if all_emails:
    print(f"\nFound {len(all_emails)} unique email addresses:")
    for email in sorted(all_emails):
        if 'neu.edu.ph' in email.lower():
            print(f"  *** {email} *** (NEU - POSSIBLE SUBMISSION EMAIL!)")
        else:
            print(f"  -> {email}")
else:
    print("\nNo email addresses found in files")

print("\n" + "=" * 80)
print("POSSIBLE SUBMISSION LOCATIONS")
print("=" * 80)

print("""
1. CHECK ALL FILES IN GOOGLE DRIVE FOLDER
   -> Maybe there's a file with submission instructions
   -> Or a file that contains submission email/link

2. CHECK PROFESSOR EMAIL
   -> Maybe submit directly to professor
   -> Check if there's a professor email in any file

3. CHECK IF "thedenisopen" SHOULD BE SUBMITTED VIA:
   -> Email to professor
   -> Different form/link
   -> Comment on Google Drive folder
   -> Reply to form confirmation email

4. CHECK JOURNAL FOR SUBMISSION INSTRUCTIONS
   -> Re-read journal carefully
   -> Check for hidden submission email/link

5. ASK PROFESSOR DIRECTLY
   -> "Sir, I solved it. Answer is 'thedenisopen'"
   -> "Where should I submit this?"
""")

print("\n" + "=" * 80)

