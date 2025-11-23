#!/usr/bin/env python3
"""
Try more password combinations for F89E9HWEFLKJ32.zip
Focus on date, author, and location combinations
"""

import zipfile
import os

zip_path = "F89E9HWEFLKJ32.zip"
extract_path = "F89E9HWEFLKJ32_Extracted"

# More password combinations to try
more_passwords = [
    # Date variations
    "09131987",
    "091387",
    "9131987",
    "91387",
    "09/13/1987",
    "09-13-87",
    "september131987",
    "sep131987",
    
    # Author + Date
    "wattsj1987",
    "watts1987",
    "wattsj09131987",
    "watts09131987",
    "jwatts1987",
    
    # Bear Den + Date
    "bearden1987",
    "bearden09131987",
    "bearden091387",
    "beardenden1987",
    "beardenden09131987",
    
    # Den 13 + Date
    "den131987",
    "den1309131987",
    "den13091387",
    "den13sep1987",
    
    # Location + Date
    "sectorb121987",
    "sectorb1209131987",
    "beardenridge1987",
    
    # Report variations
    "finalreport1987",
    "finalreport09131987",
    "wattsfinalreport",
    "bear den report",
    "beardendenreport",
    
    # Simple combinations
    "wattsbear",
    "bearwatts",
    "wattsden",
    "denwatts",
    "finalreport",
    "report1987",
    
    # All caps/lowercase variations
    "WATTSJ1987",
    "BEARDEN1987",
    "DEN131987",
    
    # With underscores/dashes
    "watts_j_1987",
    "bear_den_1987",
    "den_13_1987",
    "watts-j-1987",
    "bear-den-1987",
    
    # Other possibilities
    "finalreport",
    "wattsreport",
    "beardenreport",
    "report",
    "1987report",
]

print("=" * 70)
print("TRYING MORE PASSWORD COMBINATIONS")
print("=" * 70)

if not os.path.exists(extract_path):
    os.makedirs(extract_path)

success = False
for password in more_passwords:
    try:
        with zipfile.ZipFile(zip_path, 'r') as zf:
            zf.extractall(extract_path, pwd=password.encode('utf-8'))
            print(f"\n✅✅✅ SUCCESS! Password found: '{password}' ✅✅✅")
            success = True
            
            print("\n" + "=" * 70)
            print("EXTRACTED FILES:")
            print("=" * 70)
            for root, dirs, files in os.walk(extract_path):
                for file in files:
                    file_path = os.path.join(root, file)
                    rel_path = file_path.replace(extract_path + os.sep, '')
                    print(f"  - {rel_path}")
                    size = os.path.getsize(file_path)
                    print(f"    Size: {size:,} bytes")
            break
    except RuntimeError as e:
        if "Bad password" in str(e) or "password" in str(e).lower():
            pass  # Wrong password, continue
        else:
            print(f"❌ '{password}' - Error: {e}")
    except Exception as e:
        print(f"❌ '{password}' - Error: {e}")

if not success:
    print("\n" + "=" * 70)
    print("STILL NOT FOUND - CHECKING JOURNAL FOR CLUES")
    print("=" * 70)
    
    # Read journal to find clues
    try:
        with open("BRN_OBS47_Journal_Kessler_EXTRACTED.txt", 'r', encoding='utf-8') as f:
            journal = f.read()
        
        # Look for date patterns
        dates = []
        import re
        date_patterns = [
            r'\d{1,2}[-/]\d{1,2}[-/]\d{2,4}',  # MM-DD-YYYY
            r'\d{4}[-/]\d{1,2}[-/]\d{1,2}',  # YYYY-MM-DD
        ]
        
        for pattern in date_patterns:
            matches = re.findall(pattern, journal)
            dates.extend(matches)
        
        if dates:
            print("\nDates found in journal:")
            for date in set(dates):
                print(f"  - {date}")
                # Try as password
                password_variants = [
                    date.replace('-', ''),
                    date.replace('/', ''),
                    date.replace('-', '').replace('/', ''),
                ]
                for pwd in password_variants:
                    try:
                        with zipfile.ZipFile(zip_path, 'r') as zf:
                            zf.extractall(extract_path, pwd=pwd.encode('utf-8'))
                            print(f"\n✅✅✅ SUCCESS! Password: '{pwd}' ✅✅✅")
                            success = True
                            break
                    except:
                        pass
                if success:
                    break
        
        # Look for "Watts" mentions
        if "watts" in journal.lower():
            print("\n'Watts' mentioned in journal - checking context...")
            watts_context = re.findall(r'.{0,100}watts.{0,100}', journal, re.IGNORECASE)
            for ctx in watts_context[:3]:
                print(f"  {ctx[:150]}...")
        
    except Exception as e:
        print(f"Error reading journal: {e}")

if not success:
    print("\n" + "=" * 70)
    print("PASSWORD STILL NOT FOUND")
    print("=" * 70)
    print("""
The ZIP file contains: F89E9HWEFLKJ32.pdf

Possible password sources:
1. Check the Google Drive folder for password hints
2. Check if there's a password in the PDF filename itself
3. The date "09-13-1987" might be encoded differently
4. Check if "Watts J" has a specific format
5. The filename "F89E9HWEFLKJ32" might decode to the password

Try manually:
- Check the Google Drive folder description/comments
- Check if there's a password hint in the folder name
- The password might be in the journal around "Bear Den" references
""")

print("\n" + "=" * 70)




