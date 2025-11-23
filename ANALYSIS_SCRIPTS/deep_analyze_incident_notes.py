#!/usr/bin/env python3
"""
DEEP ANALYZE incident_notes.txt - Check raw binary for hidden URLs/data!
"""

import os
import re
import base64
import binascii

print("=" * 80)
print("🔍 DEEP ANALYZE incident_notes.txt - FIND HIDDEN URLS!")
print("=" * 80)

file_path = r"C:\Users\aven\Downloads\Compressed\Forest Road Incident – DO NOT OPEN\incident_notes.txt"

if os.path.exists(file_path):
    with open(file_path, 'rb') as f:
        raw_content = f.read()
    
    text_content = raw_content.decode('utf-8', errors='ignore')
    
    print(f"\n📄 File size: {len(raw_content)} bytes")
    
    # ============================================================================
    # TEXT CONTENT
    # ============================================================================
    print("\n" + "=" * 80)
    print("📝 TEXT CONTENT")
    print("=" * 80)
    
    lines = [
        "It was waiting. Lights too bright.",
        "The shadows moved before the sound.",
        "Do not follow the road after dark."
    ]
    
    for i, line in enumerate(lines, 1):
        print(f"   {i}. {line}")
    
    # ============================================================================
    # CHECK FOR URLS IN RAW BINARY
    # ============================================================================
    print("\n" + "=" * 80)
    print("🔍 CHECK RAW BINARY FOR URLS")
    print("=" * 80)
    
    # Look for http:// or https:// in raw bytes
    url_patterns = [
        rb'https?://[^\x00-\x1f\x7f-\xff]{10,}',
        rb'www\.[^\x00-\x1f\x7f-\xff]{10,}',
        rb'[a-z0-9]+\.google\.[a-z]+[/\w]*',
        rb'[a-z0-9]+\.forms\.[a-z]+[/\w]*',
        rb'[a-z0-9]+\.drive\.[a-z]+[/\w]*',
        rb'[a-z0-9]+\.docs\.[a-z]+[/\w]*',
    ]
    
    urls_found = []
    for pattern in url_patterns:
        matches = re.findall(pattern, raw_content, re.IGNORECASE)
        if matches:
            for match in matches:
                try:
                    url = match.decode('utf-8', errors='ignore').strip()
                    if url and 'http' in url.lower():
                        urls_found.append(url)
                        print(f"   ✅✅✅ URL FOUND: {url}")
                except:
                    pass
    
    if not urls_found:
        print("   ❌ No URLs found in raw binary")
    
    # ============================================================================
    # EXTRACT ALL PRINTABLE STRINGS
    # ============================================================================
    print("\n" + "=" * 80)
    print("🔍 EXTRACT ALL PRINTABLE STRINGS")
    print("=" * 80)
    
    # Find all sequences of printable ASCII
    printable_strings = re.findall(rb'[\x20-\x7E]{10,}', raw_content)
    
    interesting = []
    for s in printable_strings:
        try:
            s_str = s.decode('utf-8', errors='ignore')
            # Look for interesting keywords
            keywords = ['http', 'google', 'form', 'submit', 'drive', 'docs', 'link', 'url', 
                       'thedenisopen', 'den', 'road', 'incident', 'where', 'submit']
            if any(kw in s_str.lower() for kw in keywords):
                if s_str not in interesting:
                    interesting.append(s_str)
                    print(f"   ✅ Interesting string: {s_str[:100]}")
        except:
            pass
    
    if not interesting:
        print("   ❌ No interesting strings found")
    
    # ============================================================================
    # CHECK FOR BASE64 OR HEX ENCODED DATA
    # ============================================================================
    print("\n" + "=" * 80)
    print("🔍 CHECK FOR ENCODED DATA")
    print("=" * 80)
    
    # Base64 patterns
    base64_pattern = rb'[A-Za-z0-9+/]{20,}={0,2}'
    b64_matches = re.findall(base64_pattern, raw_content)
    
    for b64_str in b64_matches[:10]:
        try:
            decoded = base64.b64decode(b64_str).decode('utf-8', errors='ignore')
            if any(c.isprintable() for c in decoded):
                if 'http' in decoded.lower() or 'google' in decoded.lower():
                    print(f"   ✅✅✅ Base64 URL: {b64_str.decode('utf-8', errors='ignore')[:40]}...")
                    print(f"      Decoded: {decoded[:100]}")
        except:
            pass
    
    # Hex patterns (longer ones)
    hex_pattern = rb'[0-9A-Fa-f]{40,}'
    hex_matches = re.findall(hex_pattern, raw_content)
    
    for hex_str in hex_matches[:5]:
        try:
            # Make even length
            even_len = len(hex_str) // 2 * 2
            if even_len >= 40:
                decoded = binascii.unhexlify(hex_str[:even_len]).decode('utf-8', errors='ignore')
                if 'http' in decoded.lower() or 'google' in decoded.lower():
                    print(f"   ✅✅✅ Hex URL: {hex_str[:40].decode('utf-8', errors='ignore')}...")
                    print(f"      Decoded: {decoded[:100]}")
        except:
            pass
    
    # ============================================================================
    # ANALYZE "DO NOT FOLLOW THE ROAD AFTER DARK"
    # ============================================================================
    print("\n" + "=" * 80)
    print("🔍 ANALYZE TEXT CLUE: 'DO NOT FOLLOW THE ROAD AFTER DARK'")
    print("=" * 80)
    
    print("""
💡 INTERPRETATION:
   "Do not follow the road after dark"
   
   🔍 Possible meanings:
   1. "Do not follow the road" = Don't follow obvious path?
   2. "After dark" = Something about time/night?
   3. "After dark" = After something specific?
   4. Maybe it's reversed? "Follow the road BEFORE dark"?
   
   💡 If we DID follow the road:
   → Maybe we should NOT have?
   → Or maybe we need to do something different?
   → Or "after dark" means something else?
   
   🔍 Alternative interpretations:
   - "Do not follow the road after DARK" (DARK = acronym?)
   - "Do not follow the road" = Don't go the obvious way
   - "After dark" = After "DARK" (maybe a code/word?)
   
   💡 What if "DARK" is a code?
   - DARK = password?
   - DARK = file ID?
   - DARK = URL part?
""")
    
    # ============================================================================
    # CHECK RTF STRUCTURE FOR HIDDEN DATA
    # ============================================================================
    print("\n" + "=" * 80)
    print("🔍 CHECK RTF STRUCTURE")
    print("=" * 80)
    
    # Look for unusual RTF codes or hidden content
    rtf_patterns = [
        rb'\\[a-z]+\{[^}]+\}',
        rb'\\\*\\[a-z]+',
        rb'\\[a-z0-9]+',
    ]
    
    unusual_rtf = []
    for pattern in rtf_patterns:
        matches = re.findall(pattern, raw_content, re.IGNORECASE)
        for match in matches[:5]:
            try:
                decoded = match.decode('utf-8', errors='ignore')
                if 'http' in decoded.lower() or 'google' in decoded.lower():
                    unusual_rtf.append(decoded)
                    print(f"   ✅ Unusual RTF code: {decoded}")
            except:
                pass
    
    # ============================================================================
    # CHECK FILE METADATA OR HIDDEN SECTIONS
    # ============================================================================
    print("\n" + "=" * 80)
    print("🔍 CHECK FOR HIDDEN SECTIONS")
    print("=" * 80)
    
    # Split file into sections
    sections = raw_content.split(b'\\')
    
    url_sections = []
    for i, section in enumerate(sections):
        if len(section) > 20:
            try:
                decoded = section.decode('utf-8', errors='ignore')
                if any(kw in decoded.lower() for kw in ['http', 'google', 'form', 'drive', 'docs']):
                    url_sections.append((i, decoded[:100]))
                    print(f"   ✅ Section {i}: {decoded[:100]}")
            except:
                pass
    
    # ============================================================================
    # SUMMARY
    # ============================================================================
    print("\n" + "=" * 80)
    print("🎯 SUMMARY - incident_notes.txt ANALYSIS")
    print("=" * 80)
    
    print(f"""
✅ TEXT CONTENT:
   1. "It was waiting. Lights too bright."
   2. "The shadows moved before the sound."
   3. "Do not follow the road after dark."

🔍 KEY CLUE: "Do not follow the road after dark"

💡 POSSIBLE INTERPRETATIONS:
   1. Warning about following obvious path
   2. "After dark" = after something specific (DARK?)
   3. Reversed meaning? "Follow before dark"?
   4. "DARK" might be a code/password/URL part

🚀 NEXT STEPS:
   1. Check if "DARK" is password/code
   2. Check if "after dark" means something else
   3. Look for submission links elsewhere
   4. Try "DARK" as password for F89E9HWEFLKJ32.zip
   5. Check if there's a hidden URL in the text structure
""")

print("\n" + "=" * 80)

