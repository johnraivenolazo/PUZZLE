#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
EXTRACT PDF ANNOTATIONS DETAILED
Pages 1 and 2 have annotations - these might contain [REDACTED] content!
"""

import sys

pdf_file = "BRN_OBS47_Journal_Kessler.pdf"

print("=" * 80)
print("EXTRACTING PDF ANNOTATIONS - DETAILED")
print("=" * 80)

# Try PyPDF2 first
try:
    import PyPDF2
    print("\nUsing PyPDF2...")
    
    with open(pdf_file, 'rb') as f:
        pdf_reader = PyPDF2.PdfReader(f)
        
        print(f"\nPDF has {len(pdf_reader.pages)} pages")
        
        for page_num, page in enumerate(pdf_reader.pages, 1):
            print(f"\n{'=' * 80}")
            print(f"PAGE {page_num}")
            print(f"{'=' * 80}")
            
            if '/Annots' in page:
                annots = page['/Annots']
                print(f"\nPage {page_num} has {len(annots)} annotations:")
                
                for i, annot in enumerate(annots, 1):
                    try:
                        annot_obj = annot.get_object()
                        print(f"\n  Annotation #{i}:")
                        
                        # Get all annotation properties
                        for key in annot_obj:
                            try:
                                value = annot_obj[key]
                                # Convert IndirectObject to actual object
                                if hasattr(value, 'get_object'):
                                    value = value.get_object()
                                
                                print(f"    {key}: {value}")
                            except Exception as e:
                                print(f"    {key}: [Error reading: {e}]")
                        
                        # Specifically check Contents
                        if '/Contents' in annot_obj:
                            content = annot_obj['/Contents']
                            if hasattr(content, 'get_object'):
                                content = content.get_object()
                            print(f"\n    [CONTENTS]: {content}")
                        
                        # Check Subj (subject)
                        if '/Subj' in annot_obj:
                            subj = annot_obj['/Subj']
                            if hasattr(subj, 'get_object'):
                                subj = subj.get_object()
                            print(f"\n    [SUBJECT]: {subj}")
                        
                        # Check T (title)
                        if '/T' in annot_obj:
                            title = annot_obj['/T']
                            if hasattr(title, 'get_object'):
                                title = title.get_object()
                            print(f"\n    [TITLE]: {title}")
                        
                        # Check Popup
                        if '/Popup' in annot_obj:
                            popup = annot_obj['/Popup']
                            if hasattr(popup, 'get_object'):
                                popup = popup.get_object()
                                if '/Contents' in popup:
                                    popup_content = popup['/Contents']
                                    if hasattr(popup_content, 'get_object'):
                                        popup_content = popup_content.get_object()
                                    print(f"\n    [POPUP CONTENTS]: {popup_content}")
                    except Exception as e:
                        print(f"  Error reading annotation #{i}: {e}")
            else:
                print(f"  No annotations on page {page_num}")
    
    print("\n" + "=" * 80)
    
except Exception as e:
    print(f"PyPDF2 error: {e}")
    print("\nTrying pdfplumber...")
    
    try:
        import pdfplumber
        with pdfplumber.open(pdf_file) as pdf:
            print(f"\nPDF has {len(pdf.pages)} pages")
            
            for page_num, page in enumerate(pdf.pages, 1):
                print(f"\n{'=' * 80}")
                print(f"PAGE {page_num}")
                print(f"{'=' * 80}")
                
                # Extract annotations
                if hasattr(page, 'annots') and page.annots:
                    print(f"\nPage {page_num} annotations:")
                    for i, annot in enumerate(page.annots, 1):
                        print(f"\n  Annotation #{i}:")
                        print(f"    {annot}")
                        
                        # Try to get text content
                        if 'contents' in annot:
                            print(f"    [CONTENTS]: {annot['contents']}")
                        if 'subject' in annot:
                            print(f"    [SUBJECT]: {annot['subject']}")
                
                # Also extract text and check for [REDACTED]
                text = page.extract_text()
                if text and ('[REDACTED]' in text or 'REDACTED' in text):
                    redacted_pos = text.find('[REDACTED]')
                    if redacted_pos < 0:
                        redacted_pos = text.find('REDACTED')
                    context = text[max(0, redacted_pos-200):min(len(text), redacted_pos+200)]
                    print(f"\n  [REDACTED] context in text:")
                    print(f"    {context}")
    except Exception as e:
        print(f"pdfplumber error: {e}")

print("\n" + "=" * 80)
print("ANNOTATION EXTRACTION COMPLETE")
print("=" * 80)

