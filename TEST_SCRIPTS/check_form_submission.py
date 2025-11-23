#!/usr/bin/env python3
"""
Check if the form submission might contain the password
The form asks for LASTNAME, FIRSTNAME - maybe the password is related to the submission
"""

import zipfile
import os

zip_path = "Forest Road Incident – DO NOT OPEN.zip"
extract_path = "Forest_Road_Incident_Extracted_Final"

print("=" * 70)
print("ANALYZING FORM SUBMISSION FOR PASSWORD")
print("=" * 70)

# The form is: Campus Experience Feedback Survey
# It asks for: LASTNAME, FIRSTNAME
# User's name: JOHN RAIVEN OLAZO

# Maybe the password is related to the form submission format?
# Form asks: "LASTNAME, FIRSTNAME"
# So: "OLAZO, JOHN RAIVEN" or "OLAZO, JOHN" or similar?

candidates = [
    # Form submission format
    "OLAZO, JOHN RAIVEN",
    "OLAZO, JOHN",
    "OLAZO,JOHNRAIVEN",
    "olazo, john raiven",
    "OLAZO,JOHN",
    
    # Reverse format (FIRSTNAME LASTNAME)
    "JOHN RAIVEN OLAZO",
    "JOHNRAIVENOLAZO",
    "johnraivenolazo",
    
    # With form ID or reference
    "OLAZO, JOHN RAIVEN" + "1FAIpQLSfNqmPDbXm084XoAyzN8yO7rNse17OBt1PdkYOMowFcdyAH3A",
    "OLAZO,JOHNRAIVEN" + "1FAIpQLSfNqmPDbXm084XoAyzN8yO7rNse17OBt1PdkYOMowFcdyAH3A",
    
    # Form title related
    "CampusExperienceFeedbackSurvey",
    "CampusExperience",
    "FeedbackSurvey",
    
    # Combination with reference number
    "OLAZO, JOHN RAIVEN" + "H1D-D17-D29-D38-D3NO",
    "OLAZO,JOHNRAIVEN" + "H1DD17D29D38D3NO",
]

print(f"Testing {len(candidates)} form submission related passwords...")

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
    print("\n✗ Form submission formats didn't work.")
    print("\nThe password might be:")
    print("1. In the form submission CONFIRMATION PAGE (after you submit)")
    print("2. In an EMAIL you received after submitting")
    print("3. A combination we haven't tried yet")

print("\n" + "=" * 70)
print("IMPORTANT: Check the form confirmation page!")
print("=" * 70)
print("After submitting the form, Google Forms usually shows a confirmation page.")
print("The password might be displayed there!")
print("\nPlease check:")
print("1. The confirmation page after submitting")
print("2. Your email inbox for a confirmation email")
print("3. The form's 'View responses' if you have access")
print("=" * 70)




