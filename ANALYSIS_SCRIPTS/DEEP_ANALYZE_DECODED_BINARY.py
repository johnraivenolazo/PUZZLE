#!/usr/bin/env python3
"""
Deep analysis of decoded binary data from u8x31u98x11xx12.png
Extract all possible strings, patterns, and clues
"""

import sys
sys.stdout.reconfigure(encoding='utf-8')

import re
import binascii
import struct
from collections import Counter

def extract_all_ascii_strings(data, min_length=4):
    """Extract all ASCII strings from binary data"""
    strings = []
    current_string = ""
    
    for byte in data:
        char = chr(byte) if isinstance(byte, int) else byte
        if 32 <= ord(char) <= 126:  # Printable ASCII
            current_string += char
        else:
            if len(current_string) >= min_length:
                strings.append(current_string)
            current_string = ""
    
    # Don't forget last string
    if len(current_string) >= min_length:
        strings.append(current_string)
    
    return strings

def find_file_signatures(data):
    """Look for file signatures (magic numbers)"""
    signatures = {
        b'\x89PNG': 'PNG image',
        b'\xFF\xD8\xFF': 'JPEG image',
        b'GIF8': 'GIF image',
        b'PK\x03\x04': 'ZIP archive',
        b'%PDF': 'PDF document',
        b'BM': 'BMP image',
        b'RIFF': 'WAV/AVI file',
        b'\x1F\x8B': 'GZIP archive',
        b'PK\x05\x06': 'ZIP archive (end)',
        b'\x50\x4B\x03\x04': 'ZIP archive (alt)',
        b'\x7FELF': 'ELF executable',
        b'MZ': 'Windows executable',
    }
    
    found = []
    data_bytes = data if isinstance(data, bytes) else data.encode('latin-1')
    
    for sig, desc in signatures.items():
        if sig in data_bytes:
            pos = data_bytes.find(sig)
            found.append((desc, pos))
    
    return found

def extract_words_from_text(text):
    """Extract potential words/phrases"""
    # Look for sequences that might be words
    # Patterns: all lowercase, all uppercase, mixed case words
    patterns = [
        r'[a-z]{3,}',  # lowercase words
        r'[A-Z]{2,}',  # uppercase words/abbreviations
        r'[A-Z][a-z]+',  # Capitalized words
        r'[a-zA-Z0-9_]{5,}',  # Alphanumeric identifiers
    ]
    
    words = set()
    for pattern in patterns:
        matches = re.findall(pattern, text)
        words.update(matches)
    
    return sorted(list(words), key=len, reverse=True)[:100]  # Top 100 by length

def analyze_byte_frequency(data):
    """Analyze byte frequency to detect patterns"""
    data_bytes = data if isinstance(data, bytes) else data.encode('latin-1')
    
    # Get byte frequency
    freq = Counter(data_bytes[:10000])  # First 10KB
    
    # Find most common bytes
    most_common = freq.most_common(20)
    
    return most_common

def search_for_puzzle_keywords_in_binary(data):
    """Search for puzzle keywords in binary data"""
    keywords = [
        b'password', b'PASSWORD', b'Password',
        b'submit', b'SUBMIT', b'Submit',
        b'instruction', b'INSTRUCTION', b'Instruction',
        b'thedenisopen', b'THEDENISOPEN', b'TheDenIsOpen',
        b'den', b'DEN', b'Den',
        b'road', b'ROAD', b'Road',
        b'form', b'FORM', b'Form',
        b'google', b'GOOGLE', b'Google',
        b'drive', b'DRIVE', b'Drive',
        b'http', b'HTTP', b'Http',
        b'https', b'HTTPS', b'Https',
        b'solution', b'SOLUTION', b'Solution',
        b'answer', b'ANSWER', b'Answer',
        b'code', b'CODE', b'Code',
    ]
    
    found = {}
    data_bytes = data if isinstance(data, bytes) else data.encode('latin-1', errors='ignore')
    
    for keyword in keywords:
        positions = []
        start = 0
        while True:
            pos = data_bytes.find(keyword, start)
            if pos == -1:
                break
            positions.append(pos)
            start = pos + 1
        
        if positions:
            found[keyword.decode('ascii', errors='ignore')] = positions[:10]  # First 10 occurrences
    
    return found

def extract_potential_urls_from_binary(data):
    """Extract potential URLs from binary"""
    data_bytes = data if isinstance(data, bytes) else data.encode('latin-1', errors='ignore')
    
    # Convert to string for regex
    try:
        text = data_bytes.decode('utf-8', errors='ignore')
    except:
        text = data_bytes.decode('latin-1', errors='ignore')
    
    # Look for URL-like patterns
    url_patterns = [
        r'https?://[^\s\x00-\x1f<>"{}|\\^`\[\]]{10,}',
        r'www\.[^\s\x00-\x1f<>"{}|\\^`\[\]]{10,}',
        r'[a-zA-Z0-9.-]+\.(com|org|net|edu|gov|io|co|uk|de|fr|jp)[^\s\x00-\x1f]*',
        r'drive\.google\.com/[^\s\x00-\x1f]{10,}',
        r'docs\.google\.com/[^\s\x00-\x1f]{10,}',
    ]
    
    urls = set()
    for pattern in url_patterns:
        matches = re.findall(pattern, text, re.IGNORECASE)
        urls.update(matches)
    
    return list(urls)

