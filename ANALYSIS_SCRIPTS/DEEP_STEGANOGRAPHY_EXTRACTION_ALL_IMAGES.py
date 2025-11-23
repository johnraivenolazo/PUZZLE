#!/usr/bin/env python3
"""
DEEP STEGANOGRAPHY EXTRACTION - ALL IMAGES
Use stegano, Pillow, and other tools to extract hidden data from ALL images
"""

import sys
from pathlib import Path
from PIL import Image
import numpy as np
import re

sys.stdout.reconfigure(encoding='utf-8')

BASE_DIR = Path("DOWNLOADED_FILES")

def extract_with_stegano(image_path):
    """Extract hidden data using stegano library"""
    try:
        from stegano import lsb
        hidden = lsb.reveal(str(image_path))
        if hidden:
            return hidden.strip()
    except ImportError:
        return None
    except Exception:
        # stegano might fail if no hidden data or password-protected
        return None
    return None

def extract_lsb_pillow(image_path, bit_plane=0):
    """Extract LSB data using Pillow"""
    try:
        img = Image.open(image_path)
        img_array = np.array(img)
        
        if len(img_array.shape) == 3:  # RGB/RGBA
            r = img_array[:,:,0]
            g = img_array[:,:,1]
            b = img_array[:,:,2]
            
            # Extract LSB from each channel
            r_lsb = r & 1
            g_lsb = g & 1
            b_lsb = b & 1
            
            # Combine bits (R, G, B, R, G, B...)
            bits = []
            for row in range(r_lsb.shape[0]):
                for col in range(r_lsb.shape[1]):
                    bits.append(r_lsb[row, col])
                    bits.append(g_lsb[row, col])
                    bits.append(b_lsb[row, col])
            
            # Convert bits to text
            return bits_to_text(bits)
        else:
            # Grayscale
            bits = (img_array & 1).flatten()
            return bits_to_text(bits)
    except Exception as e:
        return None

def bits_to_text(bits):
    """Convert bits to text"""
    try:
        bytes_data = bytearray()
        for i in range(0, len(bits) - 7, 8):
            byte_val = 0
            for j in range(8):
                if i + j < len(bits):
                    byte_val |= (bits[i + j] << j)
            if byte_val != 0:  # Skip null bytes
                bytes_data.append(byte_val)
            if byte_val == 0 and len(bytes_data) > 0:
                # Null terminator - end of text
                break
        
        if len(bytes_data) > 0:
            text = bytes_data.decode('utf-8', errors='ignore')
            # Clean up
            text = text.replace('\x00', '')
            # Find first meaningful text
            lines = text.split('\n')
            meaningful = [l for l in lines if l.strip() and len(l.strip()) > 3]
            if meaningful:
                return '\n'.join(meaningful[:10])  # First 10 meaningful lines
    except:
        pass
    return None

def extract_all_bit_planes(image_path):
    """Extract data from all 8 bit planes"""
    results = []
    try:
        img = Image.open(image_path)
        img_array = np.array(img)
        
        if len(img_array.shape) == 3:  # RGB
            for bit_plane in range(8):
                text = extract_from_bit_plane(img_array, bit_plane)
                if text and len(text) > 20:
                    results.append((bit_plane, text))
    except:
        pass
    return results

def extract_from_bit_plane(img_array, bit_plane):
    """Extract data from specific bit plane"""
    try:
        if len(img_array.shape) == 3:  # RGB
            r = img_array[:,:,0]
            g = img_array[:,:,1]
            b = img_array[:,:,2]
            
            r_bits = (r >> bit_plane) & 1
            g_bits = (g >> bit_plane) & 1
            b_bits = (b >> bit_plane) & 1
            
            bits = []
            for row in range(r_bits.shape[0]):
                for col in range(r_bits.shape[1]):
                    bits.append(r_bits[row, col])
                    bits.append(g_bits[row, col])
                    bits.append(b_bits[row, col])
            
            return bits_to_text(bits)
    except:
        pass
    return None

