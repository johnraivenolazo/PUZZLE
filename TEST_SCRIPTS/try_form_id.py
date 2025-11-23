#!/usr/bin/env python3
"""
Try the Campus Experience Feedback Survey form ID as password
"""

import zipfile
import os

zip_path = "Forest Road Incident – DO NOT OPEN.zip"
extract_path = "Forest_Road_Incident_Extracted_Final"

print("=" * 70)
print("TRYING FORM ID AS PASSWORD")
print("=" * 70)

# Form ID from Campus Experience Feedback Survey
form_id = "1FAIpQLSfNqmPDbXm084XoAyzN8yO7rNse17OBt1PdkYOMowFcdyAH3A"

candidates = [
    # Full form ID
    form_id,
    form_id.lower(),
    form_id.upper(),
    
    # Parts of form ID
    form_id[:20],  # First 20 chars
    form_id[20:40],  # Middle part
    form_id[-20:],  # Last 20 chars
    
    # Form ID with name
    form_id + "OLAZO,JOHNRAIVEN",
    "OLAZO,JOHNRAIVEN" + form_id,
    
    # Form ID with reference number
    form_id + "H1D-D17-D29-D38-D3NO",
    "H1D-D17-D29-D38-D3NO" + form_id,
    
    # Short form ID (first part)
    "1FAIpQLSfNqmPDbXm084XoAyzN8yO7rNse17OBt1PdkYOMowFcdyAH3A"[:30],
    "1FAIpQLSfNqmPDbXm084XoAyzN8yO7rNse17OBt1PdkYOMowFcdyAH3A"[:25],
    "1FAIpQLSfNqmPDbXm084XoAyzN8yO7rNse17OBt1PdkYOMowFcdyAH3A"[:20],
]

print(f"Testing {len(candidates)} form ID password variations...")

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
            if (i + 1) % 5 == 0:
                print(f"  Tested {i+1}/{len(candidates)}...")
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
    print("\n✗ Form ID didn't work as password.")
    print("\n" + "=" * 70)
    print("CRITICAL QUESTION:")
    print("=" * 70)
    print("After you submitted the Campus Experience Feedback Survey,")
    print("what did the CONFIRMATION PAGE say?")
    print("\nThe password is most likely displayed on that confirmation page!")
    print("Please check:")
    print("1. The confirmation message after submitting")
    print("2. Your email inbox for confirmation emails")
    print("3. Any text/instructions shown after submission")
    print("=" * 70)

print("\n" + "=" * 70)




