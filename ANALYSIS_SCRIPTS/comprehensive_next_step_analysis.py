#!/usr/bin/env python3
"""
COMPREHENSIVE ANALYSIS - Find ALL possibilities for next step
Check journal for hidden clues, codes, links, passwords
"""

import re
import os

print("=" * 70)
print("COMPREHENSIVE ANALYSIS - ALL POSSIBILITIES FOR NEXT STEP")
print("=" * 70)

journal_path = "BRN_OBS47_Journal_Kessler_EXTRACTED.txt"

if not os.path.exists(journal_path):
    print(f"\n❌ Journal file not found: {journal_path}")
    exit(1)

with open(journal_path, 'r', encoding='utf-8') as f:
    journal = f.read()

print(f"\nJournal length: {len(journal)} characters")

# ========================================================================
# METHOD 1: Extract text BETWEEN words around [REDACTED]
# ========================================================================
print("\n" + "=" * 70)
print("METHOD 1: Extract text BETWEEN words around [REDACTED]")
print("=" * 70)

redacted_match = re.search(r'(.{0,300})\[REDACTED\](.{0,300})', journal, re.DOTALL | re.IGNORECASE)
if redacted_match:
    before = redacted_match.group(1)
    after = redacted_match.group(2)
    
    print("\nContext around [REDACTED]:")
    print(f"Before: ...{before[-150:]}")
    print(f"After: {after[:150]}...")
    
    # Extract words
    words_before = re.findall(r'\b\w+\b', before)
    words_after = re.findall(r'\b\w+\b', after)
    
    print(f"\nLast 10 words before: {words_before[-10:]}")
    print(f"First 10 words after: {words_after[:10]}")
    
    # Try extracting BETWEEN specific words
    # "split between words" - maybe extract letters between words?
    print("\n⚠️  Trying to extract BETWEEN words:")
    
    # Between "words" and "Day"
    if 'words' in before.lower() and 'Day' in after:
        words_idx = before.lower().rfind('words')
        day_idx = after.find('Day')
        if words_idx != -1 and day_idx != -1:
            between_text = before[words_idx+5:] + after[:day_idx]
            cleaned = re.sub(r'[^\w]', '', between_text)
            print(f"  Between 'words' and 'Day': {cleaned[:100]}")
            
            # Try as password
            if cleaned:
                import zipfile
                zip_path = "F89E9HWEFLKJ32.zip"
                if os.path.exists(zip_path):
                    try:
                        with zipfile.ZipFile(zip_path, 'r') as zf:
                            zf.extractall("test_extract", pwd=cleaned.encode('utf-8'))
                            print(f"  ✅✅✅ PASSWORD FOUND: {cleaned} ✅✅✅")
                    except:
                        pass

# ========================================================================
# METHOD 2: Extract first letters of words around [REDACTED]
# ========================================================================
print("\n" + "=" * 70)
print("METHOD 2: Extract first letters around [REDACTED]")
print("=" * 70)

if redacted_match:
    words_before = re.findall(r'\b\w+\b', before[-100:])
    words_after = re.findall(r'\b\w+\b', after[:100])
    
    # Extract first letters
    first_letters_before = ''.join([w[0].upper() for w in words_before if len(w) > 0])
    first_letters_after = ''.join([w[0].upper() for w in words_after if len(w) > 0])
    
    print(f"First letters (last 20 before): {first_letters_before[-20:]}")
    print(f"First letters (first 20 after): {first_letters_after[:20]}")
    
    # Try combinations
    combinations = [
        first_letters_before[-20:],
        first_letters_after[:20],
        first_letters_before[-20:] + first_letters_after[:20],
        first_letters_before[-10:] + first_letters_after[:10],
    ]
    
    for combo in combinations:
        if len(combo) > 5:
            print(f"  Trying: {combo}")
            import zipfile
            zip_path = "F89E9HWEFLKJ32.zip"
            if os.path.exists(zip_path):
                try:
                    with zipfile.ZipFile(zip_path, 'r') as zf:
                        zf.extractall("test_extract", pwd=combo.encode('utf-8'))
                        print(f"  ✅✅✅ PASSWORD FOUND: {combo} ✅✅✅")
                        break
                except:
                    pass

# ========================================================================
# METHOD 3: Analyze corrupted text sections for hidden codes
# ========================================================================
print("\n" + "=" * 70)
print("METHOD 3: Analyze corrupted text for hidden codes")
print("=" * 70)

# Extract readable parts from corrupted text
corrupted_sections = re.findall(r'\[TRANSMISSION.*?\]', journal, re.DOTALL | re.IGNORECASE)
if corrupted_sections:
    print(f"\nFound {len(corrupted_sections)} corrupted sections")
    
    for i, section in enumerate(corrupted_sections[:2]):
        # Try to extract readable text
        readable = re.sub(r'[^\w\s]', ' ', section)
        readable = ' '.join(readable.split())
        print(f"\nSection {i+1} (first 200 chars): {readable[:200]}...")
        
        # Look for patterns
        codes = re.findall(r'\b[A-Z]{2,}\d+\b', readable)
        if codes:
            print(f"  Codes found: {codes}")

