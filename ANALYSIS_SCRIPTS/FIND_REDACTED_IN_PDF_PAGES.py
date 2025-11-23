#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
FIND [REDACTED] IN PDF PAGES
Check which page has [REDACTED] and extract everything around it
"""

import re

try:
    import PyPDF2
    
    pdf_file = "BRN_OBS47_Journal_Kessler.pdf"
    
    print("=" * 80)
    print("FINDING [REDACTED] IN PDF PAGES")
    print("=" * 80)
    
    with open(pdf_file, 'rb') as f:
        pdf_reader = PyPDF2.PdfReader(f)
        
        print(f"\nPDF has {len(pdf_reader.pages)} pages\n")
        
        for page_num, page in enumerate(pdf_reader.pages, 1):
            try:
                text = page.extract_text()
                
                if text:
                    # Check if [REDACTED] is in this page
                    if '[REDACTED]' in text or 'REDACTED' in text.upper():
                        print(f"{'=' * 80}")
                        print(f"PAGE {page_num} - [REDACTED] FOUND!")
                        print(f"{'=' * 80}\n")
                        
                        # Find position of [REDACTED]
                        redacted_pos = text.find('[REDACTED]')
                        if redacted_pos < 0:
                            redacted_pos = text.upper().find('REDACTED')
                        
                        if redacted_pos >= 0:
                            # Get context (500 chars before and after)
                            context_start = max(0, redacted_pos - 500)
                            context_end = min(len(text), redacted_pos + 500)
                            context = text[context_start:context_end]
                            
                            print(f"Context around [REDACTED]:")
                            print(context)
                            print()
                            
                            # Try to extract what's between "words:" and "Day"
                            between_match = re.search(r'words:\s*(.*?)\s*Day', text, re.IGNORECASE | re.DOTALL)
                            if between_match:
                                between_text = between_match.group(1)
                                print(f"\nWhat's between 'words:' and 'Day':")
                                print(f"Raw: {repr(between_text)}")
                                print(f"Text: '{between_text}'")
                                
                                # Check if it's not just [REDACTED]
                                if between_text.strip() != '[REDACTED]':
                                    print(f"\n[IMPORTANT] Found something other than just [REDACTED]!")
                                
                        # Extract full page text
                        print(f"\n{'=' * 80}")
                        print(f"FULL PAGE {page_num} TEXT:")
                        print(f"{'=' * 80}\n")
                        print(text[:2000])  # First 2000 chars
                        print()
                    
                    # Also check if page contains Day 84
                    if 'Day 84' in text or 'Day84' in text:
                        print(f"\nPAGE {page_num} contains Day 84:")
                        day84_pos = text.find('Day 84')
                        if day84_pos < 0:
                            day84_pos = text.find('Day84')
                        
                        if day84_pos >= 0:
                            # Extract Day 84 section
                            day84_section = text[day84_pos:min(len(text), day84_pos + 1000)]
                            print(day84_section)
                            print()
            except Exception as e:
                print(f"Error reading page {page_num}: {e}")
    
    print("=" * 80)
    print("ANALYSIS COMPLETE")
    print("=" * 80)
    
except Exception as e:
    print(f"Error: {e}")

