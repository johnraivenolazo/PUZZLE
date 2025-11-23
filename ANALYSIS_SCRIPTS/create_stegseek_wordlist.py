#!/usr/bin/env python3
"""
Create comprehensive wordlist for stegseek from all puzzle clues
"""

import os
import re

def extract_words_from_file(filepath):
    """Extract all words from a text file"""
    words = set()
    try:
        with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
            text = f.read()
            # Extract words (4+ characters)
            word_matches = re.findall(r'\b[a-zA-Z]{4,}\b', text)
            words.update(word_matches)
    except:
        pass
    return words

def main():
    wordlist = set()
    
    print("Creating comprehensive wordlist for stegseek...")
    
    # Add puzzle solution
    wordlist.add("thedenisopen")
    wordlist.add("denisopen")
    wordlist.add("the den is open")
    wordlist.add("thedenisopen")
    
    # Add known passwords
    wordlist.add("ROAD6120")
    wordlist.add("road6120")
    wordlist.add("ROAD")
    wordlist.add("6120")
    
    # Add journal keywords
    journal_keywords = [
        "den", "bear", "Bearden", "B-12", "B12", "Den13", "den13",
        "forest", "road", "northern", "kessler", "H1D-D17-D29-D38-D3N_",
        "H1D", "D17", "D29", "D38", "D3N"
    ]
    wordlist.update(journal_keywords)
    
    # Add poem animals
    poem_animals = ["hawk", "fox", "wolf", "bear", "eagle"]
    wordlist.update(poem_animals)
    
    # Add day numbers
    for day in [47, 51, 58, 63, 67, 71, 75, 79, 81, 84, 88, 92]:
        wordlist.add(str(day))
    
    # Add common passwords
    common = [
        "password", "Password", "PASSWORD",
        "123456", "12345678", "password123",
        "",  # Empty password
    ]
    wordlist.update(common)
    
    # Add combinations
    combinations = [
        "thedenisopen",
        "ROAD6120",
        "Bearden6120",
        "bear6120",
        "den6120",
        "theroad6120",
        "Bearden",
        "BearDen",
        "SectorB12",
        "B12",
        "den13",
        "Den13",
        "Bearden13",
    ]
    wordlist.update(combinations)
    
    # Extract words from journal
    journal_file = "DOWNLOADED_FILES/BRN_OBS47_Journal_Kessler_EXTRACTED.txt"
    if os.path.exists(journal_file):
        print("Extracting words from journal...")
        journal_words = extract_words_from_file(journal_file)
        # Filter: only keep words 4-20 chars, lowercase
        journal_words = {w.lower() for w in journal_words if 4 <= len(w) <= 20}
        wordlist.update(journal_words)
        print(f"  Added {len(journal_words)} words from journal")
    
    # Extract words from spreadsheet analysis (if exists)
    spreadsheet_file = "FINDINGS/SPREADSHEET_COMPREHENSIVE_ANALYSIS.txt"
    if os.path.exists(spreadsheet_file):
        print("Extracting words from spreadsheet analysis...")
        sheet_words = extract_words_from_file(spreadsheet_file)
        sheet_words = {w.lower() for w in sheet_words if 4 <= len(w) <= 20}
        wordlist.update(sheet_words)
        print(f"  Added {len(sheet_words)} words from spreadsheet")
    
    # Remove empty strings and sort
    wordlist.discard("")
    wordlist = sorted(wordlist, key=str.lower)
    
    # Write wordlist
    output_file = "FINDINGS/stegseek_wordlist.txt"
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write("# Stegseek Wordlist - Generated from Puzzle Clues\n")
        f.write("# Total words: {}\n".format(len(wordlist)))
        f.write("\n")
        for word in wordlist:
            f.write(word + "\n")
    
    print(f"\n✓ Wordlist created: {output_file}")
    print(f"  Total words: {len(wordlist)}")
    print(f"\nTop 20 words:")
    for word in wordlist[:20]:
        print(f"  - {word}")
    
    return output_file

if __name__ == "__main__":
    main()

