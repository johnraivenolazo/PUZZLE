#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
COMPLETE EXTRACTION OF [REDACTED] SECTION
Check everything: PDF annotations, DOCX hidden text, raw binary, decoding attempts
"""

import os
import re
import binascii
import base64
from pathlib import Path

def decode_hex(hex_str):
    try:
        hex_clean = hex_str.replace(' ', '').replace('0x', '').replace('0X', '')
        if len(hex_clean) % 2 != 0:
            return None
        decoded = binascii.unhexlify(hex_clean)
        return decoded.decode('utf-8', errors='ignore')
    except:
        return None

def decode_base64(b64_str):
    try:
        padding = len(b64_str) % 4
        if padding:
            b64_str += '=' * (4 - padding)
        decoded = binascii.a2b_base64(b64_str)
        return decoded.decode('utf-8', errors='ignore')
    except:
        return None

def simple_xor_decrypt(text, key):
    """Try XOR decryption with key"""
    try:
        result = []
        key_bytes = key.encode('utf-8')
        for i, char in enumerate(text):
            result.append(chr(ord(char) ^ key_bytes[i % len(key_bytes)]))
        return ''.join(result)
    except:
        return None

print("=" * 80)
print("COMPLETE [REDACTED] EXTRACTION - ALL METHODS")
print("=" * 80)

# Method 1: Check text file
print("\n" + "=" * 80)
print("METHOD 1: TEXT FILE ANALYSIS")
print("=" * 80)

journal_txt = "BRN_OBS47_Journal_Kessler_EXTRACTED.txt"
if os.path.exists(journal_txt):
    with open(journal_txt, 'r', encoding='utf-8', errors='ignore') as f:
        content = f.read()
    
    # Find [REDACTED] location
    redacted_pattern = r"there's something hidden in the split between words:\s*\[REDACTED\]"
    match = re.search(redacted_pattern, content, re.IGNORECASE)
    
    if match:
        start = match.start()
        end = match.end()
        
        print(f"\nFound [REDACTED] at position {start} to {end}")
        
        # Get context (200 chars before and after)
        context_start = max(0, start - 200)
        context_end = min(len(content), end + 200)
        context = content[context_start:context_end]
        
        print(f"\nFull context:")
        print(context)
        
        # Extract what's literally between "words:" and "Day"
        between_match = re.search(r"words:\s*(.*?)\s*Day", content, re.IGNORECASE | re.DOTALL)
        if between_match:
            between_text = between_match.group(1)
            print(f"\nWhat's literally between 'words:' and 'Day':")
            print(f"Raw: {repr(between_text)}")
            print(f"Text: '{between_text}'")
            print(f"Length: {len(between_text)} characters")
            print(f"Characters: {[ord(c) for c in between_text[:20]]}")
        
        # Check raw binary at that location
        with open(journal_txt, 'rb') as f:
            raw_bytes = f.read()
            redacted_bytes = raw_bytes[start:end]
            print(f"\nRaw bytes at [REDACTED] location:")
            print(f"Hex: {redacted_bytes.hex()}")
            print(f"Decoded (UTF-8): {redacted_bytes.decode('utf-8', errors='ignore')}")

# Method 2: Try using "thedenisopen" as key
print("\n" + "=" * 80)
print("METHOD 2: DECRYPT WITH 'thedenisopen' KEY")
print("=" * 80)

if os.path.exists(journal_txt):
    with open(journal_txt, 'r', encoding='utf-8', errors='ignore') as f:
        content = f.read()
    
    # Find the area around [REDACTED]
    redacted_match = re.search(r"there's something hidden in the split between words:\s*\[REDACTED\]\s*Day", content, re.IGNORECASE | re.DOTALL)
    
    if redacted_match:
        # Get text around [REDACTED] (including spaces before and after)
        start = redacted_match.start()
        end = redacted_match.end()
        area_text = content[start:end]
        
        # Try XOR with "thedenisopen"
        key = "thedenisopen"
        decrypted = simple_xor_decrypt(area_text, key)
        if decrypted:
            print(f"\nXOR decrypted with 'thedenisopen':")
            print(decrypted[:200])
            
            # Check for URLs/emails in decrypted
            urls = re.findall(r'https?://[^\s<>"{}|\\^`\[\]]+', decrypted)
            emails = re.findall(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b', decrypted)
            if urls:
                print(f"\n[FOUND URLS IN DECRYPTED]: {urls}")
            if emails:
                print(f"\n[FOUND EMAILS IN DECRYPTED]: {emails}")

# Method 3: Check PDF annotations
print("\n" + "=" * 80)
print("METHOD 3: PDF ANNOTATIONS CHECK")
print("=" * 80)

pdf_file = "BRN_OBS47_Journal_Kessler.pdf"
if os.path.exists(pdf_file):
    try:
        import PyPDF2
        with open(pdf_file, 'rb') as f:
            pdf_reader = PyPDF2.PdfReader(f)
            
            print(f"\nPDF has {len(pdf_reader.pages)} pages")
            
            # Check each page for annotations
            for page_num, page in enumerate(pdf_reader.pages, 1):
                if '/Annots' in page:
                    annots = page['/Annots']
                    print(f"\nPage {page_num} has {len(annots)} annotations")
                    for annot in annots:
                        annot_obj = annot.get_object()
                        if '/Contents' in annot_obj:
                            content = annot_obj['/Contents']
                            if '[REDACTED]' in str(content) or 'REDACTED' in str(content):
                                print(f"\n[FOUND ANNOTATION WITH REDACTED]:")
                                print(content)
                else:
                    print(f"Page {page_num}: No annotations")
    except Exception as e:
        print(f"Could not check PDF annotations: {e}")
        print("Trying with pdfplumber...")
        
        try:
            import pdfplumber
            with pdfplumber.open(pdf_file) as pdf:
                for page_num, page in enumerate(pdf.pages, 1):
                    # Check for annotations
                    if page.annots:
                        print(f"\nPage {page_num} has annotations: {page.annots}")
                    # Extract text and check if [REDACTED] is visible
                    text = page.extract_text()
                    if text and '[REDACTED]' in text:
                        # Get context around [REDACTED]
                        redacted_pos = text.find('[REDACTED]')
                        context = text[max(0, redacted_pos-100):min(len(text), redacted_pos+100)]
                        print(f"\nPage {page_num} - Context around [REDACTED]:")
                        print(context)
        except Exception as e:
            print(f"Could not use pdfplumber: {e}")

# Method 4: Check DOCX hidden text/comments
print("\n" + "=" * 80)
print("METHOD 4: DOCX HIDDEN TEXT/COMMENTS CHECK")
print("=" * 80)

docx_file = "BRN_OBS47_Journal_Kessler.docx"
if os.path.exists(docx_file):
    try:
        from docx import Document
        doc = Document(docx_file)
        
        print("\nChecking DOCX for hidden text and comments...")
        
        # Check all paragraphs
        for para in doc.paragraphs:
            text = para.text
            if '[REDACTED]' in text or 'REDACTED' in text:
                print(f"\nFound [REDACTED] in paragraph:")
                print(text[:200])
                
                # Check for hidden text (white color)
                for run in para.runs:
                    if run.text.strip():
                        # Check if text is hidden (white font or hidden formatting)
                        if hasattr(run.font, 'color') and run.font.color:
                            print(f"  Run text: '{run.text[:50]}' - Color: {run.font.color}")
        
        # Check comments
        if hasattr(doc, 'comments') and doc.comments:
            print(f"\nDocument has {len(doc.comments)} comments")
            for comment in doc.comments:
                print(f"  Comment: {comment.text[:100]}")
        
        # Check document properties
        props = doc.core_properties
        print(f"\nDocument properties:")
        print(f"  Title: {props.title}")
        print(f"  Subject: {props.subject}")
        print(f"  Comments: {props.comments}")
        
    except Exception as e:
        print(f"Could not check DOCX: {e}")

# Method 5: Extract words before and after [REDACTED]
print("\n" + "=" * 80)
print("METHOD 5: EXTRACT WORDS AROUND [REDACTED]")
print("=" * 80)

if os.path.exists(journal_txt):
    with open(journal_txt, 'r', encoding='utf-8', errors='ignore') as f:
        content = f.read()
    
    # Find [REDACTED]
    redacted_pos = content.find('[REDACTED]')
    if redacted_pos > 0:
        # Get words before [REDACTED]
        before_text = content[max(0, redacted_pos-500):redacted_pos]
        words_before = re.findall(r'\b\w+\b', before_text)
        last_5_words = words_before[-5:] if len(words_before) >= 5 else words_before
        
        # Get words after [REDACTED]
        after_text = content[redacted_pos:min(len(content), redacted_pos+500)]
        words_after = re.findall(r'\b\w+\b', after_text)
        first_5_words = words_after[5:10] if len(words_after) >= 10 else words_after[5:]
        
        print(f"\nLast 5 words before [REDACTED]: {last_5_words}")
        print(f"First 5 words after [REDACTED]: {first_5_words}")
        
        # Try combining them
        combined = ''.join(last_5_words) + ''.join(first_5_words)
        print(f"\nCombined: {combined}")
        
        # Check if it forms a URL/email
        urls = re.findall(r'https?://[^\s<>"{}|\\^`\[\]]+', combined)
        emails = re.findall(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b', combined)
        if urls:
            print(f"[MIGHT BE URL]: {urls}")
        if emails:
            print(f"[MIGHT BE EMAIL]: {emails}")

# Method 6: Check if [REDACTED] is actually spaces/whitespace with hidden data
print("\n" + "=" * 80)
print("METHOD 6: CHECK FOR HIDDEN DATA IN WHITESPACE")
print("=" * 80)

if os.path.exists(journal_txt):
    with open(journal_txt, 'rb') as f:
        raw_content = f.read()
    
    # Find [REDACTED] in raw bytes
    redacted_bytes = b'[REDACTED]'
    pos = raw_content.find(redacted_bytes)
    
    if pos > 0:
        # Check 50 bytes before and after [REDACTED]
        check_start = max(0, pos - 50)
        check_end = min(len(raw_content), pos + len(redacted_bytes) + 50)
        check_area = raw_content[check_start:check_end]
        
        print(f"\nRaw bytes around [REDACTED]:")
        print(f"Hex: {check_area.hex()}")
        
        # Look for non-printable characters that might hide data
        for i, byte in enumerate(check_area):
            if byte < 32 or byte > 126:  # Non-printable
                if byte not in [9, 10, 13]:  # Not tab, newline, carriage return
                    print(f"  Non-printable byte at position {i}: {hex(byte)}")

print("\n" + "=" * 80)
print("ANALYSIS COMPLETE")
print("=" * 80)

