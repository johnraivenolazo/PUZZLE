#!/usr/bin/env python3
"""
SEARCH FOR SUBMISSION INSTRUCTIONS - How to submit "thedenisopen"
The instruction says: "malalaman nila na nasolve na pag nakita nila yung instructions kung pano ipapasa"
So there MUST be instructions somewhere!
"""

import re
import os

print("=" * 70)
print("SEARCHING FOR SUBMISSION INSTRUCTIONS")
print("=" * 70)

# 1. Check journal more carefully for submission instructions
print("\n" + "=" * 70)
print("1. CHECKING JOURNAL FOR SUBMISSION INSTRUCTIONS")
print("=" * 70)

journal_path = "BRN_OBS47_Journal_Kessler_EXTRACTED.txt"
if os.path.exists(journal_path):
    with open(journal_path, 'r', encoding='utf-8') as f:
        journal = f.read()
    
    # Look for instruction-related words
    instruction_keywords = [
        'submit', 'send', 'email', 'form', 'link', 'url', 'http', 
        'instruction', 'complete', 'finish', 'how', 'where', 'when',
        'submit to', 'send to', 'email to', 'contact', 'reply'
    ]
    
    print("\nSearching for instruction keywords...")
    for keyword in instruction_keywords:
        pattern = rf'.{{0,200}}{keyword}.{{0,200}}'
        matches = re.findall(pattern, journal, re.IGNORECASE | re.DOTALL)
        if matches:
            print(f"\n⚠️  Found '{keyword}':")
            for match in matches[:2]:
                # Clean and show readable text
                cleaned = re.sub(r'[^\w\s\.\,\!\?\-\:\;\(\)\[\]]', ' ', match)
                cleaned = ' '.join(cleaned.split())  # Remove extra spaces
                if len(cleaned.strip()) > 20:
                    print(f"  {cleaned[:300]}...")
    
    # Check [REDACTED] section more carefully - might contain instructions!
    print("\n" + "=" * 70)
    print("2. ANALYZING [REDACTED] SECTION - MIGHT CONTAIN INSTRUCTIONS!")
    print("=" * 70)
    
    # Find full context around [REDACTED]
    redacted_pattern = r'.{0,500}\[REDACTED\].{0,500}'
    redacted_matches = re.findall(redacted_pattern, journal, re.DOTALL | re.IGNORECASE)
    
    if redacted_matches:
        print("\n⚠️  [REDACTED] section found - THIS MIGHT HAVE INSTRUCTIONS!")
        for match in redacted_matches:
            # Try to extract readable text
            readable = re.sub(r'[^\w\s\.\,\!\?\-\:\;\(\)\[\]]', ' ', match)
            readable = ' '.join(readable.split())
            print(f"\n  {readable[:500]}...")
            
            # Check if it mentions submission
            if any(word in readable.lower() for word in ['submit', 'send', 'form', 'email', 'link']):
                print("  ⚠️  CONTAINS SUBMISSION-RELATED WORDS!")
    
    # Check text BEFORE and AFTER [REDACTED] more carefully
    print("\n" + "=" * 70)
    print("3. TEXT AROUND [REDACTED] - EXTRACTING HIDDEN MESSAGE")
    print("=" * 70)
    
    # The journal says: "there's something hidden in the split between words: [REDACTED]"
    # Maybe we need to extract text BETWEEN words?
    
    # Find the sentence with [REDACTED]
    redacted_sentence = re.search(r'.{0,100}split between words.{0,100}\[REDACTED\].{0,100}', journal, re.DOTALL | re.IGNORECASE)
    if redacted_sentence:
        print("\n⚠️  Found sentence about 'split between words':")
        sentence = redacted_sentence.group()
        readable = re.sub(r'[^\w\s\.\,\!\?\-\:\;\(\)\[\]]', ' ', sentence)
        readable = ' '.join(readable.split())
        print(f"  {readable}")
        
        # Maybe the instruction is in the words BEFORE [REDACTED]?
        before_redacted = re.search(r'(.{0,200})\[REDACTED\]', journal, re.DOTALL | re.IGNORECASE)
        if before_redacted:
            before_text = before_redacted.group(1)
            print(f"\n  Text BEFORE [REDACTED]:")
            readable_before = re.sub(r'[^\w\s\.\,\!\?\-\:\;\(\)\[\]]', ' ', before_text)
            readable_before = ' '.join(readable_before.split())
            print(f"  {readable_before}")

