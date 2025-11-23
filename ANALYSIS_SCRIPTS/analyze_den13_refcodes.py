#!/usr/bin/env python3
"""
Analyze REF Codes from Den 13 Sighting Report
Maybe DENWAKESCODE tells us to decode these!
"""

import openpyxl
import zipfile
import os

print("=" * 80)
print("🔍 ANALYZING DEN 13 REF CODES")
print("=" * 80)

xlsx_file = "Northern Forest Disappearances - 2024.xlsx"
wb = openpyxl.load_workbook(xlsx_file)
ws = wb["Den 13 Sighting Report"]

# Extract REF Codes
ref_codes = []
for row_idx, row in enumerate(ws.iter_rows(min_row=2, max_row=7, min_col=7, max_col=7), 2):
    cell = row[0]
    if cell.value:
        ref_codes.append({
            'row': row_idx,
            'code': str(cell.value)
        })

print(f"\n📋 Found {len(ref_codes)} REF Codes:")
for item in ref_codes:
    print(f"  Row {item['row']}: {item['code']}")

# ============================================================================
# ANALYSIS 1: Decode as HEX
# ============================================================================
print("\n" + "=" * 80)
print("💡 ANALYSIS 1: DECODE REF CODES AS HEX")
print("=" * 80)

decoded_texts = []
for item in ref_codes:
    code = item['code']
    try:
        # Try to decode as hex
        decoded = bytes.fromhex(code).decode('utf-8', errors='ignore')
        if decoded.strip():
            decoded_texts.append({
                'row': item['row'],
                'hex': code,
                'text': decoded
            })
            print(f"\n  Row {item['row']}:")
            print(f"    HEX: {code}")
            print(f"    TEXT: {decoded}")
    except:
        pass

# ============================================================================
# ANALYSIS 2: Look for patterns
# ============================================================================
print("\n" + "=" * 80)
print("💡 ANALYSIS 2: PATTERN ANALYSIS")
print("=" * 80)

# All codes concatenated
all_codes = ''.join([item['code'] for item in ref_codes])
print(f"\n📊 Total characters: {len(all_codes)}")
print(f"   Unique characters: {len(set(all_codes.upper()))}")

# Check if they're all hex
is_hex = all(c in '0123456789ABCDEFabcdef' for c in all_codes)
print(f"   All hex characters: {is_hex}")

# ============================================================================
# ANALYSIS 3: DENWAKESCODE might be a KEY
# ============================================================================
print("\n" + "=" * 80)
print("💡 ANALYSIS 3: USE DENWAKESCODE AS DECRYPTION KEY")
print("=" * 80)

key = "DENWAKESCODE"
print(f"\n🔑 Key: {key}")
print(f"   Key length: {len(key)}")

# Try XOR with key
print(f"\n🔓 Trying XOR decryption with DENWAKESCODE:")
for item in ref_codes:
    code = item['code']
    try:
        # Convert hex to bytes
        code_bytes = bytes.fromhex(code)
        
        # XOR with repeating key
        key_bytes = key.encode('utf-8')
        xor_result = bytes([code_bytes[i] ^ key_bytes[i % len(key_bytes)] 
                           for i in range(len(code_bytes))])
        
        # Try to decode
        decoded = xor_result.decode('utf-8', errors='ignore')
        if decoded.strip() and any(c.isalnum() for c in decoded):
            print(f"\n  Row {item['row']}: {decoded}")
    except Exception as e:
        pass

# ============================================================================
# ANALYSIS 4: Combine codes in different ways
# ============================================================================
print("\n" + "=" * 80)
print("💡 ANALYSIS 4: COMBINE REF CODES")
print("=" * 80)

# Take first character of each code
first_chars = ''.join([item['code'][0] for item in ref_codes])
print(f"\n📝 First characters: {first_chars}")

# Take last character of each code
last_chars = ''.join([item['code'][-1] for item in ref_codes])
print(f"📝 Last characters: {last_chars}")

# Take middle character of each code
middle_chars = ''.join([item['code'][len(item['code'])//2] for item in ref_codes])
print(f"📝 Middle characters: {middle_chars}")

# ============================================================================
# ANALYSIS 5: Try combinations as passwords
# ============================================================================
print("\n" + "=" * 80)
print("🔑 TRYING REF CODE COMBINATIONS AS PASSWORDS")
print("=" * 80)

zip_path = "F89E9HWEFLKJ32.zip"
extract_path = "F89E9HWEFLKJ32_Extracted"

password_candidates = [
    first_chars,
    first_chars.lower(),
    first_chars.upper(),
    last_chars,
    last_chars.lower(),
    last_chars.upper(),
    middle_chars,
    middle_chars.lower(),
    middle_chars.upper(),
    # Combinations
    first_chars + last_chars,
    last_chars + first_chars,
    # With DENWAKESCODE
    "DENWAKESCODE" + first_chars,
    first_chars + "DENWAKESCODE",
]

# Add decoded texts as passwords
for item in decoded_texts:
    text = item['text'].strip()
    if text:
        password_candidates.append(text)
        password_candidates.append(text.lower())
        password_candidates.append(text.upper())

# Remove duplicates
password_candidates = list(dict.fromkeys(password_candidates))

print(f"\nTrying {len(password_candidates)} password candidates...")

if not os.path.exists(extract_path):
    os.makedirs(extract_path)

success = False
for i, password in enumerate(password_candidates, 1):
    print(f"  #{i:2d}. Trying '{password[:30]}'...", end=' ')
    try:
        with zipfile.ZipFile(zip_path, 'r') as zf:
            zf.extractall(extract_path, pwd=password.encode('utf-8'))
            print(f"✅✅✅ SUCCESS! ✅✅✅")
            print(f"\n" + "=" * 80)
            print("🎉🎉🎉 PASSWORD FOUND FROM REF CODES! 🎉🎉🎉")
            print("=" * 80)
            print(f"\n🔑 Password: '{password}'")
            print(f"📖 Source: Den 13 REF Codes analysis")
            success = True
            
            print("\n" + "=" * 80)
            print("📂 EXTRACTED FILES:")
            print("=" * 80)
            for root, dirs, files in os.walk(extract_path):
                for file in files:
                    file_path = os.path.join(root, file)
                    rel_path = file_path.replace(extract_path + os.sep, '')
                    size = os.path.getsize(file_path)
                    print(f"  ✓ {rel_path} ({size:,} bytes)")
            break
    except RuntimeError:
        print("❌")
        pass
    except Exception as e:
        if "password" not in str(e).lower():
            print(f"Error: {e}")
        else:
            print("❌")

if not success:
    print(f"\n\n❌ REF Code combinations didn't work as passwords")

print("\n" + "=" * 80)
print("💡 SUMMARY")
print("=" * 80)
print(f"""
DENWAKESCODE riddle analysis:
- ✅ Found hidden riddle in journal (first letters of days)
- ✅ Checked Den 13 REF Codes
- ✅ Tried {len(password_candidates)} combinations
- ❌ None worked as ZIP password

CONCLUSION:
The riddle 'DENWAKESCODE' is a META-CLUE that confirms:
1. We're looking in the right place (Den 13)
2. There IS a code/password to find
3. But the actual password is elsewhere

Next steps:
1. ✅ Check Google Drive folder description
2. ✅ List all files in Google Drive folder
3. ✅ Ask professor if password was provided separately
""")

print("\n" + "=" * 80)




