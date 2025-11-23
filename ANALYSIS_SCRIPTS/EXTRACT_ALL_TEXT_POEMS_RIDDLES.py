#!/usr/bin/env python3
"""
Extract ALL text from ALL files and analyze for poems, riddles, hidden meanings
Think outside the box - look for patterns, wordplay, anagrams, encoded meanings
"""

import sys
sys.stdout.reconfigure(encoding='utf-8')

import os
import re
import binascii
import base64
from pathlib import Path
from collections import Counter

def extract_text_from_file(filepath):
    """Extract all text from a file"""
    try:
        # Try as text first
        with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
            return f.read()
    except:
        # Try as binary
        try:
            with open(filepath, 'rb') as f:
                data = f.read()
                # Extract readable text
                text = ''.join(chr(b) if 32 <= b <= 126 else ' ' for b in data)
                return text
        except:
            return None

def find_poems_and_riddles(text, filename):
    """Find poems, riddles, and patterns in text"""
    results = {
        'filename': filename,
        'poems': [],
        'riddles': [],
        'quotes': [],
        'patterns': [],
        'wordplay': []
    }
    
    # Look for poem-like structures (multiple lines, rhyming, etc.)
    lines = text.split('\n')
    
    # Find quotes (might be riddles)
    quotes = re.findall(r'[""'']([^""'']{20,})[""''"]', text)
    results['quotes'] = quotes[:10]  # First 10
    
    # Find parenthetical text (might be clues)
    parenthetical = re.findall(r'\(([^)]{10,})\)', text)
    results['parenthetical'] = parenthetical[:20]
    
    # Find patterns like "Day X" followed by text (journal entries)
    day_pattern = re.findall(r'Day \d+[^\n]{20,}', text, re.IGNORECASE)
    if day_pattern:
        results['day_entries'] = day_pattern
    
    # Look for repeated phrases (might be important)
    words = re.findall(r'\b[A-Za-z]{4,}\b', text)
    word_freq = Counter(words)
    repeated = {word: count for word, count in word_freq.items() if count >= 3}
    if repeated:
        results['repeated_words'] = dict(sorted(repeated.items(), key=lambda x: x[1], reverse=True)[:20])
    
    # Look for capitalized phrases (might be important)
    capitalized = re.findall(r'\b[A-Z][A-Za-z]*(?:\s+[A-Z][A-Za-z]*){2,}\b', text)
    if capitalized:
        results['capitalized_phrases'] = list(set(capitalized))[:20]
    
    # Look for patterns with colons (might be clues)
    colon_patterns = re.findall(r'[A-Za-z][^:]{5,}:[^:]{10,}', text)
    if colon_patterns:
        results['colon_patterns'] = colon_patterns[:20]
    
    return results

def analyze_wordplay(text, filename):
    """Analyze for wordplay, anagrams, hidden meanings"""
    results = {
        'filename': filename,
        'anagrams': [],
        'palindromes': [],
        'hidden_words': []
    }
    
    # Extract words
    words = re.findall(r'\b[A-Za-z]{4,}\b', text)
    
    # Check for palindromes
    for word in words:
        if word.lower() == word.lower()[::-1] and len(word) > 4:
            results['palindromes'].append(word)
    
    # Look for words that might be anagrams of important terms
    important_terms = ['password', 'submit', 'instruction', 'thedenisopen', 'denisopen', 'den', 'open']
    for term in important_terms:
        term_sorted = sorted(term.lower().replace(' ', ''))
        for word in words:
            if len(word) >= len(term) - 2:
                word_sorted = sorted(word.lower())
                if word_sorted == term_sorted:
                    results['anagrams'].append((word, term))
    
    # Look for hidden words in longer strings
    # Check if important terms appear within other words
    for term in important_terms:
        pattern = re.compile(re.escape(term), re.IGNORECASE)
        matches = pattern.findall(text)
        if matches:
            results['hidden_words'].extend([(term, 'found in text')])
    
    return results

