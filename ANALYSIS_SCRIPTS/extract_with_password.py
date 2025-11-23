#!/usr/bin/env python3
"""
EXTRACTING ZIP FILE WITH PASSWORD: ROAD6120
"""

import zipfile
import os

zip_path = "Forest Road Incident – DO NOT OPEN.zip"
extract_path = "Forest_Road_Incident_Extracted_Final"
password = "ROAD6120"

print("=" * 70)
print("EXTRACTING ZIP FILE WITH PASSWORD: ROAD6120")
print("=" * 70)

try:
    with zipfile.ZipFile(zip_path, 'r') as zip_ref:
        print("\nFiles in ZIP:")
        for file in zip_ref.namelist():
            print(f"  - {file}")
        
        print(f"\nExtracting with password: {password}")
        zip_ref.extractall(extract_path, pwd=password.encode('utf-8'))
        
        print(f"\n✓✓✓ SUCCESS! ZIP FILE EXTRACTED! ✓✓✓")
        print(f"\nFiles extracted to: {extract_path}")
        
        print("\n" + "=" * 70)
        print("LISTING EXTRACTED FILES:")
        print("=" * 70)
        
        for root, dirs, files in os.walk(extract_path):
            for file in files:
                file_path = os.path.join(root, file)
                rel_path = os.path.relpath(file_path, extract_path)
                print(f"\n  - {rel_path}")
                
                # Try to read and show content
                if file.endswith(('.txt', '.md', '.doc', '.docx')):
                    try:
                        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                            content = f.read()
                            print(f"\n    Content:\n{content}")
                    except Exception as e:
                        print(f"    (Could not read: {e})")
                elif file.endswith('.pdf'):
                    print(f"    (PDF file - {os.path.getsize(file_path)} bytes)")
                else:
                    print(f"    ({os.path.getsize(file_path)} bytes)")
        
        print("\n" + "=" * 70)
        print("🎉🎉🎉 CASE SOLVED! THIS IS WHAT YOU NEED TO SUBMIT TO SIR! 🎉🎉🎉")
        print("=" * 70)
        
except Exception as e:
    print(f"\n✗ Error: {e}")

print("\n" + "=" * 70)




