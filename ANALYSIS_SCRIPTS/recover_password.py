#!/usr/bin/env python3
"""
ZIP Password Recovery using wordlist
Tries all passwords from password_wordlist.txt
"""

import zipfile
import os

zip_path = "F89E9HWEFLKJ32.zip"
wordlist_path = "password_wordlist.txt"
extract_path = "F89E9HWEFLKJ32_Extracted"

print("=" * 70)
print("ZIP PASSWORD RECOVERY USING WORDLIST")
print("=" * 70)

# Read wordlist
if not os.path.exists(wordlist_path):
    print(f"\n❌ Error: {wordlist_path} not found!")
    print("Please make sure password_wordlist.txt exists in the same folder.")
    exit(1)

print(f"\nReading wordlist from: {wordlist_path}")
with open(wordlist_path, 'r', encoding='utf-8') as f:
    passwords = [line.strip() for line in f if line.strip()]

print(f"Loaded {len(passwords)} passwords from wordlist")
print(f"Target ZIP: {zip_path}")

if not os.path.exists(zip_path):
    print(f"\n❌ Error: {zip_path} not found!")
    exit(1)

# Create extract directory
if not os.path.exists(extract_path):
    os.makedirs(extract_path)

print("\n" + "=" * 70)
print("TRYING PASSWORDS...")
print("=" * 70)
print("(This may take a while...)\n")

success = False
attempted = 0

for password in passwords:
    attempted += 1
    
    # Show progress every 50 attempts
    if attempted % 50 == 0:
        print(f"  Attempted {attempted}/{len(passwords)} passwords...")
    
    try:
        with zipfile.ZipFile(zip_path, 'r') as zf:
            zf.extractall(extract_path, pwd=password.encode('utf-8'))
            
            print("\n" + "=" * 70)
            print("✅✅✅ PASSWORD FOUND! ✅✅✅")
            print("=" * 70)
            print(f"\nPassword: '{password}'")
            print(f"Attempt #{attempted} out of {len(passwords)}")
            
            success = True
            
            print("\n" + "=" * 70)
            print("EXTRACTED FILES:")
            print("=" * 70)
            for root, dirs, files in os.walk(extract_path):
                for file in files:
                    file_path = os.path.join(root, file)
                    rel_path = file_path.replace(extract_path + os.sep, '')
                    size = os.path.getsize(file_path)
                    print(f"  ✓ {rel_path} ({size:,} bytes)")
            
            print("\n" + "=" * 70)
            print("🎉 SUCCESS! Files extracted successfully! 🎉")
            print("=" * 70)
            break
            
    except RuntimeError:
        # Wrong password, continue
        pass
    except Exception as e:
        if "password" not in str(e).lower() and "Bad" not in str(e):
            print(f"  Error with password #{attempted}: {e}")

if not success:
    print("\n" + "=" * 70)
    print("❌ PASSWORD NOT FOUND IN WORDLIST")
    print("=" * 70)
    print(f"\nTried {attempted} passwords from wordlist")
    print("\nNext steps:")
    print("1. Check if there are other files in the Google Drive folder")
    print("2. Ask your professor for the password")
    print("3. Try a brute-force tool with longer character sets")
    print("4. Check assignment instructions for password hint")

print("\n" + "=" * 70)




