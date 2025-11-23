#!/usr/bin/env python3
"""
Extract the ZIP file and check for password protection
"""

import zipfile
import os

zip_path = "Forest Road Incident – DO NOT OPEN.zip"
extract_path = "Forest_Road_Incident_Extracted"

print("=" * 70)
print(f"EXTRACTING: {zip_path}")
print("=" * 70)

try:
    with zipfile.ZipFile(zip_path, 'r') as zip_ref:
        # List contents
        print("\nFiles in ZIP:")
        for file in zip_ref.namelist():
            print(f"  - {file}")
            
        # Create directory
        if not os.path.exists(extract_path):
            os.makedirs(extract_path)
            
        # Try to extract all
        try:
            zip_ref.extractall(extract_path)
            print(f"\n✓ Extraction successful! Files in: {extract_path}")
        except RuntimeError as e:
            if 'password' in str(e).lower():
                print(f"\n⚠ PASSWORD REQUIRED: {e}")
                
                # Try common passwords found earlier
                passwords = [
                    b"SENDYOURFULLREALNAME",
                    b"SEND YOUR FULL REAL NAME",
                    b"H1D-D17-D29-D38-D3NO",
                    b"H1DD17D29D38D3NO",
                    b"ojdfs83f83flfwqdfafs",
                    b"09f3jreoifjlsdfalq23f",
                    b"CheckCameraRecovery",
                    b"Northern Forest Disappearances",
                ]
                
                for pwd in passwords:
                    try:
                        print(f"Trying password: {pwd.decode()}")
                        zip_ref.extractall(extract_path, pwd=pwd)
                        print(f"✓✓✓ SUCCESS! Password is: {pwd.decode()}")
                        break
                    except:
                        print("  ✗ Incorrect")
            else:
                print(f"\n✗ Extraction failed: {e}")

except Exception as e:
    print(f"Error opening ZIP: {e}")

print("\n" + "=" * 70)




