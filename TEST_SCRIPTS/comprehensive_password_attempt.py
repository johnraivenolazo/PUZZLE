#!/usr/bin/env python3
"""
Try ALL possible passwords - including puzzle-related ones
Maybe the password is something we already found in the puzzle
"""

import zipfile
import os

zip_path = "F89E9HWEFLKJ32.zip"
extract_path = "F89E9HWEFLKJ32_Extracted"

# Comprehensive password list - ALL possibilities
all_passwords = [
    # From puzzle solution
    "thedenisopen",
    "THEDENISOPEN",
    "thedenisopen_",
    "the den is open",
    
    # Previous ZIP password
    "ROAD6120",
    
    # Folder name - exact
    "Watts J - Final Report for Bear Den 09-13-1987",
    "Watts J Final Report for Bear Den 09-13-1987",
    
    # Folder name - no spaces/dashes
    "WattsJFinalReportforBearDen09131987",
    "wattsjfinalreportforbearden09131987",
    "WATTSJFINALREPORTFORBEARDEN09131987",
    
    # Folder name - abbreviated
    "WattsJFinalReportBearDen1987",
    "wattsjfinalreportbearden1987",
    "WattsJFinalReport1987",
    "wattsjfinalreport1987",
    
    # Simple combinations
    "WattsJBearDen1987",
    "wattsjbearden1987",
    "WattsBearDen1987",
    "wattsbearden1987",
    "BearDen1987",
    "bearden1987",
    
    # Date only
    "09131987",
    "19870913",
    "1987",
    "091387",
    "9131987",
    
    # Author only
    "WattsJ",
    "wattsj",
    "WATTSJ",
    "Watts",
    "watts",
    "WATTS",
    
    # Report only
    "FinalReport",
    "finalreport",
    "FINALREPORT",
    "Report",
    "report",
    
    # Location only
    "BearDen",
    "bearden",
    "BEARDEN",
    "Bear Den",
    "beardenden",
    
    # Den 13
    "Den13",
    "den13",
    "DEN13",
    "Den 13",
    
    # Combinations
    "WattsJ1987",
    "wattsj1987",
    "Watts1987",
    "watts1987",
    "Report1987",
    "report1987",
    "FinalReport1987",
    "finalreport1987",
    
    # With underscores
    "Watts_J_Final_Report_for_Bear_Den_09_13_1987",
    "watts_j_final_report_for_bear_den_09_13_1987",
    "WattsJ_FinalReport_BearDen_1987",
    
    # Very simple
    "watts",
    "1987",
    "bearden",
    "report",
    "den13",
    "final",
    
    # Maybe it's the filename itself?
    "F89E9HWEFLKJ32",
    "f89e9hweflkj32",
]

print("=" * 70)
print("COMPREHENSIVE PASSWORD ATTEMPT")
print("=" * 70)
print(f"\nTrying {len(all_passwords)} passwords...\n")

if not os.path.exists(extract_path):
    os.makedirs(extract_path)

success = False
attempted = 0
for password in all_passwords:
    attempted += 1
    try:
        with zipfile.ZipFile(zip_path, 'r') as zf:
            zf.extractall(extract_path, pwd=password.encode('utf-8'))
            print(f"\n✅✅✅ SUCCESS! Password found: '{password}' ✅✅✅")
            print(f"Attempted {attempted} passwords before success")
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
        if attempted % 20 == 0:
            print(f"  Attempted {attempted} passwords...")
        pass  # Wrong password
    except Exception as e:
        if "password" not in str(e).lower():
            print(f"  Error: {e}")

if not success:
    print(f"\n❌ Tried {attempted} passwords - none worked")
    print("\n" + "=" * 70)
    print("PASSWORD NOT FOUND - NEXT STEPS")
    print("=" * 70)
    print("""
The password is NOT in:
- Puzzle solution codes
- Folder name variations
- Date/author/location combinations
- Simple words

PLEASE CHECK:
1. ✅ Google Drive folder description (right-click folder → View details)
2. ✅ Folder comments (if any)
3. ✅ Check if there are OTHER FILES in the "Watts J - Final Report..." folder
4. ✅ Check the folder name for any hidden characters or formatting
5. ✅ Ask your professor - maybe password was given separately

The password might be:
- In the folder description/comments
- In another file in the same folder
- Something your professor told you directly
- A very specific format we haven't tried
""")

print("\n" + "=" * 70)




