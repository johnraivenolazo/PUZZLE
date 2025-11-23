#!/usr/bin/env python3
"""
DECODE FRAME 15 STEGANOGRAPHY DATA
Analyze the extracted LSB and bit plane data from camera_frame_15.png
"""

import sys
import re
import binascii
import base64

sys.stdout.reconfigure(encoding='utf-8')

# Raw extracted data from Frame 15
lsb_data = """Wo▲X☻fɷ§٦5"       )%↕nNQ*☼♥☼P     أe☻~p▬▼f↔et♥◄mǭxc]`♫iӃWt}f↓FV{9 .?BӠ*WC∟ׂd☼{LE/▬T:4♦↔i mLV♫y8Nk
⌂roqC|v`4~k|▬→#R↔(☺cUbd~;\n~&׈[0N♥Ό1l<↑xUw5P☺↔iE♦dۿ匙5XE2{ꞺV♦t↨%Nv∟7♠E{↨☺♫W,→^rׯ☻☻;Q>7►↓Nfz*&Gt?♥D`[~M◄⌂oHk ◄♀b>jd;@Eד:4t~♀ig     """

bit_plane_4 = """I`☺♦☺@,A☻►♦☻@H▼♠I▲-⌂/χ⌂/7⌂o_oIoo--e♂d     ♣H♦L~↓7↨♠    ☺߿☼☻n♥"""

def extract_printable(text):
    """Extract only printable ASCII characters"""
    return ''.join(c for c in text if 32 <= ord(c) <= 126)

def extract_alphanumeric(text):
    """Extract only alphanumeric characters"""
    return ''.join(c for c in text if c.isalnum())

def try_hex_decode(text):
    """Try to decode hex strings"""
    results = []
    # Find hex patterns
    hex_pattern = r'[0-9A-Fa-f]{4,}'
    matches = re.findall(hex_pattern, text)
    for match in matches:
        try:
            decoded = binascii.unhexlify(match).decode('utf-8', errors='ignore')
            if decoded.isprintable() and len(decoded) > 3:
                results.append((match, decoded))
        except:
            pass
    return results

def try_base64_decode(text):
    """Try to decode base64 strings"""
    results = []
    # Find base64 patterns
    base64_pattern = r'[A-Za-z0-9+/]{10,}={0,2}'
    matches = re.findall(base64_pattern, text)
    for match in matches:
        try:
            decoded = base64.b64decode(match + '==').decode('utf-8', errors='ignore')
            if decoded.isprintable() and len(decoded) > 3:
                results.append((match, decoded))
        except:
            pass
    return results

def find_urls(text):
    """Find URLs or partial URLs"""
    url_pattern = r'https?://[^\s<>"{}|\\^`\[\]]+'
    return re.findall(url_pattern, text)

def find_file_paths(text):
    """Find file paths"""
    path_pattern = r'[A-Za-z]:[\\/][^\s<>"{}|\\^`\[\]]+|/[^\s<>"{}|\\^`\[\]]+'
    return re.findall(path_pattern, text)

def find_google_drive_ids(text):
    """Find Google Drive file/folder IDs"""
    drive_id_pattern = r'[a-zA-Z0-9_-]{25,35}'
    matches = re.findall(drive_id_pattern, text)
    # Filter to likely Google Drive IDs (usually 33 chars, alphanumeric + dash + underscore)
    likely_ids = [m for m in matches if len(m) >= 25 and len(m) <= 35]
    return likely_ids

def find_password_candidates(text):
    """Find potential passwords (alphanumeric strings of reasonable length)"""
    # Look for sequences of alphanumeric characters
    password_pattern = r'[A-Za-z0-9_]{6,20}'
    matches = re.findall(password_pattern, text)
    # Filter out common words/patterns
    filtered = [m for m in matches if m.upper() not in ['HTTP', 'HTTPS', 'WWW', 'COM', 'ORG', 'EDU']]
    return filtered

