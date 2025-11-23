#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ANALYZE DESTINATION IDs - Check if they contain hidden information
"""

import PyPDF2
import re

pdf_file = "BRN_OBS47_Journal_Kessler.pdf"

print("=" * 80)
print("ANALYZING DESTINATION IDs FOR HIDDEN INFORMATION")
print("=" * 80)

with open(pdf_file, 'rb') as f:
    pdf_reader = PyPDF2.PdfReader(f)
    
    # Get destinations
    if '/Root' in pdf_reader.trailer:
        root = pdf_reader.trailer['/Root'].get_object()
        
        if '/Dests' in root:
            dests = root['/Dests'].get_object()
            
            print("\n" + "=" * 80)
            print("DESTINATION IDs FOUND:")
            print("=" * 80)
            
            dest_ids = list(dests.keys())
            print(f"\nTotal destinations: {len(dest_ids)}\n")
            
            for dest_id in dest_ids:
                print(f"Destination ID: {dest_id}")
                dest_value = dests[dest_id]
                print(f"  Value: {dest_value}")
                
                # Extract the pattern after /h.
                if dest_id.startswith('/h.'):
                    pattern = dest_id[3:]  # Remove '/h.'
                    print(f"  Pattern: {pattern}")
                    
                    # Check if it looks like encoding
                    if all(c.isalnum() for c in pattern):
                        print(f"  All alphanumeric: YES")
                        
                        # Try base64 decode
                        try:
                            import base64
                            decoded = base64.b64decode(pattern + '==')  # Add padding
                            decoded_str = decoded.decode('utf-8', errors='ignore')
                            print(f"  Base64 decoded: {decoded_str}")
                        except:
                            pass
                        
                        # Try hex decode
                        try:
                            if len(pattern) % 2 == 0:
                                decoded = bytes.fromhex(pattern)
                                decoded_str = decoded.decode('utf-8', errors='ignore')
                                print(f"  Hex decoded: {decoded_str}")
                        except:
                            pass
                    
                    print()
            
            # Check if destinations form a pattern when combined
            print("=" * 80)
            print("CHECKING IF DESTINATIONS FORM A PATTERN")
            print("=" * 80)
            
            patterns = [dest_id[3:] if dest_id.startswith('/h.') else dest_id[1:] for dest_id in dest_ids]
            
            print("\nAll patterns combined:")
            combined = ''.join(patterns)
            print(f"  Combined: {combined}")
            
            # Check if combined is base64
            try:
                import base64
                decoded = base64.b64decode(combined + '==')
                decoded_str = decoded.decode('utf-8', errors='ignore')
                print(f"  Base64 decoded: {decoded_str}")
            except:
                pass
            
            # Check if combined is hex
            try:
                if all(c.isalnum() for c in combined):
                    if len(combined) % 2 == 0:
                        decoded = bytes.fromhex(combined)
                        decoded_str = decoded.decode('utf-8', errors='ignore')
                        print(f"  Hex decoded: {decoded_str}")
            except:
                pass
            
            # Check if patterns spell something when taking first/last chars
            print("\nFirst characters of each pattern:")
            first_chars = ''.join([p[0] if p else '' for p in patterns])
            print(f"  First chars: {first_chars}")
            
            print("\nLast characters of each pattern:")
            last_chars = ''.join([p[-1] if p else '' for p in patterns])
            print(f"  Last chars: {last_chars}")
            
            # Check bookmarks for any hidden text
            print("\n" + "=" * 80)
            print("BOOKMARKS ANALYSIS")
            print("=" * 80)
            
            if pdf_reader.outline:
                print(f"\nTotal bookmarks: {len(pdf_reader.outline)}\n")
                
                for i, bookmark in enumerate(pdf_reader.outline, 1):
                    if isinstance(bookmark, dict):
                        title = bookmark.get('/Title', '')
                        page = bookmark.get('/Page', '')
                        print(f"Bookmark {i}: {title}")
                        
                        # Check if title has hidden patterns
                        if 'Day' in title:
                            day_num = re.search(r'Day\s+(\d+)', title)
                            if day_num:
                                print(f"  Day number: {day_num.group(1)}")

print("\n" + "=" * 80)
print("DESTINATION ID ANALYSIS COMPLETE")
print("=" * 80)