def main():
    print("=" * 80)
    print("DEEP ANALYSIS OF DECODED BINARY DATA")
    print("=" * 80)
    
    # Read the file as binary first
    with open('DECODED.txt', 'rb') as f:
        binary_data = f.read()
    
    print(f"\nFile size: {len(binary_data)} bytes")
    
    # Try to decode as text
    text_encodings = ['utf-8', 'latin-1', 'cp1252', 'ascii']
    text = None
    
    for encoding in text_encodings:
        try:
            text = binary_data.decode(encoding, errors='ignore')
            print(f"Decoded as {encoding}: {len(text)} characters")
            break
        except:
            pass
    
    if not text:
        text = binary_data.decode('latin-1', errors='ignore')
    
    print("\n" + "=" * 80)
    print("1. SEARCHING FOR KEYWORDS IN BINARY")
    print("=" * 80)
    keywords_found = search_for_puzzle_keywords_in_binary(binary_data)
    if keywords_found:
        for keyword, positions in keywords_found.items():
            print(f"\n[{keyword.upper()}] Found at positions: {positions[:10]}")
            # Show context around first occurrence
            if positions:
                pos = positions[0]
                start = max(0, pos - 30)
                end = min(len(binary_data), pos + len(keyword) + 30)
                context = binary_data[start:end]
                try:
                    print(f"  Context: {context.decode('utf-8', errors='ignore')}")
                except:
                    print(f"  Context (hex): {context.hex()}")
    else:
        print("No puzzle keywords found in binary data")
    
    print("\n" + "=" * 80)
    print("2. EXTRACTING ALL ASCII STRINGS (length >= 4)")
    print("=" * 80)
    ascii_strings = extract_all_ascii_strings(binary_data, min_length=4)
    if ascii_strings:
        print(f"Found {len(ascii_strings)} ASCII strings")
        print("\nLongest ASCII strings:")
        # Sort by length
        ascii_strings_sorted = sorted(set(ascii_strings), key=len, reverse=True)[:50]
        for i, s in enumerate(ascii_strings_sorted, 1):
            if len(s.strip()) > 3:  # Skip very short strings
                print(f"  {i}. [{len(s)} chars] {s[:100]}")
    else:
        print("No ASCII strings found")
    
    print("\n" + "=" * 80)
    print("3. EXTRACTING POTENTIAL WORDS/PHRASES")
    print("=" * 80)
    words = extract_words_from_text(text)
    if words:
        print(f"Found {len(words)} potential words/phrases:")
        # Show interesting ones (not too short, not all numbers)
        interesting = [w for w in words if len(w) >= 5 and not w.isdigit()][:30]
        for i, word in enumerate(interesting, 1):
            print(f"  {i}. {word}")
    else:
        print("No words/phrases found")
    
    print("\n" + "=" * 80)
    print("4. LOOKING FOR FILE SIGNATURES")
    print("=" * 80)
    signatures = find_file_signatures(binary_data)
    if signatures:
        print(f"Found {len(signatures)} file signatures:")
        for desc, pos in signatures:
            print(f"  - {desc} at position {pos}")
    else:
        print("No file signatures found")
    
    print("\n" + "=" * 80)
    print("5. EXTRACTING POTENTIAL URLS")
    print("=" * 80)
    urls = extract_potential_urls_from_binary(binary_data)
    if urls:
        print(f"Found {len(urls)} potential URLs:")
        for url in urls[:20]:
            print(f"  - {url}")
    else:
        print("No URLs found")
    
    print("\n" + "=" * 80)
    print("6. BYTE FREQUENCY ANALYSIS (first 10KB)")
    print("=" * 80)
    byte_freq = analyze_byte_frequency(binary_data)
    print("Most common bytes:")
    for byte_val, count in byte_freq[:20]:
        char = chr(byte_val) if 32 <= byte_val <= 126 else f'\\x{byte_val:02x}'
        print(f"  {char:4} (0x{byte_val:02x}): {count} occurrences")
    
    print("\n" + "=" * 80)
    print("7. SEARCHING FOR COMMON PATTERNS")
    print("=" * 80)
    
    # Look for patterns like "ROAD", "DEN", etc. in various forms
    patterns_to_search = [
        (b'ROAD6120', 'Password ROAD6120'),
        (b'road6120', 'password road6120'),
        (b'ROAD', 'ROAD'),
        (b'DEN', 'DEN'),
        (b'thedenisopen', 'thedenisopen'),
        (b'THEDENISOPEN', 'THEDENISOPEN'),
        (b'F89E9HWEFLKJ32', 'ZIP filename'),
        (b'H1D-D17-D29-D38-D3N', 'Reference number'),
        (b'elquilatan', 'Email'),
        (b'neu.edu.ph', 'Email domain'),
    ]
    
    patterns_found = []
    for pattern, desc in patterns_to_search:
        if pattern in binary_data:
            pos = binary_data.find(pattern)
            patterns_found.append((desc, pos))
            print(f"  ✓ Found '{desc}' at position {pos}")
    
    if not patterns_found:
        print("  No known puzzle patterns found")
    
    print("\n" + "=" * 80)
    print("ANALYSIS COMPLETE")
    print("=" * 80)
    print("\nSummary:")
    print(f"  - File size: {len(binary_data)} bytes")
    print(f"  - ASCII strings found: {len(ascii_strings) if ascii_strings else 0}")
    print(f"  - Keywords found: {len(keywords_found)}")
    print(f"  - URLs found: {len(urls)}")
    print(f"  - File signatures: {len(signatures)}")
    print(f"  - Puzzle patterns: {len(patterns_found)}")

if __name__ == "__main__":
    main()


