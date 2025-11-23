#!/usr/bin/env python3
"""
EXTRACT FULL XMP METADATA AND CHECK FOR HIDDEN CLUES
Also check if there are more files or links we're missing
"""

import os
import re
from PIL import Image
import xml.etree.ElementTree as ET

extract_path = "Forest_Road_Incident_Extracted_Final/Forest Road Incident – DO NOT OPEN"

print("=" * 70)
print("EXTRACTING FULL XMP METADATA AND SEARCHING FOR CLUES")
print("=" * 70)

# Extract full XMP from camera_frame_15.png
img_path = os.path.join(extract_path, "camera_frame_15.png")
if os.path.exists(img_path):
    print("\nExtracting FULL XMP metadata from camera_frame_15.png...")
    try:
        img = Image.open(img_path)
        if 'xmp' in img.info:
            xmp_data = img.info['xmp']
            if isinstance(xmp_data, bytes):
                xmp_text = xmp_data.decode('utf-8', errors='ignore')
            else:
                xmp_text = str(xmp_data)
            
            print("\n" + "=" * 70)
            print("FULL XMP METADATA:")
            print("=" * 70)
            print(xmp_text)
            
            # Parse XML
            try:
                # Clean XML for parsing
                xml_text = xmp_text
                if '<?xpacket' in xml_text:
                    xml_text = xml_text.split('<?xpacket')[1].split('?>')[1] if '?>' in xml_text else xml_text
                
                root = ET.fromstring(xml_text)
                
                print("\n" + "=" * 70)
                print("PARSED XMP ELEMENTS:")
                print("=" * 70)
                
                # Find all text content
                for elem in root.iter():
                    if elem.text and elem.text.strip():
                        tag = elem.tag.split('}')[-1] if '}' in elem.tag else elem.tag
                        print(f"  {tag}: {elem.text.strip()}")
                
                # Look for creator
                creators = root.findall('.//{http://purl.org/dc/elements/1.1/}creator')
                if creators:
                    print("\n⚠️  CREATOR FOUND:")
                    for creator in creators:
                        for li in creator.findall('.//{http://www.w3.org/1999/02/22-rdf-syntax-ns#}li'):
                            if li.text:
                                print(f"  {li.text}")
                
            except Exception as e:
                print(f"\nXML parsing error (but we have the text): {e}")
            
            # Search for patterns in XMP text
            print("\n" + "=" * 70)
            print("SEARCHING FOR PATTERNS IN XMP:")
            print("=" * 70)
            
            # URLs
            urls = re.findall(r'https?://[^\s<>"{}|\\^`\[\]]+', xmp_text)
            if urls:
                print("\n⚠️  URLs:")
                for url in set(urls):
                    print(f"  {url}")
            
            # Email addresses
            emails = re.findall(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', xmp_text)
            if emails:
                print("\n⚠️  EMAIL ADDRESSES:")
                for email in set(emails):
                    print(f"  {email}")
            
            # Hex codes
            hex_codes = re.findall(r'[0-9a-fA-F]{20,}', xmp_text)
            if hex_codes:
                print("\n⚠️  HEX CODES:")
                for hx in hex_codes[:5]:
                    print(f"  {hx}")
                    try:
                        import binascii
                        decoded = binascii.unhexlify(hx).decode('utf-8', errors='ignore')
                        if decoded.isprintable() and len(decoded) > 3:
                            print(f"    -> {decoded[:60]}")
                    except:
                        pass
            
            # Names/words that might be clues
            if 'Mary Collin Hampershire' in xmp_text:
                print("\n⚠️  NAME FOUND: Mary Collin Hampershire")
                print("  This might be a clue!")
            
            # Check for truepic/c2pa
            if 'truepic' in xmp_text.lower():
                print("\n⚠️  TRUEPIC DETECTED - Content authenticity verification")
            if 'c2pa' in xmp_text.lower():
                print("\n⚠️  C2PA DETECTED - Content Provenance and Authenticity")
                
    except Exception as e:
        print(f"Error: {e}")

# Check all files for any additional clues
print("\n" + "=" * 70)
print("CHECKING ALL FILES FOR ADDITIONAL CLUES")
print("=" * 70)

all_files = []
for root, dirs, files in os.walk(extract_path):
    for file in files:
        file_path = os.path.join(root, file)
        all_files.append((file, file_path))

print(f"\nFound {len(all_files)} files:")
for filename, filepath in all_files:
    size = os.path.getsize(filepath)
    print(f"  - {filename} ({size:,} bytes)")

# Check if there are any other patterns we should look for
print("\n" + "=" * 70)
print("SUMMARY OF FINDINGS")
print("=" * 70)
print("""
Key Findings:
1. XMP metadata in camera_frame_15.png contains creator name
2. Frame numbers: 8, 12, 15 (from CSV: frames 1-23 exist)
3. Password ROAD6120 might relate to frame numbers
4. CSV mentions "bear_dashcam" frames but we have "camera_frame" files
5. Important frames: 15 (creature), 18 (creature partially visible)

Next Steps:
- Check if there are more frames we need
- Verify if "Mary Collin Hampershire" is a clue
- Check if frame numbers 6, 12, 0 relate to password
- Look for any other hidden data in images
""")

print("=" * 70)




