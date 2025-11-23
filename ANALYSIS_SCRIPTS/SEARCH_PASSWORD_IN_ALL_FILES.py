#!/usr/bin/env python3
"""
Search for F89E9HWEFLKJ32 password in all puzzle files
Check spreadsheet, journal, images, metadata, etc.
"""

import sys
sys.stdout.reconfigure(encoding='utf-8')

import os
import re
import binascii
import base64
from pathlib import Path

def search_in_file(filepath, search_terms):
    """Search for terms in a file"""
    results = []
    
    try:
        # Try as text first
        with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
            content = f.read()
            for term in search_terms:
                if term.lower() in content.lower():
                    # Find context
                    pattern = re.compile(re.escape(term), re.IGNORECASE)
                    matches = list(pattern.finditer(content))
                    for match in matches[:5]:  # First 5 matches
                        start = max(0, match.start() - 50)
                        end = min(len(content), match.end() + 50)
                        context = content[start:end].replace('\n', ' ')
                        results.append({
                            'file': os.path.basename(filepath),
                            'term': term,
                            'context': context.strip()
                        })
    except:
        # Try as binary
        try:
            with open(filepath, 'rb') as f:
                content = f.read()
                text = ''.join(chr(b) if 32 <= b <= 126 else '.' for b in content)
                for term in search_terms:
                    if term.lower() in text.lower():
                        results.append({
                            'file': os.path.basename(filepath),
                            'term': term,
                            'context': 'Found in binary data'
                        })
        except:
            pass
    
    return results

def decode_and_search(content, search_terms):
    """Decode hex/base64 in content and search"""
    results = []
    
    # Extract hex strings
    hex_matches = re.findall(r'\b[0-9a-fA-F]{8,}\b', content, re.IGNORECASE)
    for hex_str in hex_matches[:20]:
        try:
            if len(hex_str) % 2 == 0:
                decoded = binascii.unhexlify(hex_str).decode('utf-8', errors='ignore')
                for term in search_terms:
                    if term.lower() in decoded.lower():
                        results.append({
                            'type': 'hex_decoded',
                            'hex': hex_str[:50],
                            'decoded': decoded[:200],
                            'term': term
                        })
        except:
            pass
    
    # Extract base64 strings
    b64_matches = re.findall(r'\b[A-Za-z0-9+/=]{10,}\b', content)
    for b64_str in b64_matches[:20]:
        try:
            padding = (4 - len(b64_str) % 4) % 4
            decoded = base64.b64decode(b64_str + '='*padding).decode('utf-8', errors='ignore')
            for term in search_terms:
                if term.lower() in decoded.lower():
                    results.append({
                        'type': 'base64_decoded',
                        'base64': b64_str[:50],
                        'decoded': decoded[:200],
                        'term': term
                    })
        except:
            pass
    
    return results

def main():
    print("Searching for F89E9HWEFLKJ32 password in all puzzle files")
    print("="*60)
    
    # Search terms - variations of the filename
    search_terms = [
        'F89E9HWEFLKJ32',
        'f89e9hweflkj32',
        'F89E9',
        'HWEFL',
        'KJ32',
        'F89E9HWEFLKJ32.zip',
        'F89E9HWEFLKJ32.pdf',
    ]
    
    # Also try decoded variations
    decoded_terms = []
    base = "F89E9HWEFLKJ32"
    
    # Try hex decode
    if len(base) % 2 == 0:
        try:
            decoded = binascii.unhexlify(base).decode('utf-8', errors='ignore')
            if any(c.isprintable() for c in decoded):
                decoded_terms.append(decoded)
        except:
            pass
    
    # Try base64 decode
    for p in range(4):
        try:
            decoded = base64.b64decode(base + '='*p).decode('utf-8', errors='ignore')
            if any(c.isprintable() for c in decoded):
                decoded_terms.append(decoded)
        except:
            pass
    
    search_terms.extend(decoded_terms)
    
    print(f"Searching for {len(search_terms)} terms...\n")
    
    # Files to search
    files_to_search = [
        "DOWNLOADED_FILES/Northern Forest Disappearances - 2024.xlsx",
        "DOWNLOADED_FILES/BRN_OBS47_Journal_Kessler_EXTRACTED.txt",
        "DOWNLOADED_FILES/BRN_OBS47_Journal_Kessler.pdf",
        "DOWNLOADED_FILES/streamro.txt",
        "DOWNLOADED_FILES/footage_index.csv",
        "DOWNLOADED_FILES/Forest Road Incident – DO NOT OPEN/footage_index.csv",
    ]
    
    # Also search in all text files in FINDINGS
    findings_dir = Path("FINDINGS")
    if findings_dir.exists():
        for txt_file in findings_dir.glob("*.txt"):
            files_to_search.append(str(txt_file))
        for md_file in findings_dir.glob("*.md"):
            files_to_search.append(str(md_file))
    
    all_results = []
    
    for filepath in files_to_search:
        if os.path.exists(filepath):
            print(f"Searching: {os.path.basename(filepath)}...")
            results = search_in_file(filepath, search_terms)
            if results:
                all_results.extend(results)
                print(f"  ✓ Found {len(results)} matches")
            else:
                print(f"  ✗ No matches")
    
    # Also search in decoded content
    print("\n=== Searching in Decoded Content ===")
    for filepath in files_to_search[:5]:  # First 5 files
        if os.path.exists(filepath):
            try:
                with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
                    content = f.read()
                    decoded_results = decode_and_search(content, search_terms)
                    if decoded_results:
                        all_results.extend(decoded_results)
                        print(f"  ✓ Found in decoded content: {os.path.basename(filepath)}")
            except:
                pass
    
    # Save results
    output_file = "FINDINGS/PASSWORD_SEARCH_RESULTS.txt"
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write("Password Search Results for F89E9HWEFLKJ32\n")
        f.write("="*60 + "\n\n")
        f.write(f"Searched {len(files_to_search)} files\n")
        f.write(f"Found {len(all_results)} matches\n\n")
        
        if all_results:
            f.write("=== MATCHES FOUND ===\n\n")
            for result in all_results:
                if 'file' in result:
                    f.write(f"File: {result['file']}\n")
                    f.write(f"Term: {result['term']}\n")
                    f.write(f"Context: {result['context']}\n")
                    f.write("\n")
                else:
                    f.write(f"Type: {result['type']}\n")
                    f.write(f"Term: {result['term']}\n")
                    if 'hex' in result:
                        f.write(f"Hex: {result['hex']}\n")
                    if 'base64' in result:
                        f.write(f"Base64: {result['base64']}\n")
                    f.write(f"Decoded: {result['decoded']}\n")
                    f.write("\n")
        else:
            f.write("=== NO MATCHES FOUND ===\n")
            f.write("Password not found in searched files.\n")
    
    print(f"\n✓ Search complete. Results saved to {output_file}")
    print(f"Found {len(all_results)} matches")

if __name__ == "__main__":
    main()


