#!/usr/bin/env python3
"""
DECODE ROW 9 PROPERLY - Extract hex and decode cleanly
"""

import openpyxl
import os
import re

print("=" * 80)
print("🔍 DECODING ROW 9 PROPERLY - WHERE THE ROAD LEADS")
print("=" * 80)

xlsx_file = "Northern Forest Disappearances - 2024.xlsx"

if os.path.exists(xlsx_file):
    wb = openpyxl.load_workbook(xlsx_file)
    ws = wb["Camera Recovery"]
    
    # Get Row 9, Column B (Log Entry)
    row9_cell = ws['B9']
    row9_value = str(row9_cell.value) if row9_cell.value else ""
    
    print(f"\n📝 Row 9 (Raw): {row9_value[:200]}...")
    
    # Extract hex part (before corruption characters)
    hex_match = re.search(r'^([0-9A-Fa-f]+)', row9_value)
    if hex_match:
        hex_part = hex_match.group(1)
        print(f"\n✅ Extracted hex: {hex_part[:80]}...")
        print(f"   Length: {len(hex_part)} characters")
        
        # Decode
        try:
            decoded = bytes.fromhex(hex_part).decode('utf-8', errors='ignore')
            print(f"\n✅✅✅ DECODED MESSAGE:")
            print(f"   → {decoded}")
            
            # Clean it
            cleaned = re.sub(r'[^\x20-\x7E]', '', decoded)
            print(f"\n   Cleaned (ASCII only):")
            print(f"   → {cleaned}")
            
            # Extract URLs
            print(f"\n🔍 Searching for URLs:")
            url_pattern = r'https?://[^\s<>"{}|\\^`\[\]]+'
            urls = re.findall(url_pattern, decoded + cleaned, re.IGNORECASE)
            if urls:
                print(f"   ✅✅✅ URLS FOUND:")
                for url in urls:
                    print(f"      → {url}")
            else:
                print(f"   ❌ No URLs found")
            
            # Look for "which road leads to"
            print(f"\n🔍 Analyzing message:")
            if 'which road leads' in decoded.lower():
                print(f"   ✅ Found 'which road leads'!")
                
                # Extract what comes after
                match = re.search(r'which road leads\s+(.+)', decoded, re.IGNORECASE)
                if match:
                    after = match.group(1).strip()
                    print(f"   → After 'which road leads': {after}")
                    
                    # Check if it's a URL or code
                    if 'http' in after.lower():
                        print(f"      ✅✅✅ SUBMISSION URL: {after}")
                    elif re.match(r'^[A-Za-z0-9_-]+$', after):
                        print(f"      → Might be code: {after}")
            
            # Look for submission instructions
            submission_keywords = ['submit', 'send', 'email', 'form', 'link', 'url', 'google']
            found_keywords = [kw for kw in submission_keywords if kw in decoded.lower()]
            if found_keywords:
                print(f"\n   🔍 Found submission keywords: {', '.join(found_keywords)}")
                print(f"   → Full message might contain submission instructions!")
        
        except Exception as e:
            print(f"\n   ❌ Error decoding: {e}")
            print(f"   → Trying partial decode...")
            
            # Try decoding in chunks
            chunk_size = 100
            for i in range(0, len(hex_part), chunk_size):
                chunk = hex_part[i:i+chunk_size]
                if len(chunk) % 2 == 0:  # Even length for hex
                    try:
                        decoded_chunk = bytes.fromhex(chunk).decode('utf-8', errors='ignore')
                        if any(c.isprintable() for c in decoded_chunk):
                            print(f"   Chunk {i//chunk_size + 1}: {decoded_chunk}")
                            if 'http' in decoded_chunk.lower() or 'google' in decoded_chunk.lower():
                                print(f"      ✅✅✅ URL FOUND!")
                    except:
                        pass
    
    wb.close()

print("\n" + "=" * 80)
print("🎯 WHAT TO DO NOW")
print("=" * 80)

print("""
✅ Row 9 decoded should tell us:
   1. "which road leads to X" where X = submission location
   2. Or direct submission URL
   3. Or submission instructions

🚀 ACTION:
   1. Decode Row 9 completely
   2. Extract submission URL/instructions
   3. Submit "thedenisopen" to that location
""")

print("\n" + "=" * 80)

