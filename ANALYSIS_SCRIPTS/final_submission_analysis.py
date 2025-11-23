#!/usr/bin/env python3
"""
FINAL ANALYSIS - Check journal for submission instructions
and create complete submission summary
"""

import re

print("=" * 70)
print("FINAL ANALYSIS - SUBMISSION INSTRUCTIONS")
print("=" * 70)

# Read journal
with open("BRN_OBS47_Journal_Kessler_EXTRACTED.txt", 'r', encoding='utf-8') as f:
    journal = f.read()

# Check for submission-related text
print("\n" + "=" * 70)
print("SEARCHING FOR SUBMISSION INSTRUCTIONS IN JOURNAL")
print("=" * 70)

# Look for patterns around "thedenisopen"
theden_context = re.findall(r'.{0,150}thedenisopen.{0,150}', journal, re.IGNORECASE | re.DOTALL)
if theden_context:
    print("\n⚠️  Context around 'thedenisopen':")
    for ctx in theden_context[:3]:
        # Clean up the context
        cleaned = re.sub(r'[^\w\s\.\,\!\?\-]', '', ctx)
        print(f"  {cleaned[:200]}...")

# Check for instructions about what to do
instruction_patterns = [
    r'submit.{0,100}',
    r'send.{0,100}',
    r'complete.{0,100}',
    r'finish.{0,100}',
    r'code.{0,100}',
    r'password.{0,100}',
]

print("\n" + "=" * 70)
print("SEARCHING FOR INSTRUCTION PATTERNS")
print("=" * 70)

for pattern in instruction_patterns:
    matches = re.findall(pattern, journal, re.IGNORECASE)
    if matches:
        print(f"\nFound '{pattern}':")
        for match in matches[:2]:
            cleaned = re.sub(r'[^\w\s\.\,\!\?\-]', '', match)
            if len(cleaned.strip()) > 10:
                print(f"  {cleaned[:150]}...")

# Check the [REDACTED] section more carefully
print("\n" + "=" * 70)
print("ANALYZING [REDACTED] SECTION")
print("=" * 70)

# Find text around [REDACTED]
redacted_full = re.search(r'.{0,300}\[REDACTED\].{0,300}', journal, re.DOTALL)
if redacted_full:
    print("\nFull context around [REDACTED]:")
    context = redacted_full.group()
    # Extract readable text
    readable = re.sub(r'[^\w\s\.\,\!\?\-\[\]]', ' ', context)
    print(f"  {readable}")

# Create final submission summary
print("\n" + "=" * 70)
print("FINAL SUBMISSION SUMMARY")
print("=" * 70)

print("""
Based on all findings, here's what to submit to sir:

1. **Key Phrase/Code**: "thedenisopen" (The Den Is Open)
   - Found in: BRN_OBS47_Journal_Kessler.docx
   - Variations: thedenisopen, thedenisopen__, the den is open

2. **Complete Puzzle Solution**:
   - Original puzzle: "SEND YOUR FULL REAL NAME"
   - QR code form submitted
   - Reference number: H1D-D17-D29-D38-D3N_
   - Spreadsheet accessed
   - Google Drive link found
   - ZIP password: ROAD6120
   - Extracted files from ZIP
   - Hidden Google Docs link found (from XMP metadata)
   - Journal document found

3. **All Files Found**:
   - Extracted ZIP files (incident_notes.txt, footage_index.csv, camera frames)
   - Journal document (BRN_OBS47_Journal_Kessler.docx)
   - Hidden Google Docs link

4. **Connections Made**:
   - Journal mentions "Den 13" → Spreadsheet has "Den 13 Sighting Report"
   - Journal location "Bearden Ridge" → Spreadsheet location matches
   - Journal about creature → Frame 15 shows creature warning

5. **Final Code**: "thedenisopen"
   - This is likely the final submission code
   - Submit this code along with all findings to sir

SUBMIT TO SIR:
- Code: "thedenisopen"
- Summary of all findings
- All extracted files
- Complete puzzle chain explanation
""")

print("=" * 70)

# Also check if "thedenisopen" needs to be submitted in a specific format
print("\n" + "=" * 70)
print("POSSIBLE SUBMISSION FORMATS FOR 'thedenisopen'")
print("=" * 70)

formats = [
    "thedenisopen",
    "thedenisopen__",
    "the den is open",
    "THEDENISOPEN",
    "TheDenIsOpen",
    "the-den-is-open",
    "thedenisopen13",  # With Den 13
]

print("\nTry submitting in these formats:")
for fmt in formats:
    print(f"  - {fmt}")

print("\n" + "=" * 70)




