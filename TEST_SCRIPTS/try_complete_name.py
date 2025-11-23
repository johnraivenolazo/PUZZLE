#!/usr/bin/env python3
"""
Found in form HTML: Complete name is "OLAZO, JOHN RAIVEN DAPITAN" (not just OLAZO!)
Also found other form data that might be the password
"""

import zipfile
import os

zip_path = "Forest Road Incident – DO NOT OPEN.zip"
extract_path = "Forest_Road_Incident_Extracted_Final"

print("=" * 70)
print("FOUND COMPLETE NAME IN FORM HTML!")
print("=" * 70)

# From the form HTML, I found:
form_data = {
    "complete_name": "OLAZO, JOHN RAIVEN DAPITAN",  # May DAPITAN pala!
    "name_no_comma": "OLAZOJOHNRAIVENDAPITAN",
    "name_lower": "olazo, john raiven dapitan",
    "year_level": "3RD YEAR",
    "year_level_nospace": "3RDYEAR",
    "university": "New Era University",
    "university_nospace": "NewEraUniversity",
    "time": "06:00",
    "time_nospace": "0600",
    "improvement": "More mental health resources for students",
    "improvement_nospace": "Morementalhealthresourcesforstudents",
}

print("\nForm submission data found:")
for key, value in form_data.items():
    print(f"  {key}: {value}")

candidates = [
    # Complete name (THIS IS NEW - may DAPITAN!)
    form_data["complete_name"],
    form_data["name_no_comma"],
    form_data["name_lower"],
    form_data["complete_name"].upper(),
    form_data["name_no_comma"].upper(),
    
    # Name variations
    "JOHN RAIVEN DAPITAN OLAZO",
    "JOHNRAIVENDAPITANOLAZO",
    "johnraivendapitanolazo",
    "DAPITAN",
    "dapitan",
    "DAPITANOLAZO",
    
    # Year level
    form_data["year_level"],
    form_data["year_level_nospace"],
    form_data["year_level"].lower(),
    
    # University
    form_data["university_nospace"],
    form_data["university_nospace"].lower(),
    "NEU",  # New Era University abbreviation
    
    # Combination: Name + Reference
    form_data["complete_name"] + "H1D-D17-D29-D38-D3N_",
    form_data["name_no_comma"] + "H1D-D17-D29-D38-D3N_",
    form_data["name_no_comma"] + "H1DD17D29D38D3N_",
    
    # Combination: Year + Reference
    form_data["year_level_nospace"] + "H1D-D17-D29-D38-D3N_",
    
    # Combination: University + Reference
    form_data["university_nospace"] + "H1D-D17-D29-D38-D3N_",
    
    # Maybe just the complete name format?
    "LASTNAME, FIRSTNAME MIDDLENAME",
    "LASTNAME,FIRSTNAMEMIDDLENAME",
    
    # Or the submission itself?
    form_data["complete_name"] + form_data["year_level_nospace"],
]

print(f"\nTesting {len(candidates)} passwords with COMPLETE NAME...")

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
            print(f"  ✗ {pwd[:60]}...")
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
            # Read and show content
            if file.endswith(('.txt', '.md', '.doc', '.docx')):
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
    print("\n✗ Complete name passwords didn't work.")
    print("\nLet me try more combinations with the complete name...")

print("\n" + "=" * 70)