# 2. Check extracted files for instructions
print("\n" + "=" * 70)
print("4. CHECKING EXTRACTED FILES FOR INSTRUCTIONS")
print("=" * 70)

extract_path = "Forest_Road_Incident_Extracted_Final/Forest Road Incident – DO NOT OPEN"
if os.path.exists(extract_path):
    for root, dirs, files in os.walk(extract_path):
        for file in files:
            if file.endswith(('.txt', '.csv', '.md')):
                file_path = os.path.join(root, file)
                try:
                    with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                        content = f.read()
                    
                    # Check for instruction keywords
                    if any(keyword in content.lower() for keyword in instruction_keywords):
                        print(f"\n⚠️  {file} contains instruction keywords:")
                        # Find sentences with keywords
                        for keyword in instruction_keywords:
                            if keyword in content.lower():
                                pattern = rf'.{{0,150}}{keyword}.{{0,150}}'
                                matches = re.findall(pattern, content, re.IGNORECASE)
                                for match in matches[:1]:
                                    cleaned = re.sub(r'[^\w\s\.\,\!\?\-\:\;\(\)]', ' ', match)
                                    cleaned = ' '.join(cleaned.split())
                                    if len(cleaned.strip()) > 10:
                                        print(f"  {cleaned[:200]}...")
                except:
                    pass

# 3. Check if there's a form or link in the journal
print("\n" + "=" * 70)
print("5. SEARCHING FOR FORMS OR LINKS")
print("=" * 70)

if os.path.exists(journal_path):
    with open(journal_path, 'r', encoding='utf-8') as f:
        journal = f.read()
    
    # Search for URLs
    urls = re.findall(r'https?://[^\s<>"{}|\\^`\[\]]+', journal)
    if urls:
        print("\n⚠️  URLs found in journal:")
        for url in set(urls):
            print(f"  {url}")
    else:
        print("\n  No URLs found in journal")
    
    # Search for email addresses
    emails = re.findall(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', journal)
    if emails:
        print("\n⚠️  Email addresses found:")
        for email in set(emails):
            print(f"  {email}")
    else:
        print("\n  No email addresses found")

# 4. Maybe the instruction is in the corrupted text sections?
print("\n" + "=" * 70)
print("6. CHECKING CORRUPTED TEXT SECTIONS FOR INSTRUCTIONS")
print("=" * 70)

if os.path.exists(journal_path):
    with open(journal_path, 'r', encoding='utf-8', errors='ignore') as f:
        journal = f.read()
    
    # The corrupted sections have special characters but might hide text
    # Look for patterns that might be instructions
    corrupted_sections = re.findall(r'\[TRANSMISSION.*?\]', journal, re.DOTALL | re.IGNORECASE)
    if corrupted_sections:
        print("\n⚠️  Found [TRANSMISSION] sections:")
        for section in corrupted_sections:
            # Try to extract readable parts
            readable = re.sub(r'[^\w\s\.\,\!\?\-\:\;\(\)\[\]]', ' ', section)
            readable = ' '.join(readable.split())
            print(f"  {readable[:300]}...")

print("\n" + "=" * 70)
print("SUMMARY")
print("=" * 70)
print("""
The instruction says: "malalaman nila na nasolve na pag nakita nila yung instructions kung pano ipapasa"
(They'll know it's solved when they see the instructions on how to submit it)

So there MUST be instructions somewhere telling HOW to submit "thedenisopen"!

Possible locations:
1. [REDACTED] section - might contain the instructions
2. Text "split between words" - might be a clue to extract hidden text
3. Corrupted text sections - might hide instructions
4. Another file or link we haven't found yet

Check the [REDACTED] section more carefully - it might have the submission instructions!
""")

print("=" * 70)