def analyze_encoded_meanings(text, filename):
    """Look for encoded meanings, patterns, hidden clues"""
    results = {
        'filename': filename,
        'hex_strings': [],
        'base64_strings': [],
        'number_patterns': [],
        'word_patterns': []
    }
    
    # Find hex strings
    hex_matches = re.findall(r'\b[0-9a-fA-F]{8,}\b', text, re.IGNORECASE)
    for hex_str in hex_matches[:10]:
        try:
            if len(hex_str) % 2 == 0:
                decoded = binascii.unhexlify(hex_str).decode('utf-8', errors='ignore')
                if any(c.isprintable() for c in decoded):
                    results['hex_strings'].append((hex_str[:50], decoded[:200]))
        except:
            pass
    
    # Find base64 strings
    b64_matches = re.findall(r'\b[A-Za-z0-9+/=]{10,}\b', text)
    for b64_str in b64_matches[:10]:
        try:
            padding = (4 - len(b64_str) % 4) % 4
            decoded = base64.b64decode(b64_str + '='*padding).decode('utf-8', errors='ignore')
            if any(c.isprintable() for c in decoded):
                results['base64_strings'].append((b64_str[:50], decoded[:200]))
        except:
            pass
    
    # Find number patterns
    numbers = re.findall(r'\b\d{2,}\b', text)
    if numbers:
        results['number_patterns'] = numbers[:20]
    
    # Find word patterns (repeated sequences)
    # Look for patterns like "word word word"
    word_patterns = re.findall(r'(\b\w+\b)\s+\1\s+\1', text, re.IGNORECASE)
    if word_patterns:
        results['word_patterns'] = list(set(word_patterns))[:10]
    
    return results

def extract_poem_from_image_text():
    """Extract the poem from the original image text"""
    # The poem about animals: hawk, fox, wolf, bear, eagle
    poem_lines = [
        "In this order, speak the words they left behind",
        "The hawk soars high",
        "The fox runs sly", 
        "The wolf howls at the moon",
        "The bear guards the den",
        "The eagle watches from above"
    ]
    return poem_lines

def analyze_all_files():
    """Analyze all puzzle files for poems, riddles, hidden meanings"""
    print("Extracting ALL Text from ALL Files for Poems, Riddles, Hidden Meanings")
    print("="*60)
    
    # Files to analyze
    files_to_analyze = [
        "DOWNLOADED_FILES/BRN_OBS47_Journal_Kessler_EXTRACTED.txt",
        "DOWNLOADED_FILES/streamro.txt",
        "DOWNLOADED_FILES/Forest Road Incident – DO NOT OPEN/footage_index.csv",
        "DOWNLOADED_FILES/u8x31u98x11xx12.png",  # Original image - need to extract text
    ]
    
    # Also check all text files in FINDINGS
    findings_dir = Path("FINDINGS")
    if findings_dir.exists():
        for txt_file in findings_dir.glob("*.txt"):
            files_to_analyze.append(str(txt_file))
    
    all_results = []
    
    for filepath in files_to_analyze:
        if not os.path.exists(filepath):
            continue
        
        print(f"\n{'='*60}")
        print(f"Analyzing: {os.path.basename(filepath)}")
        print(f"{'='*60}")
        
        text = extract_text_from_file(filepath)
        if not text:
            print("  ✗ Could not extract text")
            continue
        
        print(f"  Text length: {len(text)} characters")
        
        # Analyze for poems/riddles
        poems_riddles = find_poems_and_riddles(text, os.path.basename(filepath))
        
        # Analyze wordplay
        wordplay = analyze_wordplay(text, os.path.basename(filepath))
        
        # Analyze encoded meanings
        encoded = analyze_encoded_meanings(text, os.path.basename(filepath))
        
        result = {
            'file': os.path.basename(filepath),
            'poems_riddles': poems_riddles,
            'wordplay': wordplay,
            'encoded': encoded,
            'text_preview': text[:500]  # First 500 chars
        }
        all_results.append(result)
        
        # Print summary
        if poems_riddles['quotes']:
            print(f"  ✓ Found {len(poems_riddles['quotes'])} quotes")
        if poems_riddles['parenthetical']:
            print(f"  ✓ Found {len(poems_riddles['parenthetical'])} parenthetical clues")
        if poems_riddles.get('day_entries'):
            print(f"  ✓ Found {len(poems_riddles['day_entries'])} Day entries")
        if poems_riddles.get('repeated_words'):
            print(f"  ✓ Found {len(poems_riddles['repeated_words'])} repeated words")
        if wordplay['anagrams']:
            print(f"  ✓ Found {len(wordplay['anagrams'])} anagrams")
        if encoded['hex_strings']:
            print(f"  ✓ Found {len(encoded['hex_strings'])} hex strings")
        if encoded['base64_strings']:
            print(f"  ✓ Found {len(encoded['base64_strings'])} base64 strings")
    
    return all_results

