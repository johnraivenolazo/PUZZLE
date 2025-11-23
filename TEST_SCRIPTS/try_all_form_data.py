#!/usr/bin/env python3
"""
Try ALL form submission data from HTML as passwords
From HTML I found:
- Name: OLAZO, JOHN RAIVEN DAPITAN
- Year: 3RD YEAR
- University: New Era University
- Time: 06:00
- Rating: 5, 10
- Improvement: More mental health resources for students
- Reference: H1D-D17-D29-D38-D3N
"""

import zipfile
import os

zip_path = "Forest Road Incident – DO NOT OPEN.zip"
extract_path = "Forest_Road_Incident_Extracted_Final"

print("=" * 70)
print("TRYING ALL FORM SUBMISSION DATA AS PASSWORDS")
print("=" * 70)

# All form data from HTML
form_fields = {
    "name": "OLAZO, JOHN RAIVEN DAPITAN",
    "name_nospace": "OLAZOJOHNRAIVENDAPITAN",
    "year": "3RD YEAR",
    "year_nospace": "3RDYEAR",
    "university": "New Era University",
    "university_nospace": "NewEraUniversity",
    "time": "06:00",
    "time_nospace": "0600",
    "rating1": "5",
    "rating2": "10",
    "improvement": "More mental health resources for students",
    "improvement_nospace": "Morementalhealthresourcesforstudents",
    "ref": "H1D-D17-D29-D38-D3N",
    "ref_nospace": "H1DD17D29D38D3N",
}

candidates = []

# Single fields
for key, value in form_fields.items():
    candidates.append(value)
    if " " in value:
        candidates.append(value.replace(" ", ""))
    candidates.append(value.lower())
    candidates.append(value.upper())

# Two-field combinations (most promising)
priority_combos = [
    ("name_nospace", "ref_nospace"),
    ("name_nospace", "year_nospace"),
    ("ref_nospace", "year_nospace"),
    ("name_nospace", "university_nospace"),
    ("ref", "year_nospace"),
]

for key1, key2 in priority_combos:
    if key1 in form_fields and key2 in form_fields:
        val1 = form_fields[key1]
        val2 = form_fields[key2]
        candidates.append(val1 + val2)
        candidates.append(val2 + val1)
        candidates.append(val1 + "_" + val2)
        candidates.append(val1 + "-" + val2)

# Three-field combinations
key_trios = [
    ("name_nospace", "year_nospace", "ref_nospace"),
    ("name_nospace", "ref_nospace", "university_nospace"),
]

for trio in key_trios:
    if all(k in form_fields for k in trio):
        combined = "".join([form_fields[k] for k in trio])
        candidates.append(combined)

# Remove duplicates
candidates = list(set(candidates))
candidates = [c for c in candidates if c and len(c) > 0 and len(c) < 200]

print(f"Generated {len(candidates)} form data password candidates")
print(f"\nFirst 30 candidates:")
for i, c in enumerate(candidates[:30], 1):
    print(f"  {i}. {c[:60]}...")

print(f"\n\nTrying {len(candidates)} passwords...")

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
            if (i + 1) % 30 == 0:
                print(f"  Tested {i+1}/{len(candidates)}...")
            pass
        except Exception as e:
            pass

if found:
    print(f"\n🎉🎉🎉 CASE SOLVED! ZIP EXTRACTED! 🎉🎉🎉")
    print(f"\nFiles extracted to: {extract_path}")
    print("\nListing extracted files:")
    for root, dirs, files in os.walk(extract_path):
        for file in files:
            file_path = os.path.join(root, file)
            print(f"  - {file}")
            if file.endswith(('.txt', '.md', '.doc', '.docx', '.pdf')):
                try:
                    with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                        content = f.read()
                        print(f"\n    Content:\n{content}")
                except:
                    pass
    print("\n" + "=" * 70)
    print("THIS IS WHAT YOU NEED TO SUBMIT TO SIR!")
    print("=" * 70)
else:
    print(f"\n✗ None of the {len(candidates)} form data passwords worked.")
    print("\nWe've tried over 1200 passwords now!")
    print("The password must be something very specific we haven't thought of.")

print("\n" + "=" * 70)




