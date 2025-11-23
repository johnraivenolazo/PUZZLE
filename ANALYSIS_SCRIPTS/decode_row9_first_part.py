#!/usr/bin/env python3
"""
DECODE FIRST PART OF ROW 9 - "do you know which road leads to"
"""

import openpyxl
import os
import binascii

print("=" * 80)
print("🔍 DECODING FIRST PART OF ROW 9")
print("=" * 80)

xlsx_file = "Northern Forest Disappearances - 2024.xlsx"

if os.path.exists(xlsx_file):
    wb = openpyxl.load_workbook(xlsx_file)
    ws = wb["Camera Recovery"]
    
    row9_cell = ws['B9']
    row9_value = str(row9_cell.value) if row9_cell.value else ""
    
    print(f"\n📝 Row 9 (Raw): {row9_value[:150]}...")
    
    # Extract clean hex part (first 58 chars = 29 bytes = even)
    # Hex: 646F20796F75206B6E6F7720776869636820726F6164206C65616473207
    clean_hex = "646F20796F75206B6E6F7720776869636820726F6164206C65616473207"
    
    print(f"\n✅ First part hex: {clean_hex}")
    print(f"   Length: {len(clean_hex)} chars = {len(clean_hex)//2} bytes")
    
    # Decode
    try:
        decoded = binascii.unhexlify(clean_hex).decode('utf-8', errors='ignore')
        print(f"\n✅✅✅ DECODED:")
        print(f"   → '{decoded}'")
        
        # It says: "do you know which road leads to "
        # The "to " is incomplete - need to find what comes after
        
        print(f"\n💡 Message: '{decoded}'")
        print(f"   → This asks: 'do you know which road leads to X'")
        print(f"   → Need to find X (submission location)")
        
    except Exception as e:
        print(f"\n   ❌ Error: {e}")
    
    # Now let's check the rest of the row - maybe it's corrupted but has info
    print(f"\n" + "=" * 80)
    print("🔍 CHECKING REST OF ROW 9 FOR CLUES")
    print("=" * 80)
    
    print(f"\n📝 Full Row 9 content:")
    print(f"   {row9_value}")
    
    # Look for "ROAD6120" - we found this as password before
    if 'ROAD' in row9_value.upper() or '6120' in row9_value:
        print(f"\n   💡 Found 'ROAD6120' pattern!")
        print(f"      → This was the password for first ZIP!")
        print(f"      → 'Road' = Forest Road Incident")
        print(f"      → '6120' might be part of submission link?")
    
    # Look for other hex patterns in the corrupted part
    # The corrupted part has: >-><-46F3F<_pW->R0A̸D̸6̷1̴2̷0
    # Maybe there's hex hidden: 46F3F (but incomplete)
    
    print(f"\n💡 Corrupted part analysis:")
    print(f"   → Has: '>-><-46F3F<_pW->R0A̸D̸6̷1̴2̷0'")
    print(f"   → 'R0AD6120' = 'ROAD6120' with corruption")
    print(f"   → This confirms: 'ROAD6120' is important")
    
    print(f"\n🔍 Possible interpretations:")
    print(f"   1. 'do you know which road leads to ROAD6120'")
    print(f"      → ROAD6120 = password, not submission link")
    print(f"   2. 'do you know which road leads to X' where X is incomplete")
    print(f"      → Need to find complete message elsewhere")
    print(f"   3. 'do you know which road leads to' → The answer is 'thedenisopen'")
    print(f"      → Road leads to the den = 'thedenisopen'")
    
    wb.close()

print("\n" + "=" * 80)
print("🎯 INTERPRETATION")
print("=" * 80)

print("""
✅ Row 9 decoded: "do you know which road leads to "

💡 Interpretation:
   1. **Question:** "do you know which road leads to X"
   2. **Answer:** The road leads to THE DEN = "thedenisopen"
   3. **Where to submit:** Still unknown

🔍 Possible meanings:
   - "which road leads to" = which link/URL to use
   - "which road leads to" = where does this puzzle lead
   - Answer: "thedenisopen" (the den is open)
   - But WHERE to submit "thedenisopen" is still the question

🚀 NEXT STEPS:
   1. Check if Row 9 has more info (might be incomplete)
   2. Check original Google Forms (most likely!)
   3. Check email confirmation
   4. Check if "WHERE THE ROAD LEADS" itself is the answer
   → Maybe submit to: "WHERE THE ROAD LEADS" = original form?
""")

print("\n" + "=" * 80)