def main():
    results = analyze_all_files()
    
    # Save results
    output_file = "FINDINGS/ALL_TEXT_POEMS_RIDDLES_ANALYSIS.txt"
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write("ALL TEXT, POEMS, RIDDLES, AND HIDDEN MEANINGS ANALYSIS\n")
        f.write("="*60 + "\n\n")
        
        for result in results:
            f.write(f"\n{'='*60}\n")
            f.write(f"FILE: {result['file']}\n")
            f.write(f"{'='*60}\n\n")
            
            # Quotes (might be riddles)
            if result['poems_riddles']['quotes']:
                f.write("=== QUOTES (Might be Riddles) ===\n")
                for quote in result['poems_riddles']['quotes']:
                    f.write(f'"{quote}"\n')
                f.write("\n")
            
            # Parenthetical (might be clues)
            if result['poems_riddles'].get('parenthetical'):
                f.write("=== PARENTHETICAL TEXT (Might be Clues) ===\n")
                for paren in result['poems_riddles']['parenthetical']:
                    f.write(f"({paren})\n")
                f.write("\n")
            
            # Day entries (journal)
            if result['poems_riddles'].get('day_entries'):
                f.write("=== DAY ENTRIES (Journal) ===\n")
                for entry in result['poems_riddles']['day_entries'][:10]:
                    f.write(f"{entry[:200]}\n")
                f.write("\n")
            
            # Repeated words
            if result['poems_riddles'].get('repeated_words'):
                f.write("=== REPEATED WORDS (Might be Important) ===\n")
                for word, count in result['poems_riddles']['repeated_words'].items():
                    f.write(f"  {word}: {count} times\n")
                f.write("\n")
            
            # Capitalized phrases
            if result['poems_riddles'].get('capitalized_phrases'):
                f.write("=== CAPITALIZED PHRASES ===\n")
                for phrase in result['poems_riddles']['capitalized_phrases']:
                    f.write(f"  {phrase}\n")
                f.write("\n")
            
            # Colon patterns
            if result['poems_riddles'].get('colon_patterns'):
                f.write("=== COLON PATTERNS (Might be Clues) ===\n")
                for pattern in result['poems_riddles']['colon_patterns']:
                    f.write(f"  {pattern[:100]}\n")
                f.write("\n")
            
            # Anagrams
            if result['wordplay']['anagrams']:
                f.write("=== ANAGRAMS ===\n")
                for word, term in result['wordplay']['anagrams']:
                    f.write(f"  {word} → {term}\n")
                f.write("\n")
            
            # Encoded strings
            if result['encoded']['hex_strings']:
                f.write("=== HEX DECODED STRINGS ===\n")
                for hex_str, decoded in result['encoded']['hex_strings']:
                    f.write(f"  {hex_str}... → {decoded[:100]}\n")
                f.write("\n")
            
            if result['encoded']['base64_strings']:
                f.write("=== BASE64 DECODED STRINGS ===\n")
                for b64_str, decoded in result['encoded']['base64_strings']:
                    f.write(f"  {b64_str}... → {decoded[:100]}\n")
                f.write("\n")
            
            # Text preview
            f.write("=== TEXT PREVIEW (First 500 chars) ===\n")
            f.write(result['text_preview'])
            f.write("\n\n")
    
    print(f"\n✓ Analysis complete. Results saved to {output_file}")
    
    # Also extract the poem separately
    poem = extract_poem_from_image_text()
    poem_file = "FINDINGS/POEM_FROM_IMAGE.txt"
    with open(poem_file, 'w', encoding='utf-8') as f:
        f.write("POEM FROM ORIGINAL IMAGE\n")
        f.write("="*60 + "\n\n")
        for line in poem:
            f.write(line + "\n")
    
    print(f"✓ Poem extracted to {poem_file}")

if __name__ == "__main__":
    main()