# ========================================================================
# METHOD 4: Extract text from "DEN = ME IS THE SOIL" section
# ========================================================================
print("\n" + "=" * 70)
print("METHOD 4: Extract from 'DEN = ME IS THE SOIL' section")
print("=" * 70)

den_soil_match = re.search(r'DEN.*?=.*?ME.*?IS.*?THE.*?SOIL', journal, re.DOTALL | re.IGNORECASE)
if den_soil_match:
    context = den_soil_match.group(0)
    print(f"\nFound: {context[:200]}...")
    
    # Extract readable parts
    readable = re.sub(r'[^\w\s]', ' ', context)
    readable = ' '.join(readable.split())
    print(f"Readable: {readable[:200]}...")
    
    # Maybe password is "DENMEISTHESOIL" or variations?
    password_candidates = [
        "DENMEISTHESOIL",
        "denmeisthesoil",
        "DENMEISTHESOIL",
        "DENMEISSOIL",
        "denmeissoil",
    ]
    
    for pwd in password_candidates:
        import zipfile
        zip_path = "F89E9HWEFLKJ32.zip"
        if os.path.exists(zip_path):
            try:
                with zipfile.ZipFile(zip_path, 'r') as zf:
                    zf.extractall("test_extract", pwd=pwd.encode('utf-8'))
                    print(f"  ✅✅✅ PASSWORD FOUND: {pwd} ✅✅✅")
                    break
            except:
                pass

# ========================================================================
# METHOD 5: Look for URLs or links in journal
# ========================================================================
print("\n" + "=" * 70)
print("METHOD 5: Search for URLs/links in journal")
print("=" * 70)

urls = re.findall(r'https?://[^\s<>"{}|\\^`\[\]]+', journal)
if urls:
    print("\n⚠️  URLs FOUND:")
    for url in set(urls):
        print(f"  {url}")
else:
    print("\nNo URLs found in journal")

# ========================================================================
# METHOD 6: Extract patterns from "thedenisopen" repetitions
# ========================================================================
print("\n" + "=" * 70)
print("METHOD 6: Analyze 'thedenisopen' patterns")
print("=" * 70)

thedenisopen_matches = re.findall(r'thedenisopen[_\s]*', journal, re.IGNORECASE)
if thedenisopen_matches:
    print(f"\nFound {len(thedenisopen_matches)} instances of 'thedenisopen'")
    
    # Check if there's a pattern in the underscores
    for match in thedenisopen_matches[:5]:
        print(f"  {match}")
        
        # Count underscores
        underscores = match.count('_')
        if underscores > 0:
            print(f"    Has {underscores} underscores")

# ========================================================================
# METHOD 7: Check for hidden text in specific day entries
# ========================================================================
print("\n" + "=" * 70)
print("METHOD 7: Check specific day entries for clues")
print("=" * 70)

# Day 75: "It knows the code. It is the code."
day75_match = re.search(r'Day 75.*?It knows the code.*?It is the code', journal, re.DOTALL | re.IGNORECASE)
if day75_match:
    print("\n⚠️  Day 75 mentions 'code':")
    context = day75_match.group(0)
    print(f"  {context[:300]}...")

# Day 84: [REDACTED] section
# Already checked above

# Day 88: "Den is not a place"
day88_match = re.search(r'Day 88.*?Den is not a place', journal, re.DOTALL | re.IGNORECASE)
if day88_match:
    print("\n⚠️  Day 88 context:")
    context = day88_match.group(0)[:300]
    print(f"  {context}...")

# ========================================================================
# METHOD 8: Extract all codes/patterns
# ========================================================================
print("\n" + "=" * 70)
print("METHOD 8: Extract all codes and patterns")
print("=" * 70)

# Look for patterns like: B-12, Den 13, Sector B-12
patterns = re.findall(r'\b[A-Z][-]?\d+\b', journal)
if patterns:
    print(f"\nFound {len(set(patterns))} unique patterns:")
    for pattern in sorted(set(patterns))[:20]:
        print(f"  {pattern}")
        
        # Try as password
        import zipfile
        zip_path = "F89E9HWEFLKJ32.zip"
        if os.path.exists(zip_path):
            try:
                with zipfile.ZipFile(zip_path, 'r') as zf:
                    zf.extractall("test_extract", pwd=pattern.encode('utf-8'))
                    print(f"    ✅✅✅ PASSWORD FOUND: {pattern} ✅✅✅")
                    break
            except:
                pass

# ========================================================================
# SUMMARY
# ========================================================================
print("\n" + "=" * 70)
print("SUMMARY - ALL POSSIBILITIES CHECKED")
print("=" * 70)
print("""
Checked:
1. ✅ Text between words around [REDACTED]
2. ✅ First letters of words around [REDACTED]
3. ✅ Corrupted text sections
4. ✅ "DEN = ME IS THE SOIL" section
5. ✅ URLs/links in journal
6. ✅ "thedenisopen" patterns
7. ✅ Specific day entries (Day 75, 84, 88)
8. ✅ All codes/patterns (B-12, Den 13, etc.)

NEXT STEPS:
1. Check Google Docs for comments/suggestions mode
2. Check if there are hidden links in the document
3. The password might be in the Google Drive folder description
4. Check if F89E9HWEFLKJ32.zip password is something very simple
5. The [REDACTED] text might be extractable from the PDF version
""")

print("=" * 70)




