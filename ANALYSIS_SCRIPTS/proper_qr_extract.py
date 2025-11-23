#!/usr/bin/env python3
"""
Proper QR code extraction - find actual QR code and decode correctly
"""

from PIL import Image
import numpy as np
import cv2

print("=" * 70)
print("PROPER QR CODE EXTRACTION AND DECODING")
print("=" * 70)

img_path = "enhanced_full_red_focus_max.png"

# Load the enhanced image
print(f"\nLoading: {img_path}")
img = Image.open(img_path)
img_array = np.array(img)

print(f"Image size: {img.size}")
print(f"Image mode: {img.mode}")

width, height = img.size

# Convert to OpenCV
if img.mode == 'RGB':
    img_cv = cv2.cvtColor(img_array, cv2.COLOR_RGB2BGR)
else:
    img_rgb = img.convert('RGB')
    img_array = np.array(img_rgb)
    img_cv = cv2.cvtColor(img_array, cv2.COLOR_RGB2BGR)

img_gray = cv2.cvtColor(img_cv, cv2.COLOR_BGR2GRAY)

print("\n" + "=" * 70)
print("FINDING QR CODE IN ENHANCED IMAGE")
print("=" * 70)

# Use OpenCV QRCodeDetector
detector = cv2.QRCodeDetector()

# Try different preprocessing methods to find the QR code
methods = [
    ("Original BGR", img_cv),
    ("Grayscale", cv2.cvtColor(img_gray, cv2.COLOR_GRAY2BGR)),
    ("Inverted Grayscale", cv2.cvtColor(cv2.bitwise_not(img_gray), cv2.COLOR_GRAY2BGR)),
    ("Threshold", cv2.cvtColor(cv2.threshold(img_gray, 127, 255, cv2.THRESH_BINARY)[1], cv2.COLOR_GRAY2BGR)),
    ("Inverted Threshold", cv2.cvtColor(cv2.bitwise_not(cv2.threshold(img_gray, 127, 255, cv2.THRESH_BINARY)[1]), cv2.COLOR_GRAY2BGR)),
    ("Adaptive Threshold", cv2.cvtColor(cv2.adaptiveThreshold(img_gray, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY, 11, 2), cv2.COLOR_GRAY2BGR)),
    ("Otsu Threshold", cv2.cvtColor(cv2.threshold(img_gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)[1], cv2.COLOR_GRAY2BGR)),
]

print("\nTrying different preprocessing methods...")

qr_found = False
for name, processed in methods:
    retval, decoded_info, points, straight_qrcode = detector.detectAndDecodeMulti(processed)
    
    if retval and decoded_info:
        print(f"\n✓✓✓ QR CODE FOUND WITH {name.upper()}!")
        qr_found = True
        
        for i, data in enumerate(decoded_info):
            if data and len(data) > 0:
                print(f"\nQR Code {i+1}:")
                print(f"Data: {data}")
                
                # Check if it's a URL
                if data.startswith('http://') or data.startswith('https://'):
                    print(f"\n{'='*70}")
                    print(f"✓✓✓ LINK FOUND: {data}")
                    print(f"{'='*70}")
                else:
                    print(f"Text: {data}")
                
                # Save straightened QR code
                if straight_qrcode is not None and len(straight_qrcode) > i:
                    if straight_qrcode[i].size > 0:
                        straight_img = Image.fromarray(straight_qrcode[i])
                        straight_img.save(f"qr_decoded_{name.lower().replace(' ', '_')}_{i+1}.png")
                        print(f"Saved decoded QR: qr_decoded_{name.lower().replace(' ', '_')}_{i+1}.png")

if not qr_found:
    print("\n⚠ QR code not detected with automatic methods")
    print("\nTrying to extract QR code region manually...")
    
    # Extract left region where QR code should be
    print("\nExtracting left region (QR code area)...")
    
    # Try different left regions
    regions = [
        ("Left Half", (0, 0, width // 2, height)),
        ("Left-Third", (0, 0, width // 3, height)),
        ("Left-Center", (0, height // 4, width // 2, 3 * height // 4)),
    ]
    
    for region_name, (x1, y1, x2, y2) in regions:
        print(f"\nTrying {region_name} region...")
        region_pil = img.crop((x1, y1, x2, y2))
        region_array = np.array(region_pil)
        
        if len(region_array.shape) == 3:
            region_cv = cv2.cvtColor(region_array, cv2.COLOR_RGB2BGR)
        else:
            region_cv = cv2.cvtColor(region_array, cv2.COLOR_GRAY2BGR)
        
        # Save region
        region_pil.save(f"qr_region_{region_name.lower().replace('-', '_')}.png")
        
        # Try detecting in this region
        retval, decoded_info, points, straight_qrcode = detector.detectAndDecodeMulti(region_cv)
        
        if retval and decoded_info:
            print(f"✓✓✓ QR CODE FOUND IN {region_name.upper()}!")
            for i, data in enumerate(decoded_info):
                if data and len(data) > 0:
                    print(f"\nQR Code Data: {data}")
                    if data.startswith('http://') or data.startswith('https://'):
                        print(f"✓✓✓ LINK FOUND: {data}")
        
        # Try with preprocessing
        region_gray = cv2.cvtColor(region_cv, cv2.COLOR_BGR2GRAY)
        
        for method_name, method_func in [
            ("Threshold", lambda x: cv2.threshold(x, 127, 255, cv2.THRESH_BINARY)[1]),
            ("Inverted", lambda x: cv2.bitwise_not(x)),
            ("Adaptive", lambda x: cv2.adaptiveThreshold(x, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY, 11, 2)),
            ("Otsu", lambda x: cv2.threshold(x, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)[1]),
        ]:
            processed_gray = method_func(region_gray)
            processed_bgr = cv2.cvtColor(processed_gray, cv2.COLOR_GRAY2BGR)
            
            retval, decoded_info, points, straight_qrcode = detector.detectAndDecodeMulti(processed_bgr)
            
            if retval and decoded_info:
                print(f"✓✓✓ QR CODE FOUND IN {region_name} WITH {method_name}!")
                for i, data in enumerate(decoded_info):
                    if data and len(data) > 0:
                        print(f"\nQR Code Data: {data}")
                        if data.startswith('http://') or data.startswith('https://'):
                            print(f"✓✓✓ LINK FOUND: {data}")
                        
                        # Save processed version
                        processed_img = Image.fromarray(processed_gray)
                        processed_img.save(f"qr_{region_name.lower().replace('-', '_')}_{method_name.lower()}.png")

print("\n" + "=" * 70)
print("SUMMARY")
print("=" * 70)

if qr_found:
    print("\n✓ QR code successfully decoded!")
    print("Check the output above for the link or data.")
else:
    print("\n⚠ QR code not automatically detected.")
    print("\nTry scanning these files manually:")
    print("  - qr_adaptive_final.png")
    print("  - qr_binary_large_final.png")
    print("  - Enhanced image: enhanced_full_red_focus_max.png")
    print("\nNote: The barcode results you got (UPC_A, RSS_EXPANDED) are likely false positives.")
    print("The actual QR code content might be different - try scanning the enhanced image directly.")

print("\n" + "=" * 70)




