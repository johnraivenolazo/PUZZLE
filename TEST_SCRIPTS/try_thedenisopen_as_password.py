#!/usr/bin/env python3
"""
Try thedenisopen as password for F89E9HWEFLKJ32.zip
Also check what the [REDACTED] section means
"""

import zipfile
import os
import re

print("=" * 80)
print("🔑 TRYING THEDENISOPEN AS ZIP PASSWORD")
print("=" * 80)

zip_path = "F89E9HWEFLKJ32.zip"
extract_path = "F89E9HWEFLKJ32_Extracted"

# Try thedenisopen with all variations
passwords = [
    "thedenisopen",
    "THEDENISOPEN",
    "TheDenIsOpen",
    "TheDenIsOpen",
    "the_den_is_open",
    "thedenisopen__",
    "__thedenisopen",
    "thedenisopen__thedenisopen",
]

print(f"\n🔑 Trying {len(passwords)} password variations...\n")

if not os.path.exists(extract_path):
    os.makedirs(extract_path)

success = False
for i, password in enumerate(passwords, 1):
    print(f"  Trying #{i}: '{password}'...", end=' ')
    try:
        with zipfile.ZipFile(zip_path, 'r') as zf:
            zf.extractall(extract_path, pwd=password.encode('utf-8'))
            print(f"✅✅✅ SUCCESS! ✅✅✅")
            print(f"\n" + "=" * 80)
            print("🎉🎉🎉 PASSWORD FOUND! 🎉🎉🎉")
            print("=" * 80)
            print(f"\n🔑 Password: '{password}'")
            print(f"📖 Source: Decoded from corrupted message")
            success = True
            
            print("\n" + "=" * 80)
            print("📂 EXTRACTED FILES:")
            print("=" * 80)
            for root, dirs, files in os.walk(extract_path):
                for file in files:
                    file_path = os.path.join(root, file)
                    rel_path = file_path.replace(extract_path + os.sep, '')
                    size = os.path.getsize(file_path)
                    print(f"  ✓ {rel_path} ({size:,} bytes)")
                    
                    # If it's a text file, print first few lines
                    if file.endswith(('.txt', '.md', '.docx')):
                        print(f"    → Text file - might contain submission instructions!")
            break
    except RuntimeError:
        print("❌")
        pass
    except Exception as e:
        if "password" not in str(e).lower():
            print(f"Error: {e}")
        else:
            print("❌")

if not success:
    print(f"\n❌ 'thedenisopen' variations didn't work as password")
    print("\n" + "=" * 80)
    print("💡 ANALYSIS: WHERE TO SUBMIT")
    print("=" * 80)
    
    print("""
Based on decoded corrupted message:
1. "DEN = ME IS THE SOIL" → The submission is IN the foundation/base
2. "thedenisopen__thedenisopen__..." → The answer is recursive
3. "[DATA BLOCK//RECURSIVE SEQUENCE DETECTED::]" → The pattern repeats

POSSIBLE SUBMISSION LOCATIONS:

1. Google Drive Folder Description
   → "DEN = ME IS THE SOIL" = "I am the foundation"
   → Check the BASE folder description

2. The [REDACTED] Section
   → "there's something hidden in the split between words: [REDACTED]"
   → Between "words" and "Day 88" might be the submission URL

3. Form Confirmation Email
   → Original submission form might have submission link

4. Direct to Professor
   → "thedenisopen" IS the answer - just submit it directly
""")

print("\n" + "=" * 80)
print("🔍 CHECKING [REDACTED] SECTION")
print("=" * 80)

# Check what's around [REDACTED]
journal_text = """Oh, the things we've remembered. The old names, the first hunger, the way the dirt hums when you whisper into it.

There are patterns in the decay—fractals repeating in fur, in bark, in flesh.

If I listen closely enough, I can hear the spaces between atoms—tiny, screaming echoes.

(there's something hidden in the split between words: [REDACTED])





Day 88

Den is not a place. It's a process. A folding inward."""

print("\n📝 Text around [REDACTED]:")
print("   Before: 'there's something hidden in the split between words:'")
print("   After: 'Day 88'")
print("\n💡 'Split between words' = Between 'words' and 'Day'")
print("   What's between them? [REDACTED]")
print("\n🔍 The [REDACTED] might be:")
print("   1. A hidden URL")
print("   2. Submission email")
print("   3. Form link")
print("   4. Password for ZIP (but we tried, didn't work)")
print("   5. The answer itself: 'thedenisopen'")

print("\n" + "=" * 80)

