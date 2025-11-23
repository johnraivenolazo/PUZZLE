#!/usr/bin/env python3
"""
FIND SUBMISSION INSTRUCTIONS - COMPLETE SEARCH
Based on clue: "malalaman nila na nasolve na pag nakita nila yung instructions kung pano ipapasa"
Translation: "They will know it's solved when they see the instructions on how to submit"

The instructions ARE part of the puzzle - we need to find them!
"""

import sys
import re
import binascii
import base64
from pathlib import Path

# Fix Unicode encoding for Windows
sys.stdout.reconfigure(encoding='utf-8')

BASE_DIR = Path("DOWNLOADED_FILES")

def decode_hex(text):
    """Try to decode hex string"""
    try:
        # Remove whitespace and non-hex chars
        clean = re.sub(r'[^0-9a-fA-F]', '', text)
        if len(clean) % 2 == 0 and len(clean) > 0:
            decoded = binascii.unhexlify(clean).decode('utf-8', errors='ignore')
            if decoded.isprintable() and len(decoded) > 3:
                return decoded
    except:
        pass
    return None

def decode_base64(text):
    """Try to decode base64 string"""
    try:
        # Add padding if needed
        text = text.strip()
        missing_padding = len(text) % 4
        if missing_padding:
            text += '=' * (4 - missing_padding)
        decoded = base64.b64decode(text).decode('utf-8', errors='ignore')
        if decoded.isprintable() and len(decoded) > 3:
            return decoded
    except:
        pass
    return None

def search_instructions_patterns(text, filepath):
    """Search for patterns that might be submission instructions"""
    findings = []
    
    # Pattern 1: Email addresses
    email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
    emails = re.findall(email_pattern, text)
    if emails:
        findings.append(f"  📧 EMAIL FOUND: {emails}")
    
    # Pattern 2: "submit", "submission", "instructions"
    instruction_keywords = [
        r'submit.*?(?:to|at|via|through|using|with)',
        r'submission.*?(?:to|at|via|through|using|with)',
        r'instructions.*?(?:to|for|on|about)',
        r'where.*?submit',
        r'how.*?submit',
        r'send.*?(?:to|at|via|email)',
        r'email.*?(?:to|at|@)',
        r'contact.*?(?:form|owner|professor|sir)',
    ]
    for pattern in instruction_keywords:
        matches = re.findall(pattern, text, re.IGNORECASE)
        if matches:
            findings.append(f"  📝 INSTRUCTION PATTERN: {matches}")
    
    # Pattern 3: URLs/links
    url_pattern = r'https?://[^\s<>"{}|\\^`\[\]]+'
    urls = re.findall(url_pattern, text)
    if urls:
        findings.append(f"  🔗 URL FOUND: {urls}")
    
    # Pattern 4: Google Forms/Drive links
    google_pattern = r'(?:forms|docs|drive|sheets)\.google\.com/[^\s<>"{}|\\^`\[\]]+'
    google_links = re.findall(google_pattern, text, re.IGNORECASE)
    if google_links:
        findings.append(f"  📋 GOOGLE LINK FOUND: {google_links}")
    
    return findings

def analyze_journal():
    """Analyze journal for submission instructions"""
    print("\n" + "="*80)
    print("📕 ANALYZING JOURNAL FOR SUBMISSION INSTRUCTIONS")
    print("="*80)
    
    journal_file = BASE_DIR / "BRN_OBS47_Journal_Kessler_EXTRACTED.txt"
    if not journal_file.exists():
        print("❌ Journal file not found!")
        return
    
    with open(journal_file, 'r', encoding='utf-8', errors='ignore') as f:
        content = f.read()
    
    print(f"\n✅ Journal file found: {journal_file.name}")
    print(f"   Size: {len(content)} characters")
    
    # Check around "thedenisopen"
    thedenisopen_context = []
    for match in re.finditer(r'thedenisopen', content, re.IGNORECASE):
        start = max(0, match.start() - 200)
        end = min(len(content), match.end() + 200)
        context = content[start:end]
        thedenisopen_context.append(context)
        print(f"\n📍 Context around 'thedenisopen' (position {match.start()}):")
        print(f"   {context[:100]}...")
    
    # Search for instruction patterns
    findings = search_instructions_patterns(content, journal_file.name)
    if findings:
        print("\n🔍 POTENTIAL INSTRUCTIONS FOUND:")
        for finding in findings:
            print(finding)
    
    # Check Day 67 specifically (where thedenisopen appears)
    day67_match = re.search(r'Day 67.*?(?=Day 68|$)', content, re.DOTALL | re.IGNORECASE)
    if day67_match:
        day67_text = day67_match.group(0)
        print(f"\n📅 DAY 67 CONTENT:")
        print(f"   {day67_text[:300]}...")
    
    # Check [REDACTED] section
    redacted_match = re.search(r'\[REDACTED\].*?(?=Day|$)', content, re.DOTALL | re.IGNORECASE)
    if redacted_match:
        print(f"\n🔴 [REDACTED] SECTION:")
        print(f"   {redacted_match.group(0)[:200]}...")
    
    # Check corrupted text at end
    corrupted_pattern = r'DEN.*?=.*?ME.*?IS.*?THE.*?SOIL'
    corrupted_match = re.search(corrupted_pattern, content, re.IGNORECASE)
    if corrupted_match:
        print(f"\n⚠️ CORRUPTED TEXT FOUND:")
        print(f"   {corrupted_match.group(0)}")

