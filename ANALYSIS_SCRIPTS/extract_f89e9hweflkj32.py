#!/usr/bin/env python3
"""
Try to extract F89E9HWEFLKJ32.zip with all passwords we've found
Also analyze filename for clues
"""

import zipfile
import os

zip_path = "F89E9HWEFLKJ32.zip"

print("=" * 70)
print("EXTRACTING F89E9HWEFLKJ32.zip")
print("=" * 70)

# List files first
try:
    with zipfile.ZipFile(zip_path, 'r') as zf:
        print("\nFiles in ZIP:")
        for file in zf.namelist():
            print(f"  - {file}")
except Exception as e:
    print(f"Error reading ZIP: {e}")

# Try all passwords we've found
passwords_to_try = [
    "thedenisopen",      # Final code
    "ROAD6120",          # ZIP password from before
    "thedenisopen",      # lowercase
    "THEDENISOPEN",      # uppercase
    "thedenisopen_",     # with underscore
    "Bear Den",          # From the file name in Drive
    "BearDen",           # No space
    "bearden",           # lowercase
    "BEARDEN",           # uppercase
    "09-13-1987",       # Date from file name
    "09131987",          # Date no dashes
    "1987",              # Year
    "Watts J",           # Author name
    "wattsj",            # lowercase
    "F89E9HWEFLKJ32",    # Filename itself
    "f89e9hweflkj32",    # lowercase filename
    "Den13",             # From journal
    "den13",             # lowercase
    "DEN13",             # uppercase
    "Sector B-12",       # From journal
    "sectorb12",         # no space/dash
    "Bearden Reserve",   # From journal header
    "beardenreserve",    # lowercase
]

print("\n" + "=" * 70)
print("TRYING PASSWORDS")
print("=" * 70)

extract_path = "F89E9HWEFLKJ32_Extracted"
if not os.path.exists(extract_path):
    os.makedirs(extract_path)

success = False
for password in passwords_to_try:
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
                    print(f"  - {rel_path}")
                    size = os.path.getsize(file_path)
                    print(f"    Size: {size:,} bytes")
                    
                    # If it's a text file, show first few lines
                    if file.endswith(('.txt', '.md', '.csv')):
                        try:
                            with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                                content = f.read()
                                print(f"    Preview: {content[:200]}...")
                        except:
                            pass
            
            break
    except zipfile.BadZipFile:
        print(f"❌ '{password}' - Bad ZIP file")
        break
    except RuntimeError as e:
        if "Bad password" in str(e) or "password" in str(e).lower():
            print(f"❌ '{password}' - Wrong password")
        else:
            print(f"❌ '{password}' - Error: {e}")
    except Exception as e:
        print(f"❌ '{password}' - Error: {e}")

if not success:
    print("\n" + "=" * 70)
    print("PASSWORD NOT FOUND - ANALYZING FILENAME FOR CLUES")
    print("=" * 70)
    
    print("\nFilename: F89E9HWEFLKJ32.zip")
    print("\nPossible clues:")
    print("1. F89E9HWEFLKJ32 - might be encoded")
    print("2. Related to 'Watts J - Final Report for Bear Den 09-13-1987'")
    print("3. Date: 09-13-1987")
    print("4. Bear Den = Den 13 connection")
    
    # Try decoding filename
    print("\nTrying to decode filename...")
    filename = "F89E9HWEFLKJ32"
    
    # Maybe it's hex?
    try:
        if all(c in '0123456789ABCDEF' for c in filename):
            decoded = bytes.fromhex(filename).decode('utf-8', errors='ignore')
            print(f"  As hex: {decoded}")
    except:
        pass
    
    # Maybe it's base64?
    try:
        import base64
        decoded = base64.b64decode(filename + '==').decode('utf-8', errors='ignore')
        print(f"  As base64: {decoded}")
    except:
        pass
    
    print("\n" + "=" * 70)
    print("NEXT STEPS:")
    print("=" * 70)
    print("""
1. Check if password is related to:
   - Date: 09-13-1987
   - Author: Watts J
   - Location: Bear Den
   - Den 13 connection

2. Try combinations:
   - wattsj1987
   - bearden1987
   - den131987
   - 09131987watts
   
3. Check the Google Drive folder for password hints
4. Check if there's a password in the journal around "Bear Den" or date references
""")

print("\n" + "=" * 70)