def analyze_text(text, label):
    """Comprehensive analysis of extracted text"""
    print("\n" + "="*80)
    print(f"📊 ANALYZING: {label}")
    print("="*80)
    
    if not text:
        print("   ❌ Empty text")
        return
    
    print(f"\n📝 Original Text (first 200 chars):")
    print(f"   {text[:200]}")
    
    # Extract printable
    printable = extract_printable(text)
    if printable:
        print(f"\n✅ Printable ASCII Characters:")
        print(f"   {printable[:300]}")
    
    # Extract alphanumeric
    alphanum = extract_alphanumeric(text)
    if alphanum:
        print(f"\n✅ Alphanumeric Only:")
        print(f"   {alphanum[:300]}")
    
    # Try hex decode
    print(f"\n🔍 Hex Decoding Attempts:")
    hex_results = try_hex_decode(text)
    if hex_results:
        for hex_str, decoded in hex_results[:5]:  # First 5
            print(f"   ✅ {hex_str[:50]}... → {decoded[:100]}")
    else:
        print(f"   ❌ No valid hex strings found")
    
    # Try base64 decode
    print(f"\n🔍 Base64 Decoding Attempts:")
    base64_results = try_base64_decode(text)
    if base64_results:
        for b64_str, decoded in base64_results[:5]:  # First 5
            print(f"   ✅ {b64_str[:50]}... → {decoded[:100]}")
    else:
        print(f"   ❌ No valid base64 strings found")
    
    # Find URLs
    print(f"\n🔍 URL Search:")
    urls = find_urls(text)
    if urls:
        for url in urls:
            print(f"   ✅ URL Found: {url}")
    else:
        print(f"   ❌ No URLs found")
    
    # Find file paths
    print(f"\n🔍 File Path Search:")
    paths = find_file_paths(text)
    if paths:
        for path in paths:
            print(f"   ✅ Path Found: {path}")
    else:
        print(f"   ❌ No file paths found")
    
    # Find Google Drive IDs
    print(f"\n🔍 Google Drive ID Search:")
    drive_ids = find_google_drive_ids(text)
    if drive_ids:
        unique_ids = list(set(drive_ids))
        for drive_id in unique_ids[:5]:  # First 5 unique
            print(f"   ✅ Possible Drive ID: {drive_id}")
            print(f"      https://drive.google.com/file/d/{drive_id}/view")
            print(f"      https://drive.google.com/drive/folders/{drive_id}")
    else:
        print(f"   ❌ No Google Drive IDs found")
    
    # Find password candidates
    print(f"\n🔍 Password Candidate Search:")
    passwords = find_password_candidates(text)
    if passwords:
        unique_passwords = list(set(passwords))
        for pwd in unique_passwords[:10]:  # First 10 unique
            print(f"   ⚠️  Possible Password: {pwd}")
    else:
        print(f"   ❌ No password candidates found")
    
    # Look for Frame 18 references
    print(f"\n🔍 Frame 18 Search:")
    frame18_patterns = ['frame18', 'frame_18', 'frame 18', '18', 'bear_dashcam_frame18']
    found = False
    for pattern in frame18_patterns:
        if pattern.lower() in text.lower():
            print(f"   ✅ Found '{pattern}' reference!")
            found = True
    if not found:
        print(f"   ❌ No Frame 18 references")
    
    # Look for common puzzle keywords
    print(f"\n🔍 Puzzle Keyword Search:")
    keywords = ['password', 'frame', 'den', 'open', 'road', 'leads', 'submit', 'thedenisopen', 'bear', 'creature']
    found_keywords = []
    for keyword in keywords:
        if keyword.lower() in text.lower():
            found_keywords.append(keyword)
            print(f"   ✅ Found keyword: '{keyword}'")
    if not found_keywords:
        print(f"   ❌ No puzzle keywords found")

def main():
    print("\n" + "="*80)
    print("🔍 DECODE FRAME 15 STEGANOGRAPHY DATA")
    print("="*80)
    
    # Analyze LSB data
    analyze_text(lsb_data, "Frame 15 - LSB (Bit Plane 0)")
    
    # Analyze Bit Plane 4 data
    analyze_text(bit_plane_4, "Frame 15 - Bit Plane 4")
    
    # Combined analysis
    print("\n" + "="*80)
    print("📊 COMBINED ANALYSIS")
    print("="*80)
    
    combined = lsb_data + " " + bit_plane_4
    analyze_text(combined, "Combined LSB + Bit Plane 4")
    
    print("\n" + "="*80)
    print("✅ ANALYSIS COMPLETE")
    print("="*80)

if __name__ == "__main__":
    main()


