#!/usr/bin/env python3
"""
Analyze decoded text from u8x31u98x11xx12.png
Extract passwords, URLs, codes, submission instructions
"""

import sys
sys.stdout.reconfigure(encoding='utf-8')

import re
import binascii
import base64
from urllib.parse import unquote

def extract_hex_strings(text):
    """Extract hex-encoded strings"""
    hex_patterns = []
    
    # Look for hex strings (2 or more hex chars)
    hex_matches = re.findall(r'[0-9a-fA-F]{4,}', text)
    for match in hex_matches[:50]:  # Limit to first 50 to avoid spam
        try:
            decoded = binascii.unhexlify(match).decode('utf-8', errors='ignore')
            if any(c.isprintable() and c.isascii() for c in decoded):
                hex_patterns.append((match[:50], decoded[:200]))
        except:
            pass
    
    return hex_patterns

def extract_base64_strings(text):
    """Extract base64-encoded strings"""
    b64_patterns = []
    
    # Look for base64-like strings
    b64_matches = re.findall(r'[A-Za-z0-9+/]{20,}={0,2}', text)
    for match in b64_matches[:50]:
        try:
            decoded = base64.b64decode(match).decode('utf-8', errors='ignore')
            if any(c.isprintable() and c.isascii() for c in decoded):
                b64_patterns.append((match[:50], decoded[:200]))
        except:
            pass
    
    return b64_patterns

def extract_readable_strings(text):
    """Extract readable ASCII strings"""
    readable = []
    
    # Look for sequences of printable ASCII characters
    ascii_matches = re.findall(r'[ -~]{10,}', text)
    for match in ascii_matches[:100]:
        # Filter out common binary patterns
        if not all(ord(c) < 32 or ord(c) > 126 for c in match[:10]):
            readable.append(match[:200])
    
    return readable

def search_keywords(text):
    """Search for puzzle-related keywords"""
    keywords = {
        'password': [],
        'submit': [],
        'instruction': [],
        'email': [],
        'url': [],
        'http': [],
        'drive.google': [],
        'docs.google': [],
        'code': [],
        'solution': [],
        'answer': [],
        'thedenisopen': [],
        'den': [],
        'road': [],
        'form': [],
    }
    
    text_lower = text.lower()
    for keyword in keywords.keys():
        pattern = re.compile(keyword, re.IGNORECASE)
        matches = pattern.findall(text)
        if matches:
            # Get context around matches
            for match in pattern.finditer(text):
                start = max(0, match.start() - 50)
                end = min(len(text), match.end() + 50)
                context = text[start:end]
                keywords[keyword].append(context)
    
    return keywords

def extract_urls(text):
    """Extract URLs"""
    urls = []
    
    # Look for http/https URLs
    url_pattern = re.compile(r'https?://[^\s<>"{}|\\^`\[\]]+', re.IGNORECASE)
    urls = url_pattern.findall(text)
    
    return urls

def extract_google_drive_ids(text):
    """Extract Google Drive file/folder IDs"""
    drive_ids = []
    
    # Google Drive file ID pattern (11 chars after /file/d/)
    file_pattern = re.compile(r'/file/d/([a-zA-Z0-9_-]{11,})', re.IGNORECASE)
    folder_pattern = re.compile(r'/drive/folders/([a-zA-Z0-9_-]{11,})', re.IGNORECASE)
    
    file_ids = file_pattern.findall(text)
    folder_ids = folder_pattern.findall(text)
    
    drive_ids.extend([('file', fid) for fid in file_ids])
    drive_ids.extend([('folder', fid) for fid in folder_ids])
    
    return drive_ids

