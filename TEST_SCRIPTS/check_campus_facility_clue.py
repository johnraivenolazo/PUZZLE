#!/usr/bin/env python3
"""
Check if there's a clue about which campus facility to choose
Or if "thedenisopen" should go in this field
"""

import re
import os

print("=" * 70)
print("FINDING CLUE FOR CAMPUS FACILITY FIELD")
print("=" * 70)

# Check journal for campus/facility references
journal_path = "BRN_OBS47_Journal_Kessler_EXTRACTED.txt"
if os.path.exists(journal_path):
    with open(journal_path, 'r', encoding='utf-8') as f:
        journal = f.read()
    
    # Search for facility-related words
    facility_keywords = ['facility', 'campus', 'building', 'room', 'hall', 'lab', 'library', 'gym', 'cafeteria']
    print("\nSearching journal for facility references...")
    for keyword in facility_keywords:
        if keyword in journal.lower():
            pattern = rf'.{{0,150}}{keyword}.{{0,150}}'
            matches = re.findall(pattern, journal, re.IGNORECASE)
            if matches:
                print(f"\n⚠️  Found '{keyword}':")
                for match in matches[:2]:
                    cleaned = re.sub(r'[^\w\s\.\,\!\?\-\:\;\(\)]', ' ', match)
                    cleaned = ' '.join(cleaned.split())
                    if len(cleaned.strip()) > 10:
                        print(f"  {cleaned[:200]}...")

# Check if "thedenisopen" should go in this field
print("\n" + "=" * 70)
print("POSSIBLE ANSWERS FOR CAMPUS FACILITY FIELD")
print("=" * 70)

print("""
Option 1: Put "thedenisopen" in this field ⭐ MOST LIKELY
- This is a required field
- Maybe "thedenisopen" is the answer they're looking for
- They'll see it and know the puzzle is solved

Option 2: Put a real campus facility name
- But then where does "thedenisopen" go?
- Maybe in another field?

Option 3: Put something related to the puzzle
- "Den 13" (from journal/spreadsheet)
- "Bearden Ridge" (location from puzzle)
- "Forest Road" (from ZIP file name)

Option 4: Check if there's a clue about which facility
- Maybe the puzzle mentions a specific facility?
""")

# Check extracted files for facility clues
print("\n" + "=" * 70)
print("CHECKING EXTRACTED FILES FOR FACILITY CLUES")
print("=" * 70)

extract_path = "Forest_Road_Incident_Extracted_Final/Forest Road Incident – DO NOT OPEN"
if os.path.exists(extract_path):
    for root, dirs, files in os.walk(extract_path):
        for file in files:
            if file.endswith(('.txt', '.csv')):
                file_path = os.path.join(root, file)
                try:
                    with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                        content = f.read()
                    
                    if any(keyword in content.lower() for keyword in facility_keywords):
                        print(f"\n⚠️  {file} mentions facilities:")
                        # Extract relevant sentences
                        for keyword in facility_keywords:
                            if keyword in content.lower():
                                pattern = rf'.{{0,100}}{keyword}.{{0,100}}'
                                matches = re.findall(pattern, content, re.IGNORECASE)
                                for match in matches[:1]:
                                    cleaned = re.sub(r'[^\w\s\.\,\!\?\-\:\;\(\)]', ' ', match)
                                    cleaned = ' '.join(cleaned.split())
                                    if len(cleaned.strip()) > 10:
                                        print(f"  {cleaned[:150]}...")
                except:
                    pass

print("\n" + "=" * 70)
print("RECOMMENDATION")
print("=" * 70)

print("""
⭐ RECOMMENDED: Put "thedenisopen" in the "Which campus facility" field

Reasoning:
1. This is a required field
2. The instruction says they'll know it's solved when they see HOW to submit
3. Putting "thedenisopen" in this field IS the submission method
4. They'll see "thedenisopen" in the form responses and know it's solved

ALTERNATIVE: If the form doesn't accept "thedenisopen" as a facility name:
- Try putting it in the "If you could improve ONE aspect" field instead
- Or put a real facility name here, and "thedenisopen" in another field
""")

print("=" * 70)




