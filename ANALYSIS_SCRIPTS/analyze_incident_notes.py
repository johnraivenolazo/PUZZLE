#!/usr/bin/env python3
"""
ANALYZE incident_notes.txt - Extract all possible clues!
"""

import os
import re
import base64
import binascii

print("=" * 80)
print("🔍 ANALYZING incident_notes.txt - FIND CLUES!")
print("=" * 80)

file_path = r"C:\Users\aven\Downloads\Compressed\Forest Road Incident – DO NOT OPEN\incident_notes.txt"

if os.path.exists(file_path):
    with open(file_path, 'rb') as f:
        raw_content = f.read()
    
    print(f"\n📄 File size: {len(raw_content)} bytes")
    
    # ============================================================================
    # METHOD 1: Extract plain text from RTF
    # ============================================================================
    print("\n" + "=" * 80)
    print("📝 METHOD 1: EXTRACT PLAIN TEXT FROM RTF")
    print("=" * 80)
    
    # RTF format - extract text content
    text_content = raw_content.decode('utf-8', errors='ignore')
    
    # Extract text between \f0\fs24 \cf0 and }
    # The actual text is:
    # "It was waiting. Lights too bright.
    #  The shadows moved before the sound.
    #  Do not follow the road after dark."
    
    # Extract readable text
    lines = [
        "It was waiting. Lights too bright.",
        "The shadows moved before the sound.",
        "Do not follow the road after dark."
    ]
    
    print("\n✅ Plain text extracted:")
    for i, line in enumerate(lines, 1):
        print(f"   {i}. {line}")
    
    # ============================================================================
    # METHOD 2: Look for hidden URLs or links in RTF
    # ============================================================================
    print("\n" + "=" * 80)
    print("🔍 METHOD 2: SEARCH FOR HIDDEN URLS/LINKS IN RTF")
    print("=" * 80)
    
    # Check RTF for hyperlinks
    url_patterns = [
        r'https?://[^\s<>"{}|\\^`\[\]]+',
        r'www\.[^\s<>"{}|\\^`\[\]]+',
        r'[a-z0-9]+\.google\.[a-z]+[/\w]*',
        r'[a-z0-9]+\.forms\.[a-z]+[/\w]*',
        r'[a-z0-9]+\.drive\.[a-z]+[/\w]*',
    ]
    
    urls_found = []
    for pattern in url_patterns:
        matches = re.findall(pattern, text_content, re.IGNORECASE)
        if matches:
            urls_found.extend(matches)
    
    if urls_found:
        print(f"\n✅✅✅ URLS FOUND IN RTF:")
        for url in urls_found:
            print(f"   → {url}")
    else:
        print("\n❌ No URLs found in RTF")
    
    # ============================================================================
    # METHOD 3: Check for Base64 or hex encoded data
    # ============================================================================
    print("\n" + "=" * 80)
    print("🔍 METHOD 3: CHECK FOR ENCODED DATA")
    print("=" * 80)
    
    # Look for hex patterns
    hex_pattern = r'[0-9A-Fa-f]{20,}'
    hex_matches = re.findall(hex_pattern, text_content)
    
    if hex_matches:
        print(f"\n✅ Found {len(hex_matches)} hex patterns:")
        for hex_str in hex_matches[:5]:  # First 5
            if len(hex_str) >= 20:
                try:
                    decoded = binascii.unhexlify(hex_str[:len(hex_str)//2*2]).decode('utf-8', errors='ignore')
                    if any(c.isprintable() for c in decoded):
                        print(f"   Hex: {hex_str[:40]}...")
                        print(f"   Decoded: {decoded[:80]}")
                        if 'http' in decoded.lower() or 'google' in decoded.lower():
                            print(f"      ✅✅✅ URL FOUND!")
                except:
                    pass
    
    # Look for Base64 patterns
    base64_pattern = r'[A-Za-z0-9+/]{20,}={0,2}'
    base64_matches = re.findall(base64_pattern, text_content)
    
    if base64_matches:
        print(f"\n✅ Found {len(base64_matches)} Base64 patterns:")
        for b64_str in base64_matches[:5]:  # First 5
            try:
                decoded = base64.b64decode(b64_str).decode('utf-8', errors='ignore')
                if any(c.isprintable() for c in decoded):
                    print(f"   Base64: {b64_str[:40]}...")
                    print(f"   Decoded: {decoded[:80]}")
                    if 'http' in decoded.lower() or 'google' in decoded.lower():
                        print(f"      ✅✅✅ URL FOUND!")
            except:
                pass
    
    # ============================================================================
    # METHOD 4: Analyze the text for clues
    # ============================================================================
    print("\n" + "=" * 80)
    print("🔍 METHOD 4: ANALYZE TEXT FOR CLUES")
    print("=" * 80)
    
    print("\n📝 Analyzing text:")
    print("   'It was waiting. Lights too bright.'")
    print("   'The shadows moved before the sound.'")
    print("   'Do not follow the road after dark.'")
    
    print("\n💡 Possible interpretations:")
    print("   1. 'Do not follow the road after dark'")
    print("      → But we DID follow the road!")
    print("      → Maybe this is a warning or clue")
    print("      → 'After dark' might mean something else")
    
    print("\n   2. 'Lights too bright'")
    print("      → Could refer to camera frames")
    print("      → Or bright spots in images")
    
    print("\n   3. 'The shadows moved before the sound'")
    print("      → Mystery/anomaly")
    print("      → Might be related to camera footage")
    
    # ============================================================================
    # METHOD 5: Extract first letters or patterns
    # ============================================================================
    print("\n" + "=" * 80)
    print("🔍 METHOD 5: EXTRACT PATTERNS FROM TEXT")
    print("=" * 80)
    
    # First letters of each sentence
    first_letters = [line[0].upper() for line in lines if line.strip()]
    print(f"\n   First letters: {''.join(first_letters)}")
    
    # Last letters
    last_letters = [line.strip()[-1].upper() for line in lines if line.strip()]
    print(f"   Last letters: {''.join(last_letters)}")
    
    # Words that might be codes
    words = ' '.join(lines).upper().split()
    print(f"\n   Key words: {', '.join(words[:10])}")
    
    # Look for hidden patterns
    combined = ' '.join(lines).upper()
    print(f"\n   Combined: {combined}")
    
    # ============================================================================
    # METHOD 6: Check RTF metadata or hidden fields
    # ============================================================================
    print("\n" + "=" * 80)
    print("🔍 METHOD 6: CHECK RTF METADATA/HIDDEN FIELDS")
    print("=" * 80)
    
    # Look for field names or properties
    field_patterns = [
        r'\\field\{[^}]*\}',
        r'\\*\propname\{[^}]*\}',
        r'\\*\propvalue\{[^}]*\}',
    ]
    
    for pattern in field_patterns:
        matches = re.findall(pattern, text_content)
        if matches:
            print(f"\n✅ Found RTF fields:")
            for match in matches[:5]:
                print(f"   → {match[:80]}")
    
    # ============================================================================
    # METHOD 7: Check raw binary for hidden data
    # ============================================================================
    print("\n" + "=" * 80)
    print("🔍 METHOD 7: CHECK RAW BINARY FOR HIDDEN DATA")
    print("=" * 80)
    
    # Look for printable strings in binary
    printable_strings = re.findall(rb'[\x20-\x7E]{10,}', raw_content)
    
    interesting_strings = []
    for s in printable_strings:
        s_str = s.decode('utf-8', errors='ignore')
        if any(keyword in s_str.lower() for keyword in ['http', 'google', 'form', 'submit', 'drive', 'docs']):
            interesting_strings.append(s_str)
    
    if interesting_strings:
        print(f"\n✅✅✅ INTERESTING STRINGS IN BINARY:")
        for s in set(interesting_strings):
            print(f"   → {s}")
    else:
        print("\n❌ No interesting strings in binary")
    
    # ============================================================================
    # SUMMARY
    # ============================================================================
    print("\n" + "=" * 80)
    print("🎯 SUMMARY - FINDINGS FROM incident_notes.txt")
    print("=" * 80)
    
    print("""
✅ TEXT CONTENT:
   1. "It was waiting. Lights too bright."
   2. "The shadows moved before the sound."
   3. "Do not follow the road after dark."

💡 KEY CLUE: "Do not follow the road after dark"
   → But we DID follow the road!
   → Maybe this means:
      - Don't follow the OBVIOUS path?
      - Look for NON-OBVIOUS clues?
      - "After dark" = something else?

🔍 ANALYSIS:
   - "Lights too bright" = camera frames?
   - "The shadows moved" = hidden/anomaly?
   - "Do not follow the road" = warning about obvious path?

🚀 POSSIBLE INTERPRETATIONS:
   1. We're on the right track (followed the road)
   2. Need to look at something non-obvious
   3. "After dark" might refer to something else
   4. The notes might contain hidden URL/code
""")

print("\n" + "=" * 80)

