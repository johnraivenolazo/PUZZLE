#!/usr/bin/env python3
"""
EXTRACT COMPLETE LSB DATA FROM ORIGINAL IMAGE
Find submission URL/email in LSB steganography
"""

import os
from PIL import Image
import numpy as np
import re

print("=" * 80)
print("EXTRACTING COMPLETE LSB DATA - FIND SUBMISSION URL!")
print("=" * 80)

image_file = "u8x31u98x11xx12.png"

if not os.path.exists(image_file):
    print(f"ERROR: Image not found: {image_file}")
    exit()

img = Image.open(image_file)
img_array = np.array(img)

print(f"\nImage: {image_file}")
print(f"Image loaded: {img_array.shape}")

# Extract LSB from each channel
channels = ['Red', 'Green', 'Blue', 'Alpha']

for channel_idx, channel_name in enumerate(channels):
    if channel_idx < img_array.shape[2]:
        print(f"\n" + "=" * 80)
        print(f"EXTRACTING LSB FROM {channel_name.upper()} CHANNEL")
        print("=" * 80)
        
        channel_data = img_array[:, :, channel_idx]
        lsb = channel_data & 1
        
        # Convert to binary string (longer)
        lsb_string = ''.join(map(str, lsb.flatten()[:100000]))  # First 100000 bits
        
        # Convert bits to bytes
        bytes_data = []
        for i in range(0, len(lsb_string) - 7, 8):
            byte_str = lsb_string[i:i+8]
            if len(byte_str) == 8:
                byte_val = int(byte_str, 2)
                bytes_data.append(byte_val)
        
        # Extract ASCII text
        text = ''.join([chr(b) if 32 <= b < 127 else '.' for b in bytes_data])
        
        # Look for URLs
        urls = re.findall(r'https?://[^\s<>"{}|\\^`\[\]]{10,}', text, re.IGNORECASE)
        
        if urls:
            print(f"\n*** URLS FOUND IN {channel_name.upper()} CHANNEL ***")
            for url in set(urls):
                print(f"   -> {url}")
        
        # Look for email addresses
        emails = re.findall(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', text)
        
        if emails:
            print(f"\n*** EMAILS FOUND IN {channel_name.upper()} CHANNEL ***")
            for email in set(emails):
                print(f"   -> {email}")
        
        # Look for Google Drive/Docs/Forms links
        google_links = re.findall(r'[a-z0-9]+\.google\.(?:com|drive|docs|forms)[^\s<>"{}|\\^`\[\]]*', text, re.IGNORECASE)
        
        if google_links:
            print(f"\n*** GOOGLE LINKS FOUND IN {channel_name.upper()} CHANNEL ***")
            for link in set(google_links):
                print(f"   -> {link}")
        
        # Look for submission keywords
        if any(keyword in text.lower() for keyword in ['submit', 'solution', 'thedenisopen', 'email', 'form']):
            print(f"\n*** SUBMISSION KEYWORDS FOUND IN {channel_name.upper()} CHANNEL ***")
            # Find context around keywords
            for match in re.finditer(r'.{0,50}(?:submit|solution|thedenisopen|email|form).{0,50}', text, re.IGNORECASE):
                print(f"   -> {match.group(0)[:100]}")

print("\n" + "=" * 80)
print("SUMMARY")
print("=" * 80)
print("\nExtracted LSB data from all channels")
print("Check output above for URLs, emails, or submission instructions")

