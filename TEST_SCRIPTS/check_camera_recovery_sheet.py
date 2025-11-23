#!/usr/bin/env python3
"""
Check Camera Recovery sheet in XLSX - maybe password is there!
We found this sheet earlier and it has the pattern H1D1D9D2F3D
"""

import zipfile
import os
import openpyxl

zip_path = "Forest Road Incident – DO NOT OPEN.zip"
extract_path = "Forest_Road_Incident_Extracted_Final"
xlsx_path = "Northern Forest Disappearances - 2024.xlsx"

print("=" * 70)
print("CHECKING CAMERA RECOVERY SHEET FOR PASSWORD CLUE")
print("=" * 70)

# Load Camera Recovery sheet
try:
    wb = openpyxl.load_workbook(xlsx_path, data_only=True)
    if 'Camera Recovery' in wb.sheetnames:
        ws = wb['Camera Recovery']
        print("\nCamera Recovery sheet found!")
        print(f"Max row: {ws.max_row}, Max column: {ws.max_column}")
        
        print("\nAll entries in Camera Recovery sheet:")
        camera_recovery_data = []
        for row_idx in range(1, ws.max_row + 1):
            time_val = ws.cell(row=row_idx, column=1).value
            entry_val = ws.cell(row=row_idx, column=2).value
            
            if entry_val:
                entry_str = str(entry_val).strip()
                camera_recovery_data.append(entry_str)
                print(f"  Row {row_idx}: {entry_str[:80]}...")
        
        # Try combinations from Camera Recovery sheet
        candidates = []
        
        # All readable text entries
        for entry in camera_recovery_data:
            if entry and len(entry) > 3 and entry.isprintable():
                # Clean entry
                clean = ''.join(c for c in entry if c.isprintable() and c not in '\n\r\t')
                if len(clean) > 3:
                    candidates.append(clean)
                    candidates.append(clean.replace(" ", ""))
                    candidates.append(clean.lower())
                    candidates.append(clean.upper())
        
        # Sheet name variations
        candidates.extend([
            "Camera Recovery",
            "CameraRecovery",
            "camerarecovery",
            "CAMERA RECOVERY",
        ])
        
        # Pattern from sheet
        if "H1D1D9D2F3D" in str(camera_recovery_data):
            candidates.extend([
                "H1D1D9D2F3D",
                "h1d1d9d2f3d",
                "H1D-1D-9D-2F-3D",
            ])
        
        # "WHERE THE ROAD LEADS" variations
        if any("WHERE THE ROAD LEADS" in str(e) for e in camera_recovery_data):
            candidates.extend([
                "WHERE THE ROAD LEADS",
                "WHERETHEROADLEADS",
                "wheretheroadleads",
            ])
        
        # Remove duplicates
        candidates = list(set(candidates))
        candidates = [c for c in candidates if c and len(c) > 0 and len(c) < 200]
        
        print(f"\nGenerated {len(candidates)} password candidates from Camera Recovery sheet")
        print(f"\nFirst 20 candidates:")
        for i, c in enumerate(candidates[:20], 1):
            print(f"  {i}. {c[:60]}...")
        
        print(f"\n\nTrying {len(candidates)} passwords from Camera Recovery sheet...")
        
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
                    if (i + 1) % 20 == 0:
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
            print(f"\n✗ None of the {len(candidates)} Camera Recovery passwords worked.")
    
    else:
        print("⚠ 'Camera Recovery' sheet not found in XLSX file.")
    
    wb.close()
    
except Exception as e:
    print(f"✗ Error reading XLSX file: {e}")

print("\n" + "=" * 70)




