#!/usr/bin/env python3
"""
Try passwords based on folder details:
- Owner: elquilatan@neu.edu.ph
- Modified: Nov 7, 2025
- Created: Nov 7, 2025
- Folder name: "Watts J - Final Report for Bear Den 09-13-1987"

Also try very simple passwords we might have missed
"""

import zipfile
import os

zip_path = "F89E9HWEFLKJ32.zip"
extract_path = "F89E9HWEFLKJ32_Extracted"

# Passwords based on folder details and very simple ones
new_passwords = [
    # Owner name variations
    "elquilatan",
    "ELQUILATAN",
    "Elquilatan",
    
    # Dates from folder
    "Nov7",
    "nov7",
    "NOV7",
    "Nov72025",
    "nov72025",
    "11072025",  # Nov 7, 2025
    "1172025",
    "2025",
    
    # Very simple - might have missed
    "watts",
    "Watts",
    "WATTS",
    "1987",
    "bearden",
    "Bearden",
    "BEARDEN",
    "report",
    "Report",
    "REPORT",
    "final",
    "Final",
    "FINAL",
    
    # Date from report (09-13-1987)
    "09131987",
    "9131987",
    "091387",
    "91387",
    
    # Simple combinations
    "watts1987",
    "Watts1987",
    "WATTS1987",
    "bearden1987",
    "Bearden1987",
    "report1987",
    "Report1987",
    
    # Folder name - very simple
    "WattsJ",
    "wattsj",
    "WATTSJ",
    "BearDen",
    "bearden",
    "BEARDEN",
    
    # Maybe it's just the date?
    "1987",
    "87",
    "0913",
    "913",
    
    # Maybe it's the author's initials?
    "WJ",
    "wj",
    "WattsJ",
    
    # Maybe it's related to "Final Report"?
    "FinalReport",
    "finalreport",
    "FINALREPORT",
    "Final",
    "final",
    
    # Maybe it's "Bear Den"?
    "BearDen",
    "bearden",
    "BEARDEN",
    "Bear",
    "bear",
    "Den",
    "den",
    
    # Maybe it's the filename itself?
    "F89E9HWEFLKJ32",
    "f89e9hweflkj32",
    
    # Maybe it's empty? (no password)
    "",
]

print("=" * 70)
print("TRYING PASSWORDS BASED ON FOLDER DETAILS")
print("=" * 70)
print("\nFolder Details:")
print("  Owner: elquilatan@neu.edu.ph")
print("  Modified: Nov 7, 2025")
print("  Created: Nov 7, 2025")
print("  Folder: 'Watts J - Final Report for Bear Den 09-13-1987'")
print(f"\nTrying {len(new_passwords)} passwords...\n")

if not os.path.exists(extract_path):
    os.makedirs(extract_path)

success = False
for i, password in enumerate(new_passwords, 1):
    try:
        with zipfile.ZipFile(zip_path, 'r') as zf:
            zf.extractall(extract_path, pwd=password.encode('utf-8') if password else None)
            print(f"\n✅✅✅ SUCCESS! Password found: '{password}' ✅✅✅")
            print(f"Attempt #{i}")
            success = True
            
            print("\n" + "=" * 70)
            print("EXTRACTED FILES:")
            print("=" * 70)
            for root, dirs, files in os.walk(extract_path):
                for file in files:
                    file_path = os.path.join(root, file)
                    rel_path = file_path.replace(extract_path + os.sep, '')
                    size = os.path.getsize(file_path)
                    print(f"  - {rel_path} ({size:,} bytes)")
            break
    except RuntimeError:
        if i % 10 == 0:
            print(f"  Attempted {i} passwords...")
        pass
    except Exception as e:
        if "password" not in str(e).lower() and "Bad" not in str(e):
            print(f"  Error with '{password}': {e}")

if not success:
    print(f"\n❌ Tried {len(new_passwords)} more passwords - still not found")
    print("\n" + "=" * 70)
    print("PASSWORD STILL NOT FOUND")
    print("=" * 70)
    print("""
The password is NOT in:
- Folder details (no description found)
- Owner name
- Folder dates
- Simple words

PLEASE CHECK:
1. ✅ Are there OTHER FILES in the "Watts J - Final Report..." folder?
   - Open the folder and check all files
   - Maybe there's a text file with the password
   - Maybe there's a document with hints

2. ✅ Check the folder name VERY CAREFULLY
   - Look for any hidden characters
   - Check if there's a specific format

3. ✅ Check if the password is in the PDF filename itself
   - The PDF is: F89E9HWEFLKJ32.pdf
   - Maybe decode this somehow?

4. ✅ Ask your professor
   - Maybe password was given in class/email
   - Check assignment instructions

5. ✅ Try opening the folder and checking ALL files inside
   - There might be a README.txt or password.txt file
   - Or another document with the password
""")

print("\n" + "=" * 70)




