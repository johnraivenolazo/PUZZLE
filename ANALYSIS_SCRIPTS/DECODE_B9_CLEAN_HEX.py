#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
DECODE B9 CLEAN HEX PART
B9 contains corrupted hex - extract clean hex part
"""

import openpyxl
import binascii

def decode_hex(hex_str):
    try:
        hex_clean = hex_str.replace(' ', '').replace('0x', '').replace('0X', '').replace('\n', '').replace('\t', '')
        decoded = binascii.unhexlify(hex_clean)
        return decoded.decode('utf-8', errors='ignore')
    except Exception as e:
        return None

wb = openpyxl.load_workbook('Northern Forest Disappearances - 2024 (1).xlsx')

if "Camera Recovery" in wb.sheetnames:
    ws = wb["Camera Recovery"]
    
    b9 = ws['B9'].value
    if b9:
        b9_str = str(b9).strip()
        print("B9 raw value:")
        print(b9_str)
        print()
        
        # Extract clean hex part (before the corruption)
        # The hex part seems to be: 646F20796F75206B6E6F7720776869636820726F6164206C65616473207
        clean_hex = "646F20796F75206B6E6F7720776869636820726F6164206C65616473207"
        
        decoded = decode_hex(clean_hex)
        if decoded:
            print(f"Clean hex decoded: {decoded}")
        
        # Check what comes after - it looks like "ROAD6120" is in there
        # The corruption shows: ">-><-46F3F<_pW->R0A̸D̸6̷1̴2̷0"
        # This looks like it might be trying to say something about ROAD6120
        
        print("\nThe corrupted part suggests: ROAD6120 (which was the ZIP password)")
        print("B9 message: 'do you know which road leads ?'")
        print("The question is incomplete - maybe the answer is 'thedenisopen'?")

print("\nAnalysis complete!")

