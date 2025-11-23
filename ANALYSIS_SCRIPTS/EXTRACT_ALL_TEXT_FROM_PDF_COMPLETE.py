#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
EXTRACT ALL TEXT FROM PDF - Check for hidden URLs, emails, patterns
"""

import PyPDF2
import re
import base64

pdf_file = "BRN_OBS47_Journal_Kessler.pdf"

print("=" * 80)
print("EXTRACTING ALL TEXT FROM PDF - NO STONE UNTURNED")
print("=" * 80)

urls_found = []
emails_found = []
patterns_found = []

with open(pdf_file, 'rb') as f:
    pdf_reader = PyPDF2.PdfReader(f)
    
    print(f"\nPDF has {len(pdf_reader.pages)} pages\n")
    
    # Extract text from all pages
    for page_num, page in enumerate(pdf_reader.pages, 1):
        print("=" * 80)
        print(f"PAGE {page_num} - TEXT EXTRACTION")
        print("=" * 80)
        
        try:
            text = page.extract_text()
            
            if text:
                print(f"\nText length: {len(text)} characters\n")
                
                # Check for URLs
                urls = re.findall(r'https?://[^\s<>"{}|\\^`\[\]]+', text)
                if urls:
                    print(f"URLs found in text:")
                    for url in urls:
                        print(f"  {url}")
                        urls_found.append({'page': page_num, 'type': 'text', 'url': url})
                
                # Check for emails
                emails = re.findall(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b', text)
                if emails:
                    print(f"Emails found in text:")
                    for email in emails:
                        print(f"  {email}")
                        emails_found.append({'page': page_num, 'type': 'text', 'email': email})
                
                # Check for Google Drive links (incomplete)
                drive_links = re.findall(r'drive\.google\.com/[^\s<>"{}|\\^`\[\]]+', text, re.IGNORECASE)
                if drive_links:
                    print(f"Google Drive links found:")
                    for link in drive_links:
                        print(f"  {link}")
                        urls_found.append({'page': page_num, 'type': 'text', 'url': f'https://{link}'})
                
                # Check for folder IDs
                folder_ids = re.findall(r'[a-zA-Z0-9_-]{20,}', text)
                if folder_ids:
                    print(f"\nPotential folder/file IDs found:")
                    for fid in folder_ids:
                        if len(fid) >= 20:  # Google Drive IDs are usually long
                            print(f"  {fid}")
                
                # Check for base64-looking strings
                base64_pattern = re.findall(r'[A-Za-z0-9+/]{20,}={0,2}', text)
                if base64_pattern:
                    print(f"\nPotential base64 strings found:")
                    for b64 in base64_pattern[:10]:  # Limit output
                        if len(b64) >= 20:
                            try:
                                decoded = base64.b64decode(b64 + '==')
                                decoded_str = decoded.decode('utf-8', errors='ignore')
                                if decoded_str.isprintable():
                                    print(f"  {b64} -> {decoded_str[:50]}")
                            except:
                                pass
                
                # Check for hex strings
                hex_pattern = re.findall(r'[0-9a-fA-F]{20,}', text)
                if hex_pattern:
                    print(f"\nPotential hex strings found:")
                    for hex_str in hex_pattern[:10]:  # Limit output
                        if len(hex_str) >= 20 and len(hex_str) % 2 == 0:
                            try:
                                decoded = bytes.fromhex(hex_str)
                                decoded_str = decoded.decode('utf-8', errors='ignore')
                                if decoded_str.isprintable():
                                    print(f"  {hex_str[:50]}... -> {decoded_str[:50]}")
                            except:
                                pass
                
                # Print first 500 chars of text for manual inspection
                print(f"\nFirst 500 characters of text:")
                print(text[:500])
                print("...")
                
            else:
                print("  No text found")
        
        except Exception as e:
            print(f"  Error extracting text: {e}")

# Summary
print("\n" + "=" * 80)
print("COMPLETE SUMMARY")
print("=" * 80)

print(f"\nTotal URLs found: {len(urls_found)}")
for url_info in urls_found:
    print(f"  Page {url_info['page']}: {url_info['url']}")

print(f"\nTotal emails found: {len(emails_found)}")
for email_info in emails_found:
    print(f"  Page {email_info['page']}: {email_info['email']}")

print("\n" + "=" * 80)
print("TEXT EXTRACTION COMPLETE")
print("=" * 80)