def main():
    print("\n" + "="*80)
    print("🔍 DEEP STEGANOGRAPHY EXTRACTION - ALL IMAGES")
    print("="*80)
    
    # Find all images
    print("\n📂 Searching for images...")
    
    search_paths = [
        BASE_DIR / "Forest Road Incident – DO NOT OPEN",
        BASE_DIR / "Forest_Road_Incident_Extracted_Final" / "Forest Road Incident – DO NOT OPEN",
        BASE_DIR,
    ]
    
    all_images = []
    for search_path in search_paths:
        if search_path.exists():
            for ext in ['*.jpg', '*.jpeg', '*.png', '*.bmp', '*.tiff']:
                images = list(search_path.glob(ext))
                all_images.extend(images)
    
    # Remove duplicates
    all_images = list(set(all_images))
    
    if not all_images:
        print("\n❌ No images found!")
        return
    
    print(f"\n✅ Found {len(all_images)} image(s)")
    
    # Sort images (Frame 15 first, then Frame 8, 12, then others)
    def sort_key(img):
        name = img.name.lower()
        if 'frame15' in name or '15' in name:
            return (0, name)
        elif 'frame8' in name or '08' in name:
            return (1, name)
        elif 'frame12' in name or '12' in name:
            return (2, name)
        else:
            return (3, name)
    
    all_images.sort(key=sort_key)
    
    results = []
    
    # Process each image
    for img_file in all_images:
        print("\n" + "="*80)
        print(f"📸 ANALYZING: {img_file.name}")
        print("="*80)
        
        try:
            img = Image.open(img_file)
            print(f"\n📊 Image Info:")
            print(f"   Format: {img.format}")
            print(f"   Mode: {img.mode}")
            print(f"   Size: {img.size}")
            print(f"   File Size: {img_file.stat().st_size / 1024:.2f} KB")
        except Exception as e:
            print(f"   ⚠️ Error reading image: {e}")
            continue
        
        image_results = {
            'file': img_file.name,
            'stegano': None,
            'lsb': None,
            'bit_planes': [],
            'metadata': {}
        }
        
        # Method 1: stegano
        print(f"\n🔍 Method 1: stegano library...")
        try:
            stegano_result = extract_with_stegano(img_file)
            if stegano_result:
                print(f"   ✅ HIDDEN DATA FOUND:")
                print(f"      {stegano_result[:300]}")
                if len(stegano_result) > 300:
                    print(f"      ... (full length: {len(stegano_result)})")
                image_results['stegano'] = stegano_result
                
                # Check for Frame 18 reference
                if 'frame18' in stegano_result.lower() or 'frame_18' in stegano_result.lower():
                    print(f"      ⚠️ FRAME 18 REFERENCE FOUND!")
                
                # Check for URLs
                urls = re.findall(r'https?://[^\s<>"{}|\\^`\[\]]+', stegano_result)
                if urls:
                    print(f"      🔗 URLs FOUND:")
                    for url in urls:
                        print(f"         {url}")
            else:
                print(f"   ❌ No hidden data with stegano")
        except Exception as e:
            print(f"   ⚠️ Error with stegano: {e}")
        
        # Method 2: Manual LSB extraction
        print(f"\n🔍 Method 2: Manual LSB extraction (bit plane 0)...")
        try:
            lsb_result = extract_lsb_pillow(img_file, bit_plane=0)
            if lsb_result:
                print(f"   ✅ LSB DATA EXTRACTED:")
                print(f"      {lsb_result[:300]}")
                if len(lsb_result) > 300:
                    print(f"      ... (truncated)")
                image_results['lsb'] = lsb_result
                
                # Check for Frame 18
                if 'frame18' in lsb_result.lower() or 'frame_18' in lsb_result.lower():
                    print(f"      ⚠️ FRAME 18 REFERENCE FOUND!")
            else:
                print(f"   ❌ No text extracted from LSB")
        except Exception as e:
            print(f"   ⚠️ Error with LSB extraction: {e}")
        
        # Method 3: All bit planes
        print(f"\n🔍 Method 3: Checking all 8 bit planes...")
        try:
            bit_plane_results = extract_all_bit_planes(img_file)
            if bit_plane_results:
                print(f"   ✅ Data found in {len(bit_plane_results)} bit plane(s):")
                for bit_plane, text in bit_plane_results:
                    print(f"\n      Bit Plane {bit_plane}:")
                    print(f"         {text[:200]}")
                    image_results['bit_planes'].append((bit_plane, text))
                    
                    # Check for Frame 18
                    if 'frame18' in text.lower() or 'frame_18' in text.lower():
                        print(f"         ⚠️ FRAME 18 REFERENCE FOUND!")
            else:
                print(f"   ❌ No data found in other bit planes")
        except Exception as e:
            print(f"   ⚠️ Error checking bit planes: {e}")
        
        # Method 4: Metadata
        print(f"\n🔍 Method 4: Checking metadata...")
        try:
            exif = img.getexif()
            if exif:
                print(f"   ✅ EXIF metadata found ({len(exif)} entries)")
                for tag_id, value in exif.items():
                    tag = img.getexif().get(tag_id)
                    if 'comment' in str(tag).lower() or 'usercomment' in str(tag).lower():
                        print(f"      ⚠️ {tag}: {str(value)[:200]}")
                        image_results['metadata'][str(tag)] = str(value)
            
            # Check XMP (if available)
            try:
                if hasattr(img, 'getxmp'):
                    xmp = img.getxmp()
                    if xmp:
                        print(f"   ✅ XMP metadata found")
                        # Already extracted Frame 15 XMP in previous analysis
            except:
                pass
        except Exception as e:
            print(f"   ⚠️ Error reading metadata: {e}")
        
        if image_results['stegano'] or image_results['lsb'] or image_results['bit_planes']:
            results.append(image_results)
    
    # Summary
    print("\n" + "="*80)
    print("📊 EXTRACTION SUMMARY:")
    print("="*80)
    
    if results:
        print(f"\n✅ Found hidden data in {len(results)} image(s):")
        for result in results:
            print(f"\n   📸 {result['file']}:")
            if result['stegano']:
                print(f"      ✅ stegano: {len(result['stegano'])} characters")
            if result['lsb']:
                print(f"      ✅ LSB: {len(result['lsb'])} characters")
            if result['bit_planes']:
                print(f"      ✅ Bit planes: {len(result['bit_planes'])} planes with data")
    else:
        print("\n❌ No hidden data found in any images")
    
    # Check specifically for Frame 18
    print("\n" + "="*80)
    print("🔍 FRAME 18 SEARCH RESULTS:")
    print("="*80)
    
    frame_18_found = False
    for result in results:
        all_text = []
        if result['stegano']:
            all_text.append(result['stegano'])
        if result['lsb']:
            all_text.append(result['lsb'])
        for bp, text in result['bit_planes']:
            all_text.append(text)
        
        for text in all_text:
            if 'frame18' in text.lower() or 'frame_18' in text.lower() or 'bear_dashcam_frame18' in text.lower():
                print(f"\n   ⚠️ FRAME 18 FOUND in {result['file']}!")
                print(f"      {text[:300]}")
                frame_18_found = True
    
    if not frame_18_found:
        print("\n   ❌ No Frame 18 references found in extracted data")
    
    print("\n" + "="*80)
    
    return results

if __name__ == "__main__":
    results = main()
    
    # Save results
    output_file = Path("FINDINGS/STEGANOGRAPHY_EXTRACTION_RESULTS.txt")
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write("STEGANOGRAPHY EXTRACTION RESULTS\n")
        f.write("="*80 + "\n\n")
        for result in results:
            f.write(f"Image: {result['file']}\n")
            f.write("-"*80 + "\n")
            if result['stegano']:
                f.write(f"STEGANO:\n{result['stegano']}\n\n")
            if result['lsb']:
                f.write(f"LSB:\n{result['lsb']}\n\n")
            if result['bit_planes']:
                f.write(f"BIT PLANES:\n")
                for bp, text in result['bit_planes']:
                    f.write(f"Bit Plane {bp}:\n{text}\n\n")
            f.write("="*80 + "\n\n")
    
    print(f"\n✅ Results saved to: {output_file}")


