#!/usr/bin/env python3
"""
Since the underscore is a link, maybe the password is:
1. The value in the cell the underscore points to
2. A combination of the reference number and something from that cell
3. The confirmation message itself
"""

import zipfile
import os

zip_path = "Forest Road Incident – DO NOT OPEN.zip"
extract_path = "Forest_Road_Incident_Extracted_Final"

print("=" * 70)
print("TRYING PASSWORD BASED ON UNDERSCORE LINK")
print("=" * 70)

# The reference number is: H1D-D17-D29-D38-D3N_
# The underscore links to spreadsheet
# Maybe it points to a specific cell?

# Based on the pattern, maybe it points to:
# - Cell D3N? (But that doesn't exist, maybe D3?)
# - Or maybe the underscore means "check the cell after D3"?
# - Or maybe it's asking us to look at Row 3, Column N?

# From our spreadsheet analysis:
# D3 = "Left campsite early" (from List of Disappearances)
# D3 = "2024-03-15 00:00:00" (from Forest Flora Inventory)
# D3 = "462.5625" (from Den 13 Sighting Report)

candidates = [
    # Maybe the password is the value from D3?
    "Left campsite early",
    "leftcampsiteearly",
    "LeftCampsiteEarly",
    "2024-03-15",
    "462.5625",
    
    # Or maybe it's asking us to combine reference number with D3 value?
    "H1D-D17-D29-D38-D3N_Left campsite early",
    "H1D-D17-D29-D38-D3N_leftcampsiteearly",
    "H1DD17D29D38D3N_Leftcampsiteearly",
    
    # Or maybe the underscore means "the missing symbol"?
    # We had ambiguity between O and L
    # Maybe the password includes both?
    "H1D-D17-D29-D38-D3N_O",
    "H1D-D17-D29-D38-D3N_L",
    "H1D-D17-D29-D38-D3NO",
    "H1D-D17-D29-D38-D3NL",
    
    # Or maybe it's the confirmation message itself?
    "Thank you for your feedback",
    "Thankyouforyourfeedback",
    "Your response will be recorded",
    "Yourresponsewillberecorded",
    
    # Or combination
    "ThankyouforyourfeedbackH1D-D17-D29-D38-D3N_",
]

print(f"Testing {len(candidates)} password variations...")

found = False
with zipfile.ZipFile(zip_path, 'r') as zip_ref:
    for i, pwd in enumerate(candidates):
        try:
            pwd_bytes = str(pwd).encode('utf-8')
            zip_ref.extractall(extract_path, pwd=pwd_bytes)
            print(f"\n✓✓✓ SUCCESS! PASSWORD FOUND: '{pwd}'")
            found = True
            break
        except (RuntimeError, zipfile.BadZipFile):
            print(f"  ✗ {pwd[:50]}...")
            pass
        except Exception as e:
            pass

if found:
    print(f"\nFiles extracted to: {extract_path}")
    print("Listing extracted files:")
    for root, dirs, files in os.walk(extract_path):
        for file in files:
            print(f"  - {file}")
else:
    print("\n✗ None of these worked.")
    print("\nPlease tell me:")
    print("1. What happens when you click the underscore?")
    print("2. What cell does it point to in the spreadsheet?")
    print("3. What value is in that cell?")

print("\n" + "=" * 70)




