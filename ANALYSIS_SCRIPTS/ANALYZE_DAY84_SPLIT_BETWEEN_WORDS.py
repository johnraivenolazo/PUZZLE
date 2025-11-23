#!/usr/bin/env python3
"""
Analyze Day 84 journal entry for "split between words" clue
Extract text between words, spaces, hidden characters, etc.
"""

import sys
sys.stdout.reconfigure(encoding='utf-8')

import re
import binascii
import base64

def read_journal():
    """Read journal file"""
    with open("DOWNLOADED_FILES/BRN_OBS47_Journal_Kessler_EXTRACTED.txt", 'r', encoding='utf-8') as f:
        return f.read()

def extract_day84(text):
    """Extract Day 84 entry"""
    # Find Day 84 entry
    day84_pattern = r'Day 84.*?(?=Day 88|\[TRANSMISSION|$)'
    match = re.search(day84_pattern, text, re.DOTALL | re.IGNORECASE)
    if match:
        return match.group(0)
    return None

def analyze_splits_between_words(text):
    """Analyze what's between words in Day 84"""
    # Get Day 84
    day84 = extract_day84(text)
    if not day84:
        return "Day 84 not found"
    
    print("=== Day 84 Entry ===")
    print(day84)
    print("\n" + "="*60 + "\n")
    
    # Split into words
    words = re.findall(r'\S+', day84)
    
    # Method 1: Extract spaces between words (count them)
    spaces = []
    current_space = ""
    for char in day84:
        if char == ' ':
            current_space += ' '
        else:
            if current_space:
                spaces.append(len(current_space))
            current_space = ""
    
    print("=== Space Analysis ===")
    print(f"Total spaces: {len(spaces)}")
    print(f"Space lengths: {spaces}")
    print(f"Unique space lengths: {set(spaces)}")
    
    # Method 2: Extract characters between words (not just spaces)
    # This includes punctuation, newlines, etc.
    between_words = re.findall(r'\S\s+(\S)', day84)
    
    # Method 3: Look for hidden characters (Unicode, control chars)
    hidden_chars = []
    for i, char in enumerate(day84):
        if ord(char) > 127 or (char.isprintable() == False and char not in ['\n', '\r', '\t', ' ']):
            hidden_chars.append((i, char, ord(char), hex(ord(char))))
    
    print("\n=== Hidden Characters ===")
    if hidden_chars:
        for pos, char, code, hex_code in hidden_chars[:20]:
            print(f"Position {pos}: {repr(char)} (U+{hex_code})")
    else:
        print("No hidden characters found")
    
    # Method 4: Extract text between specific word pairs
    # Look for patterns like "split between words" and extract what comes after
    split_pattern = r'split between words:\s*(\[REDACTED\])'
    split_match = re.search(split_pattern, day84, re.IGNORECASE)
    if split_match:
        print("\n=== Split Between Words Clue ===")
        print(f"Found: {split_match.group(1)}")
        # Extract surrounding context
        start = max(0, split_match.start() - 100)
        end = min(len(day84), split_match.end() + 100)
        print(f"Context: ...{day84[start:end]}...")
    
    # Method 5: Extract all characters between words as a sequence
    # This could be encoded data
    between_chars = re.findall(r'\S(\s+|\n+)\S', day84)
    
    # Method 6: Look at the actual text structure
    # Split by sentences and see if there's a pattern
    sentences = re.split(r'[.!?]', day84)
    
    print("\n=== Sentence Analysis ===")
    for i, sentence in enumerate(sentences):
        if sentence.strip():
            # Look for words that might have something between them
            words_in_sent = re.findall(r'\S+', sentence)
            if len(words_in_sent) > 1:
                # Check spaces between first few word pairs
                for j in range(min(3, len(words_in_sent)-1)):
                    word1 = words_in_sent[j]
                    word2 = words_in_sent[j+1]
                    between = re.search(re.escape(word1) + r'(\s+)' + re.escape(word2), sentence)
                    if between:
                        space_len = len(between.group(1))
                        if space_len > 1:  # Multiple spaces
                            print(f"Sentence {i+1}: '{word1}' -> [{space_len} spaces] -> '{word2}'")
    
    # Method 7: Extract the phrase after "split between words"
    # Try to decode [REDACTED] - maybe it's not actually redacted, just encoded
    redacted_pattern = r'\[REDACTED\]'
    if re.search(redacted_pattern, day84, re.IGNORECASE):
        print("\n=== [REDACTED] Analysis ===")
        print("Found [REDACTED] - checking if there's actual hidden text...")
        # Check if there's text before or after that could be decoded
        redacted_match = re.search(redacted_pattern, day84, re.IGNORECASE)
        if redacted_match:
            # Get context around [REDACTED]
            start = redacted_match.start()
            end = redacted_match.end()
            before = day84[max(0, start-50):start]
            after = day84[end:min(len(day84), end+50)]
            print(f"Before: ...{before}...")
            print(f"After: ...{after}...")
            
            # Check if [REDACTED] itself is a code
            # Try reading it as hex or base64
            redacted_text = "[REDACTED]"
            # Remove brackets and check
            inner = "REDACTED"
            print(f"\nTrying to decode 'REDACTED' as hex/base64:")
            # Hex?
            try:
                if len(inner) % 2 == 0:
                    hex_decoded = binascii.unhexlify(inner).decode('utf-8', errors='ignore')
                    print(f"  As hex: {hex_decoded[:50]}")
            except:
                pass
            # Base64?
            try:
                padding = (4 - len(inner) % 4) % 4
                b64_decoded = base64.b64decode(inner + '='*padding).decode('utf-8', errors='ignore')
                print(f"  As base64: {b64_decoded[:50]}")
            except:
                pass
    
    # Method 8: Check if "split between words" refers to splitting Day 84 text itself
    # and extracting something from between the words
    print("\n=== Full Day 84 Text Extraction ===")
    # Remove all spaces and see what remains
    no_spaces = re.sub(r'\s+', '', day84)
    print(f"Text without spaces (first 200 chars): {no_spaces[:200]}")
    
    # Extract only spaces/newlines as a binary pattern
    spaces_only = ''.join('1' if c.isspace() else '0' for c in day84)
    print(f"\nSpace pattern (1=space, 0=char): {spaces_only[:200]}")
    
    # Try interpreting space pattern as binary
    if len(spaces_only) >= 8:
        # Group into 8-bit bytes
        bytes_list = []
        for i in range(0, len(spaces_only)-7, 8):
            byte = spaces_only[i:i+8]
            try:
                byte_val = int(byte, 2)
                bytes_list.append(byte_val)
            except:
                pass
        
        if bytes_list:
            print(f"\nInterpreting space pattern as ASCII:")
            decoded = ''.join(chr(b) if 32 <= b <= 126 else '.' for b in bytes_list[:50])
            print(f"  {decoded}")
    
    return day84

def main():
    print("Analyzing Day 84 for 'split between words' clue...\n")
    
    journal_text = read_journal()
    day84 = analyze_splits_between_words(journal_text)
    
    # Save results
    output_file = "FINDINGS/DAY84_SPLIT_BETWEEN_WORDS_ANALYSIS.txt"
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write("Day 84 Split Between Words Analysis\n")
        f.write("="*60 + "\n\n")
        f.write(str(day84))
    
    print(f"\n✓ Analysis complete. Results saved to {output_file}")

if __name__ == "__main__":
    main()


