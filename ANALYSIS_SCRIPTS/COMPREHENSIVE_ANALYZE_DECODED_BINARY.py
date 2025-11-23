#!/usr/bin/env python3
"""
Comprehensive analysis of DECODED.txt binary data
Look for: passwords, URLs, submission instructions, hex/base64 patterns
"""

import sys
sys.stdout.reconfigure(encoding='utf-8')

import re
import binascii
import base64
from collections import Counter

def read_binary_file(filepath):
    """Read file as binary"""
    with open(filepath, 'rb') as f:
        return f.read()

def extract_hex_strings(data, min_length=8):
    """Extract and decode hex strings"""
    # Look for hex patterns (at least 8 hex chars)
    text = ''.join(chr(b) if 32 <= b <= 126 else '.' for b in data)
    hex_matches = re.findall(r'[0-9a-fA-F]{' + str(min_length) + ',}', text)
    
    results = []
    for match in hex_matches[:100]:  # Limit to first 100
        try:
            if len(match) % 2 != 0:
                match = '0' + match
            decoded = binascii.unhexlify(match).decode('utf-8', errors='ignore')
            if any(c.isprintable() and c.isalnum() for c in decoded[:50]):
                results.append((match[:60], decoded[:200]))
        except:
            pass
    return results

def extract_base64_strings(data):
    """Extract and decode base64 strings"""
    text = ''.join(chr(b) if 32 <= b <= 126 else '.' for b in data[:50000])  # Limit size
    
    base64_pattern = r'[A-Za-z0-9+/=]{20,}'
    matches = re.findall(base64_pattern, text)
    
    results = []
    for match in matches[:50]:  # Limit to first 50
        try:
            padding = (4 - len(match) % 4) % 4
            match += '=' * padding
            decoded = base64.b64decode(match).decode('utf-8', errors='ignore')
            if any(c.isprintable() and c.isalnum() for c in decoded[:50]):
                results.append((match[:60], decoded[:200]))
        except:
            pass
    return results

def extract_readable_strings(data, min_length=6):
    """Extract readable ASCII strings"""
    strings = []
    current_string = ""
    
    for byte in data:
        if 32 <= byte <= 126:  # Printable ASCII
            current_string += chr(byte)
        else:
            if len(current_string) >= min_length:
                # Check if it's meaningful (not just symbols)
                if any(c.isalnum() for c in current_string):
                    strings.append(current_string)
            current_string = ""
    
    if len(current_string) >= min_length:
        if any(c.isalnum() for c in current_string):
            strings.append(current_string)
    
    return strings

def search_keywords(data):
    """Search for puzzle-related keywords"""
    text = ''.join(chr(b) if 32 <= b <= 126 else ' ' for b in data)
    
    keywords = [
        'password', 'pass', 'submit', 'submission', 'instruction',
        'email', 'form', 'google', 'drive', 'docs',
        'thedenisopen', 'denisopen', 'den', 'open',
        'road', 'ROAD', 'ROAD6120',
        'http', 'https', 'www', 'url', 'link',
        'decode', 'hex', 'base64'
    ]
    
    results = {}
    for keyword in keywords:
        pattern = re.compile(re.escape(keyword), re.IGNORECASE)
        matches = pattern.findall(text)
        if matches:
            # Find context around matches
            positions = [m.start() for m in pattern.finditer(text)]
            contexts = []
            for pos in positions[:5]:  # First 5 matches
                start = max(0, pos - 50)
                end = min(len(text), pos + 50)
                context = text[start:end].replace('\n', ' ').replace('\r', ' ')
                contexts.append(context.strip())
            results[keyword] = contexts
    
    return results

def find_urls(data):
    """Find URLs in the data"""
    text = ''.join(chr(b) if 32 <= b <= 126 else ' ' for b in data)
    
    url_patterns = [
        r'https?://[^\s]+',
        r'www\.[^\s]+',
        r'[a-zA-Z0-9]+\.(com|org|net|edu|gov|io)[^\s]*',
        r'drive\.google\.com/[^\s]+',
        r'docs\.google\.com/[^\s]+'
    ]
    
    urls = []
    for pattern in url_patterns:
        matches = re.findall(pattern, text, re.IGNORECASE)
        urls.extend(matches)
    
    return list(set(urls))[:20]  # Unique URLs, limit to 20

def main():
    print("Reading DECODED.txt as binary...")
    data = read_binary_file("DECODED.txt")
    print(f"File size: {len(data)} bytes")
    
    results = []
    
    # 1. Extract readable strings
    print("\n[1] Extracting readable strings...")
    strings = extract_readable_strings(data, min_length=8)
    # Filter for potentially meaningful strings
    meaningful = [s for s in strings if any(c.isalpha() for c in s) and len(s) >= 8]
    if meaningful:
        results.append("--- Readable Strings (8+ chars) ---")
        results.append("\n".join(meaningful[:50]))  # First 50
    else:
        results.append("--- No meaningful readable strings found ---")
    
    # 2. Search for keywords
    print("\n[2] Searching for keywords...")
    keywords = search_keywords(data)
    if keywords:
        results.append("\n--- Keyword Matches ---")
        for keyword, contexts in keywords.items():
            results.append(f"\n'{keyword}' found:")
            for ctx in contexts:
                results.append(f"  ...{ctx}...")
    else:
        results.append("\n--- No keyword matches found ---")
    
    # 3. Find URLs
    print("\n[3] Finding URLs...")
    urls = find_urls(data)
    if urls:
        results.append("\n--- URLs Found ---")
        for url in urls:
            results.append(f"  {url}")
    else:
        results.append("\n--- No URLs found ---")
    
    # 4. Extract hex strings
    print("\n[4] Extracting hex strings...")
    hex_strings = extract_hex_strings(data, min_length=8)
    if hex_strings:
        results.append("\n--- Hex Strings (decoded) ---")
        for hex_str, decoded in hex_strings[:20]:  # First 20
            results.append(f"Hex: {hex_str}...")
            results.append(f"  Decoded: {decoded[:100]}...")
            results.append("")
    else:
        results.append("\n--- No valid hex strings found ---")
    
    # 5. Extract base64 strings
    print("\n[5] Extracting base64 strings...")
    base64_strings = extract_base64_strings(data)
    if base64_strings:
        results.append("\n--- Base64 Strings (decoded) ---")
        for b64_str, decoded in base64_strings[:20]:  # First 20
            results.append(f"Base64: {b64_str}...")
            results.append(f"  Decoded: {decoded[:100]}...")
            results.append("")
    else:
        results.append("\n--- No valid base64 strings found ---")
    
    # Write results
    output = "\n".join(results)
    output_file = "FINDINGS/DECODED_TEXT_COMPREHENSIVE_ANALYSIS.txt"
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(output)
    
    print(f"\n✓ Analysis complete. Results saved to {output_file}")
    print("\n--- Summary ---")
    print(f"Readable strings: {len(meaningful)} found")
    print(f"Keyword matches: {len(keywords)} keywords found")
    print(f"URLs: {len(urls)} found")
    print(f"Hex strings: {len(hex_strings)} found")
    print(f"Base64 strings: {len(base64_strings)} found")

if __name__ == "__main__":
    main()