def main():
    print("=" * 80)
    print("ANALYZING DECODED TEXT FROM u8x31u98x11xx12.png")
    print("=" * 80)
    
    # Read the decoded text file
    with open('DECODED.txt', 'rb') as f:
        raw_data = f.read()
    
    # Try different encodings
    text_variants = []
    encodings = ['utf-8', 'latin-1', 'cp1252', 'ascii']
    
    for encoding in encodings:
        try:
            text = raw_data.decode(encoding, errors='ignore')
            text_variants.append((encoding, text))
        except:
            pass
    
    # Use UTF-8 as primary
    if text_variants:
        encoding, text = text_variants[0]
        print(f"\nUsing encoding: {encoding}")
        print(f"Text length: {len(text)} characters")
    else:
        # Fallback: treat as binary
        text = raw_data.decode('latin-1', errors='ignore')
        print(f"\nUsing fallback encoding: latin-1")
        print(f"Data length: {len(text)} characters")
    
    print("\n" + "=" * 80)
    print("1. SEARCHING FOR KEYWORDS")
    print("=" * 80)
    keywords = search_keywords(text)
    for keyword, matches in keywords.items():
        if matches:
            print(f"\n[{keyword.upper()}] Found {len(matches)} matches:")
            for i, match in enumerate(matches[:5], 1):  # Show first 5
                print(f"  {i}. ...{match}...")
    
    print("\n" + "=" * 80)
    print("2. EXTRACTING URLs")
    print("=" * 80)
    urls = extract_urls(text)
    if urls:
        print(f"Found {len(urls)} URLs:")
        for url in urls[:20]:  # Show first 20
            print(f"  - {url}")
    else:
        print("No URLs found")
    
    print("\n" + "=" * 80)
    print("3. EXTRACTING GOOGLE DRIVE IDs")
    print("=" * 80)
    drive_ids = extract_google_drive_ids(text)
    if drive_ids:
        print(f"Found {len(drive_ids)} Google Drive IDs:")
        for drive_type, drive_id in drive_ids[:20]:
            print(f"  - {drive_type}: {drive_id}")
    else:
        print("No Google Drive IDs found")
    
    print("\n" + "=" * 80)
    print("4. EXTRACTING HEX-ENCODED STRINGS")
    print("=" * 80)
    hex_strings = extract_hex_strings(text)
    if hex_strings:
        print(f"Found {len(hex_strings)} hex-encoded strings:")
        for hex_str, decoded in hex_strings[:20]:
            print(f"  Hex: {hex_str}...")
            print(f"  Decoded: {decoded[:100]}...")
            print()
    else:
        print("No hex-encoded strings found")
    
    print("\n" + "=" * 80)
    print("5. EXTRACTING BASE64-ENCODED STRINGS")
    print("=" * 80)
    b64_strings = extract_base64_strings(text)
    if b64_strings:
        print(f"Found {len(b64_strings)} base64-encoded strings:")
        for b64_str, decoded in b64_strings[:20]:
            print(f"  Base64: {b64_str}...")
            print(f"  Decoded: {decoded[:100]}...")
            print()
    else:
        print("No base64-encoded strings found")
    
    print("\n" + "=" * 80)
    print("6. EXTRACTING READABLE STRINGS")
    print("=" * 80)
    readable = extract_readable_strings(text)
    if readable:
        print(f"Found {len(readable)} readable strings:")
        for i, string in enumerate(readable[:50], 1):  # Show first 50
            if len(string.strip()) > 5:  # Only show meaningful strings
                print(f"  {i}. {string[:150]}")
    else:
        print("No readable strings found")
    
    print("\n" + "=" * 80)
    print("7. ANALYZING FILE CONTENT TYPE")
    print("=" * 80)
    
    # Check if this looks like binary data
    non_printable = sum(1 for c in text[:1000] if not c.isprintable() and c != '\n' and c != '\r' and c != '\t')
    if non_printable > 500:
        print("Content appears to be binary/encoded data")
        print(f"Non-printable characters in first 1000 chars: {non_printable}/1000")
        print("\nRecommendation: This may need binary extraction methods")
        print("Consider:")
        print("  - Extracting specific byte ranges")
        print("  - Analyzing bit patterns")
        print("  - Checking for file headers/signatures")
    else:
        print("Content appears to be mostly text")
    
    print("\n" + "=" * 80)
    print("ANALYSIS COMPLETE")
    print("=" * 80)

if __name__ == "__main__":
    main()


