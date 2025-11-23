#!/usr/bin/env python3
"""
Try passwords based on the FULL folder name:
"Watts J - Final Report for Bear Den 09-13-1987"
"""

import zipfile
import os

zip_path = "F89E9HWEFLKJ32.zip"
extract_path = "F89E9HWEFLKJ32_Extracted"

# Passwords based on FULL folder name
folder_name_passwords = [
    # Full folder name variations
    "Watts J - Final Report for Bear Den 09-13-1987",
    "Watts J Final Report for Bear Den 09-13-1987",
    "WattsJFinalReportforBearDen09-13-1987",
    "wattsjfinalreportforbearden09-13-1987",
    "WATTSJFINALREPORTFORBEARDEN09-13-1987",
    
    # Without dashes/spaces
    "WattsJFinalReportforBearDen09131987",
    "wattsjfinalreportforbearden09131987",
    "WATTSJFINALREPORTFORBEARDEN09131987",
    
    # Abbreviated
    "WattsJFinalReportBearDen1987",
    "wattsjfinalreportbearden1987",
    "WattsJFinalReport1987",
    "wattsjfinalreport1987",
    
    # Key words only
    "WattsJBearDen1987",
    "wattsjbearden1987",
    "WattsBearDen1987",
    "wattsbearden1987",
    
    # With underscores
    "Watts_J_Final_Report_for_Bear_Den_09-13-1987",
    "watts_j_final_report_for_bear_den_09_13_1987",
    "WattsJ_FinalReport_BearDen_1987",
    
    # Date variations with full name
    "WattsJFinalReportBearDen09131987",
    "WattsJFinalReportBearDen19870913",
    "WattsJFinalReportBearDen9131987",
    
    # Simple combinations
    "WattsJFinalReport",
    "wattsjfinalreport",
    "FinalReportBearDen",
    "finalreportbearden",
    "WattsJBearDen",
    "wattsjbearden",
    
    # Report variations
    "WattsJReportBearDen1987",
    "wattsjreportbearden1987",
    "ReportBearDen1987",
    "reportbearden1987",
]

print("=" * 70)
print("TRYING PASSWORDS BASED ON FULL FOLDER NAME")
print("=" * 70)
print("\nFolder name: 'Watts J - Final Report for Bear Den 09-13-1987'")
print("Trying variations...\n")

if not os.path.exists(extract_path):
    os.makedirs(extract_path)

success = False
for password in folder_name_passwords:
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
                    size = os.path.getsize(file_path)
                    print(f"  - {rel_path} ({size:,} bytes)")
                    
                    # If it's a PDF, try to get info
                    if file.endswith('.pdf'):
                        print(f"    → PDF file found!")
            break
    except RuntimeError:
        pass  # Wrong password, continue
    except Exception as e:
        if "password" not in str(e).lower() and "Bad" not in str(e):
            print(f"  Error with '{password[:50]}...': {e}")

if not success:
    print("\n" + "=" * 70)
    print("TRYING SIMPLER VARIATIONS")
    print("=" * 70)
    
    # Try even simpler
    simple_variations = [
        "WattsJFinalReport",
        "wattsjfinalreport",
        "FinalReport1987",
        "finalreport1987",
        "WattsJ1987",
        "wattsj1987",
        "BearDen1987",
        "bearden1987",
        "WattsJBearDen",
        "wattsjbearden",
        "FinalReport",
        "finalreport",
    ]
    
    for password in simple_variations:
        try:
            with zipfile.ZipFile(zip_path, 'r') as zf:
                zf.extractall(extract_path, pwd=password.encode('utf-8'))
                print(f"\n✅✅✅ SUCCESS! Password found: '{password}' ✅✅✅")
                success = True
                break
        except:
            pass

if not success:
    print("\n" + "=" * 70)
    print("PASSWORD STILL NOT FOUND")
    print("=" * 70)
    print("""
The ZIP file is in folder: "Watts J - Final Report for Bear Den 09-13-1987"

Please check:
1. Folder description (right-click folder → View details)
2. Folder comments
3. Check if there are other files in the folder that might have hints
4. The password might be case-sensitive or have special characters

Try manually:
- Check the folder description/comments in Google Drive
- Look for any text or hints in the folder interface
- Check if there's a password hint in the folder name itself
""")

print("\n" + "=" * 70)