def analyze_spreadsheet_text():
    """Analyze spreadsheet CSV export for submission instructions"""
    print("\n" + "="*80)
    print("📊 ANALYZING SPREADSHEET FOR SUBMISSION INSTRUCTIONS")
    print("="*80)
    
    # Try to find CSV or extracted text
    spreadsheet_files = list(BASE_DIR.glob("*Northern Forest*.csv")) + \
                       list(BASE_DIR.glob("*Northern Forest*.txt"))
    
    if not spreadsheet_files:
        print("❌ Spreadsheet text file not found!")
        print("   Tip: Export spreadsheet to CSV or copy text content")
        return
    
    for spreadsheet_file in spreadsheet_files:
        print(f"\n✅ Found: {spreadsheet_file.name}")
        with open(spreadsheet_file, 'r', encoding='utf-8', errors='ignore') as f:
            content = f.read()
        
        # Search for "WHERE THE ROAD LEADS" context
        road_leads_pattern = r'WHERE.*?ROAD.*?LEADS.*?(?=\n|\r|$|.{0,100})'
        road_match = re.search(road_leads_pattern, content, re.IGNORECASE | re.DOTALL)
        if road_match:
            print(f"\n🛣️ FOUND: 'WHERE THE ROAD LEADS'")
            print(f"   {road_match.group(0)}")
        
        # Check what comes after "do you know which road leads"
        which_road_pattern = r'do you know which road leads.*?(?=\n|\r|$|.{0,200})'
        which_road_match = re.search(which_road_pattern, content, re.IGNORECASE | re.DOTALL)
        if which_road_match:
            print(f"\n🛣️ FOUND: 'do you know which road leads'")
            print(f"   {which_road_match.group(0)}")
        
        # Search for instruction patterns
        findings = search_instructions_patterns(content, spreadsheet_file.name)
        if findings:
            print("\n🔍 POTENTIAL INSTRUCTIONS FOUND:")
            for finding in findings:
                print(finding)
        
        # Try decoding hex strings
        hex_strings = re.findall(r'[0-9a-fA-F]{20,}', content)
        if hex_strings:
            print(f"\n🔢 Found {len(hex_strings)} potential hex strings, decoding...")
            for hex_str in hex_strings[:10]:  # Limit to first 10
                decoded = decode_hex(hex_str)
                if decoded and ('submit' in decoded.lower() or 'email' in decoded.lower() or 'http' in decoded.lower()):
                    print(f"   ✅ DECODED: {hex_str[:50]}... → {decoded[:100]}")

def analyze_streamro():
    """Analyze streamro.txt for submission instructions"""
    print("\n" + "="*80)
    print("📄 ANALYZING STREAMRO.TXT FOR SUBMISSION INSTRUCTIONS")
    print("="*80)
    
    streamro_file = BASE_DIR / "streamro.txt"
    if not streamro_file.exists():
        print("❌ streamro.txt not found!")
        return
    
    print(f"\n✅ streamro.txt found")
    print(f"   Size: {streamro_file.stat().st_size / 1024 / 1024:.2f} MB")
    
    # Read in chunks to avoid memory issues
    with open(streamro_file, 'r', encoding='utf-8', errors='ignore') as f:
        # Search for instruction keywords
        instruction_patterns = [
            r'submit.*?instructions',
            r'where.*?submit',
            r'how.*?submit',
            r'email.*?submit',
            r'contact.*?form',
        ]
        
        chunk_size = 1024 * 1024  # 1MB chunks
        line_count = 0
        for chunk in iter(lambda: f.read(chunk_size), ''):
            for pattern in instruction_patterns:
                matches = re.findall(pattern, chunk, re.IGNORECASE)
                if matches:
                    print(f"\n🔍 Found pattern '{pattern}':")
                    for match in matches[:5]:  # Limit results
                        print(f"   {match[:200]}")

def main():
    print("\n" + "="*80)
    print("🔍 COMPLETE SEARCH FOR SUBMISSION INSTRUCTIONS")
    print("="*80)
    print("\n📌 KEY CLUE:")
    print('   "malalaman nila na nasolve na pag nakita nila yung instructions kung pano ipapasa"')
    print('   Translation: "They will know it\'s solved when they see the instructions on how to submit"')
    print("\n🎯 GOAL: Find WHERE and HOW to submit 'thedenisopen'")
    print("="*80)
    
    # Analyze each file
    analyze_journal()
    analyze_spreadsheet_text()
    analyze_streamro()
    
    print("\n" + "="*80)
    print("✅ ANALYSIS COMPLETE")
    print("="*80)
    print("\n💡 NEXT STEPS:")
    print("   1. Check Google Form confirmation page after submitting 'thedenisopen'")
    print("   2. Look for 'Contact form owner' link/button")
    print("   3. Check if instructions appear when you submit correctly")
    print("   4. The instructions should be VISIBLE once you reach the right point!")
    print("\n" + "="*80)

if __name__ == "__main__":
    main()


