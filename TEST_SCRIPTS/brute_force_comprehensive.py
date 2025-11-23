#!/usr/bin/env python3
"""
Comprehensive Brute Force for ZIP Password
Using all findings from the puzzle
"""

import zipfile
import itertools
import csv

print("=" * 70)
print("COMPREHENSIVE ZIP PASSWORD BRUTE FORCE")
print("=" * 70)

zip_path = "Forest Road Incident – DO NOT OPEN.zip"
extract_path = "Forest_Road_Incident_Extracted"

# 1. Basic Candidates
candidates = [
    "SEND YOUR FULL REAL NAME",
    "SENDYOURFULLREALNAME",
    "sendyourfullrealname",
    "SendYourFullRealName",
    "FULL REAL NAME",
    "FULLREALNAME",
    "YOUR FULL REAL NAME",
    "YOURFULLREALNAME",
    "REAL NAME",
    "REALNAME",
]

# 2. From Reference Numbers
refs = [
    "H1D-D17-D29-D38-D3NO",
    "H1DD17D29D38D3NO",
    "H1D-D17-D29-D38-D3N-O",
    "H1D-D17-D29-D38-D3NL",
    "H1DD17D29D38D3NL",
    "H1D1D9D2F3D",
    "H1D-D17-D29-D38-D3N_",
]
candidates.extend(refs)

# 3. From Spreadsheet Data (Hex Decodes)
hex_decodes = [
    "09f3jreoifjlsdfalq23f",  # Row 37
    "ojdfs83f83flfwqdfafs",  # Row 40
    "facebook.com.com.com",
    "facebook.com",
    "youtube.com",
    "https://youtube.com/",
    "check",
    "camera",
    "recovery",
    "checkcamerarecovery",
    "CheckCameraRecovery",
    "LeftCampsiteEarly",
    "Left campsite early",
]
candidates.extend(hex_decodes)

# 4. From Missing Persons
people = [
    "Avery K. Price", "Avery Price", "Avery",
    "Alex P. Carter", "Alex Carter", "Alex",
    "Zoe L. Ramirez", "Zoe Ramirez", "Zoe",
    "B47", "B48", "B49",
    "B47: Avery K. Price",
    "B48: Alex P. Carter",
    "B49: Zoe L. Ramirez",
]
candidates.extend(people)

# 5. From Animals/Symbols
animals = ["Hawk", "Fox", "Wolf", "Boar", "Serpent", "Observer", "Bear", "Eagle"]
candidates.extend(animals)
# Combinations
candidates.append("HawkFoxWolfBoarSerpentObserver")
candidates.append("HawkFoxWolfBearEagle")

# 6. From Locations
locations = [
    "Bearden Ridge",
    "Forest Rd",
    "Bearden Ridge, Forest Rd",
    "Northern Forest",
    "Northern Forest Disappearances",
    "Northern Forest Disappearances - 2024",
]
candidates.extend(locations)

# 7. Reference Numbers from Spreadsheet (Column E)
try:
    with open("spreadsheet_data.csv", "r", encoding="utf-8") as f:
        reader = csv.reader(f)
        next(reader) # Skip header
        for row in reader:
            if len(row) >= 5:
                candidates.append(row[4]) # Hex string
except:
    pass

# 8. Variations (lowercase, uppercase, no spaces)
expanded_candidates = []
for pwd in candidates:
    if pwd:
        expanded_candidates.append(pwd)
        expanded_candidates.append(pwd.lower())
        expanded_candidates.append(pwd.upper())
        if " " in pwd:
            expanded_candidates.append(pwd.replace(" ", ""))
            expanded_candidates.append(pwd.replace(" ", "").lower())
            expanded_candidates.append(pwd.replace(" ", "").upper())

# Remove duplicates
final_candidates = list(set(expanded_candidates))
print(f"Testing {len(final_candidates)} passwords...")

# Try extraction
found = False
with zipfile.ZipFile(zip_path, 'r') as zip_ref:
    for i, pwd in enumerate(final_candidates):
        try:
            if i % 100 == 0:
                print(f"Progress: {i}/{len(final_candidates)}")
                
            # Try decoding
            pwd_bytes = str(pwd).encode('utf-8')
            zip_ref.extractall(extract_path, pwd=pwd_bytes)
            
            print(f"\n✓✓✓ SUCCESS! PASSWORD FOUND: {pwd}")
            found = True
            break
        except (RuntimeError, zipfile.BadZipFile):
            # Incorrect password
            continue
        except Exception as e:
            pass

if not found:
    print("\n✗ Password not found in the generated list.")
    
    # Try one more specific pattern: "Observer" related
    print("Trying Observer combinations...")
    observer_pwds = ["Observer", "The Observer", "TheObserver", "OBSERVER"]
    
    with zipfile.ZipFile(zip_path, 'r') as zip_ref:
        for pwd in observer_pwds:
            try:
                zip_ref.extractall(extract_path, pwd=pwd.encode('utf-8'))
                print(f"\n✓✓✓ SUCCESS! Password found: {pwd}")
                found = True
                break
            except:
                pass

if found:
    print(f"\nFiles extracted to: {extract_path}")
    print("Listing files:")
    import os
    for root, dirs, files in os.walk(extract_path):
        for file in files:
            print(f"  - {file}")
else:
    print("\nStill locked. We might need to find the password elsewhere.")
    print("Possibility: The password is YOUR ACTUAL NAME (if you are the player)")

print("\n" + "=" * 70)




