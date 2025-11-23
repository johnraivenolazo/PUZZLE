#!/usr/bin/env python3
"""
CHECK FOLDER FILES FOR SUBMISSION INSTRUCTIONS
The Google Drive folder "Watts J - Final Report for Bear Den 09-13-1987"
contains files - check those files for submission instructions
"""

print("=" * 80)
print("CHECKING FOLDER FILES FOR SUBMISSION INSTRUCTIONS")
print("=" * 80)

print("""
GOOGLE DRIVE FOLDER: "Watts J - Final Report for Bear Den 09-13-1987"
Link: https://drive.google.com/drive/folders/1_swHf_OGW8FbUkkpG42iOUdUyXAISwSU

FOLDER DESCRIPTION: Empty (no description)

WHAT FILES ARE IN THIS FOLDER?

From previous analysis, the folder contains:
1. Northern Forest Disappearances - 2024.xlsx (Spreadsheet)
2. Northern Forest Disappearances - 2024.pdf (PDF version)
3. BRN_OBS47_Journal_Kessler.pdf (Journal)
4. F89E9HWEFLKJ32.zip (Password-protected ZIP)

CHECK THESE FILES FOR SUBMISSION INSTRUCTIONS:
""")

files_to_check = [
    "Northern Forest Disappearances - 2024.xlsx",
    "Northern Forest Disappearances - 2024.pdf",
    "BRN_OBS47_Journal_Kessler.pdf",
]

print("\nChecking local copies of files...\n")

import os

for file_name in files_to_check:
    if os.path.exists(file_name):
        print(f"✅ {file_name} - EXISTS")
        print(f"   Check this file for submission instructions!")
    else:
        print(f"❌ {file_name} - NOT FOUND LOCALLY")
        print(f"   Download from Google Drive folder and check!")

print("\n" + "=" * 80)
print("WHAT TO CHECK IN EACH FILE")
print("=" * 80)

print("""
1. SPREADSHEET (Northern Forest Disappearances - 2024.xlsx):
   -> Check ALL sheets for submission email/link
   -> Check hidden sheets
   -> Check comments on cells
   -> Check headers/footers
   -> Check spreadsheet properties

2. PDF (Northern Forest Disappearances - 2024.pdf):
   -> Check metadata/properties
   -> Check annotations/links
   -> Check hidden text
   -> Check all pages carefully

3. JOURNAL (BRN_OBS47_Journal_Kessler.pdf):
   -> Re-read carefully for submission instructions
   -> Check for email addresses
   -> Check for submission links
   -> Check corrupted text sections

4. ZIP FILE (F89E9HWEFLKJ32.zip):
   -> If we can find password, check contents
   -> Might contain submission instructions
""")

print("\n" + "=" * 80)
print("ALTERNATIVE: CHECK IF SUBMISSION IS SIMPLER")
print("=" * 80)

print("""
Maybe submission is much simpler:

1. EMAIL PROFESSOR DIRECTLY
   -> "Sir, I solved it. Answer is 'thedenisopen'"
   -> Include reference number: H1D-D17-D29-D38-D3N_
   -> Show your work/evidence

2. SUBMIT VIA ORIGINAL FORM
   -> Put "thedenisopen" in a field
   -> Submit again

3. COMMENT ON GOOGLE DRIVE FOLDER
   -> Add comment with "thedenisopen"
   -> Or reply to any existing comments

4. CHECK FOR PROFESSOR EMAIL
   -> Maybe professor email is in puzzle files
   -> Or in class materials/announcements
""")

print("\n" + "=" * 80)

