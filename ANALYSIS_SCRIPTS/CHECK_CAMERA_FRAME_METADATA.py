#!/usr/bin/env python3
"""
Check camera frame metadata for submission instructions
Especially Frame 15 which has XMP metadata
"""

import sys
sys.stdout.reconfigure(encoding='utf-8')

from PIL import Image
from PIL.ExifTags import TAGS
import os
import re
import binascii
import base64

def extract_metadata(image_path):
    """Extract all metadata from image"""
    try:
        img = Image.open(image_path)
        metadata = {
            'file': os.path.basename(image_path),
            'format': img.format,
            'mode': img.mode,
            'size': img.size,
            'exif': {},
            'xmp': None,
            'other': {}
        }
        
        # Extract EXIF
        if hasattr(img, '_getexif') and img._getexif():
            exif = img._getexif()
            for tag_id, value in exif.items():
                tag = TAGS.get(tag_id, tag_id)
                metadata['exif'][tag] = value
        
        # Extract XMP (if available)
        try:
            # XMP is usually in the image file itself
            # Try reading raw bytes
            with open(image_path, 'rb') as f:
                data = f.read()
                # Look for XMP marker
                xmp_start = data.find(b'<x:xmpmeta')
                if xmp_start != -1:
                    xmp_end = data.find(b'</x:xmpmeta>')
                    if xmp_end != -1:
                        xmp_data = data[xmp_start:xmp_end + len(b'</x:xmpmeta>')]
                        metadata['xmp'] = xmp_data.decode('utf-8', errors='ignore')
        except Exception as e:
            pass
        
        # Try using piexif or other libraries if available
        try:
            import piexif
            exif_dict = piexif.load(image_path)
            if exif_dict:
                metadata['piexif'] = exif_dict
        except ImportError:
            pass
        except Exception as e:
            pass
        
        return metadata
    except Exception as e:
        return {'error': str(e), 'file': os.path.basename(image_path)}

def search_metadata_for_clues(metadata):
    """Search metadata for puzzle clues"""
    clues = {
        'keywords': [],
        'urls': [],
        'hex_strings': [],
        'base64_strings': [],
        'text': []
    }
    
    # Convert all metadata to string for searching
    metadata_str = str(metadata)
    
    # Keywords
    keywords = ['submit', 'submission', 'instruction', 'email', 'answer', 'thedenisopen', 'password', 'code']
    for keyword in keywords:
        if keyword.lower() in metadata_str.lower():
            clues['keywords'].append(keyword)
    
    # URLs
    url_pattern = r'https?://[^\s]+|www\.[^\s]+|drive\.google\.com/[^\s]+|docs\.google\.com/[^\s]+'
    urls = re.findall(url_pattern, metadata_str, re.IGNORECASE)
    clues['urls'] = urls
    
    # Hex strings
    hex_matches = re.findall(r'\b[0-9a-fA-F]{8,}\b', metadata_str)
    for hex_str in hex_matches[:10]:
        try:
            decoded = binascii.unhexlify(hex_str).decode('utf-8', errors='ignore')
            if any(c.isprintable() for c in decoded):
                clues['hex_strings'].append((hex_str[:50], decoded[:100]))
        except:
            pass
    
    # Base64
    b64_matches = re.findall(r'\b[A-Za-z0-9+/=]{10,}\b', metadata_str)
    for b64_str in b64_matches[:10]:
        try:
            padding = (4 - len(b64_str) % 4) % 4
            decoded = base64.b64decode(b64_str + '='*padding).decode('utf-8', errors='ignore')
            if any(c.isprintable() for c in decoded):
                clues['base64_strings'].append((b64_str[:50], decoded[:100]))
        except:
            pass
    
    return clues

def main():
    # Check all camera frames
    frames_dir = "DOWNLOADED_FILES/Forest Road Incident – DO NOT OPEN"
    
    print("Checking Camera Frame Metadata")
    print("="*60)
    
    # Find all image files
    image_files = []
    if os.path.exists(frames_dir):
        for filename in os.listdir(frames_dir):
            if filename.lower().endswith(('.png', '.jpg', '.jpeg')):
                image_files.append(os.path.join(frames_dir, filename))
    
    # Also check Frame 15 specifically (has XMP metadata)
    frame15_path = os.path.join(frames_dir, "camera_frame_15.png")
    if os.path.exists(frame15_path):
        image_files.insert(0, frame15_path)  # Check first
    
    if not image_files:
        print("No image files found")
        return
    
    print(f"Found {len(image_files)} image files\n")
    
    all_results = []
    
    for image_path in image_files:
        print(f"\n{'='*60}")
        print(f"Checking: {os.path.basename(image_path)}")
        print(f"{'='*60}")
        
        metadata = extract_metadata(image_path)
        clues = search_metadata_for_clues(metadata)
        
        result = {
            'file': os.path.basename(image_path),
            'metadata': metadata,
            'clues': clues
        }
        all_results.append(result)
        
        # Print summary
        if 'error' in metadata:
            print(f"  Error: {metadata['error']}")
        else:
            print(f"  Format: {metadata.get('format')}")
            print(f"  Size: {metadata.get('size')}")
            print(f"  EXIF tags: {len(metadata.get('exif', {}))}")
            if metadata.get('xmp'):
                print(f"  XMP found: {len(metadata['xmp'])} bytes")
        
        if clues['keywords']:
            print(f"  Keywords found: {clues['keywords']}")
        if clues['urls']:
            print(f"  URLs found: {len(clues['urls'])}")
        if clues['hex_strings']:
            print(f"  Hex strings found: {len(clues['hex_strings'])}")
        if clues['base64_strings']:
            print(f"  Base64 strings found: {len(clues['base64_strings'])}")
    
    # Write results
    output_file = "FINDINGS/CAMERA_FRAME_METADATA_ANALYSIS.txt"
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write("Camera Frame Metadata Analysis\n")
        f.write("="*60 + "\n\n")
        
        for result in all_results:
            f.write(f"\n{'='*60}\n")
            f.write(f"File: {result['file']}\n")
            f.write(f"{'='*60}\n\n")
            
            # XMP
            if result['metadata'].get('xmp'):
                f.write("=== XMP METADATA ===\n")
                f.write(result['metadata']['xmp'][:1000] + "...\n\n")
            
            # EXIF
            if result['metadata'].get('exif'):
                f.write("=== EXIF METADATA ===\n")
                for tag, value in list(result['metadata']['exif'].items())[:20]:
                    f.write(f"{tag}: {value}\n")
                f.write("\n")
            
            # Clues
            if result['clues']['keywords']:
                f.write("=== KEYWORD MATCHES ===\n")
                for keyword in result['clues']['keywords']:
                    f.write(f"{keyword}\n")
                f.write("\n")
            
            if result['clues']['urls']:
                f.write("=== URLs ===\n")
                for url in result['clues']['urls']:
                    f.write(f"{url}\n")
                f.write("\n")
            
            if result['clues']['hex_strings']:
                f.write("=== HEX STRINGS (decoded) ===\n")
                for hex_str, decoded in result['clues']['hex_strings']:
                    f.write(f"{hex_str}... -> {decoded}\n")
                f.write("\n")
            
            if result['clues']['base64_strings']:
                f.write("=== BASE64 STRINGS (decoded) ===\n")
                for b64_str, decoded in result['clues']['base64_strings']:
                    f.write(f"{b64_str}... -> {decoded}\n")
                f.write("\n")
    
    print(f"\n✓ Analysis complete. Results saved to {output_file}")

if __name__ == "__main__":
    main()


