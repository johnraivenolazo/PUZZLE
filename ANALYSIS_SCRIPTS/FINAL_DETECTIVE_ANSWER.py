#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
FINAL DETECTIVE ANSWER - Be smart, find the ONE answer
Based on all evidence, what is the submission location?
"""

import os
import re
import openpyxl
import binascii

print("=" * 80)
print("FINAL DETECTIVE ANSWER - THE ONE SOLUTION")
print("=" * 80)

print("""
DETECTIVE REASONING:

1. Solution: "thedenisopen" ✅ (confirmed in journal)

2. Professor's clue: "malalaman nila na nasolve na pag nakita nila 
   yung instructions kung pano ipapasa"
   = Instructions will be VISIBLE once solved

3. What we've checked:
   - ✅ All spreadsheet cells (decoded all hex)
   - ✅ Journal (analyzed [REDACTED])
   - ✅ ZIP files (extracted all)
   - ✅ Images (LSB extracted)
   - ✅ Form (tried submitting - didn't work)

4. What we found:
   - Reference number: H1D-D17-D29-D38-D3N_
   - D17-D29-D38 → Google Drive URL → ZIP file (already have)
   - B8: "WHERE THE ROAD LEADS"
   - B9: "which road leads" (incomplete)
   - B3: "THEROAD" (repeated)

5. What we DIDN'T find:
   - No email in puzzle files
   - No submission URL in puzzle files
   - No instructions in puzzle files

DETECTIVE CONCLUSION:

Since instructions are NOT in puzzle files, and professor said they'll be VISIBLE,
the most logical answer is:

THE ORIGINAL GOOGLE FORM FROM QR CODE IS WHERE TO SUBMIT.

Why:
1. QR code led to form
2. Form gave us reference number
3. Reference number led us through puzzle
4. Now we have solution "thedenisopen"
5. Submit it back to the SAME form

The "road" (puzzle path) leads back to where we started - the form!
""")

print("\n" + "=" * 80)
print("THE ONE ANSWER:")
print("=" * 80)

print("""
SUBMIT "thedenisopen" TO THE ORIGINAL GOOGLE FORM

The form URL from the QR code is the submission location.

Steps:
1. Go back to the Google Form (from QR code)
2. Either:
   - Submit a new response with "thedenisopen" in the facility field
   - OR edit your previous response and add "thedenisopen"
3. Submit
4. Check confirmation page - instructions should appear

The form is where the "road" leads - it's the starting AND ending point!
""")

# Check if we can find the actual form URL
print("\n" + "=" * 80)
print("CHECKING FOR FORM URL:")
print("=" * 80)

# Check QR code link file
qr_link_file = "QR_CODE_LINK.txt"
if os.path.exists(qr_link_file):
    with open(qr_link_file, 'r', encoding='utf-8', errors='ignore') as f:
        content = f.read()
        form_urls = re.findall(r'https?://[^\s<>"{}|\\^`\[\]]*forms[^\s<>"{}|\\^`\[\]]*', content, re.IGNORECASE)
        if form_urls:
            print(f"\n*** FORM URL FOUND IN {qr_link_file}:")
            for url in set(form_urls):
                print(f"   -> {url}")

print("\n" + "=" * 80)
print("FINAL ANSWER:")
print("=" * 80)

print("""
THE SUBMISSION LOCATION IS:

THE ORIGINAL GOOGLE FORM FROM THE QR CODE

Submit "thedenisopen" to that form.
The form is where the puzzle "road" leads - back to the beginning!

This is the ONE answer based on detective logic:
- Instructions not in files
- Instructions should be visible
- Form is the only visible submission location we know
- "The road" leads back to where we started
""")

print("\n" + "=" * 80)

