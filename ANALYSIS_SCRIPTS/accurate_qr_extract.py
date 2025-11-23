#!/usr/bin/env python3
"""
Accurate QR code extraction - better preprocessing and region selection
"""

from PIL import Image, ImageEnhance
import numpy as np
import cv2

print("=" * 70)
print("ACCURATE QR CODE EXTRACTION")
print("=" * 70)

img_path = "enhanced_full_red_focus_max.png"

# Load enhanced image
img = Image.open(img_path)
img_array = np.array(img)

print(f"\nImage size: {img.size}")

# Convert to RGB
if img.mode != 'RGB':
    img_rgb = img.convert('RGB')
    img_array = np.array(img_rgb)
else:
    img_rgb = img

width, height = img.size

# Convert to OpenCV
img_cv = cv2.cvtColor(img_array, cv2.COLOR_RGB2BGR)
img_gray = cv2.cvtColor(img_cv, cv2.COLOR_BGR2GRAY)

print("\n" + "=" * 70)
print("EXTRACTING QR CODE FROM ENHANCED IMAGE")
print("=" * 70)

# Based on description, QR code is in left-center, tilted diagonally
# Extract left region more precisely
left_x = 0
left_y = height // 4  # Start from quarter height
left_width = width // 2  # Left half
left_height = height // 2  # Half height

print(f"Extracting region: ({left_x}, {left_y}) to ({left_x + left_width}, {left_y + left_height})")

qr_region = img_rgb.crop((left_x, left_y, left_x + left_width, left_y + left_height))
qr_array = np.array(qr_region)

# Convert to OpenCV
qr_cv = cv2.cvtColor(qr_array, cv2.COLOR_RGB2BGR)
qr_gray = cv2.cvtColor(qr_cv, cv2.COLOR_BGR2GRAY)

# Save region
qr_region.save("qr_precise_region.png")
print("Saved precise region: qr_precise_region.png")

print("\n" + "=" * 70)
print("APPLYING OPTIMAL PREPROCESSING")
print("=" * 70)

# Try multiple preprocessing approaches
preprocessing_methods = []

# 1. Simple threshold with different values
for threshold in [100, 127, 150]:
    _, binary = cv2.threshold(qr_gray, threshold, 255, cv2.THRESH_BINARY)
    preprocessing_methods.append((f"Threshold_{threshold}", binary))
    _, binary_inv = cv2.threshold(qr_gray, threshold, 255, cv2.THRESH_BINARY_INV)
    preprocessing_methods.append((f"Threshold_{threshold}_inv", binary_inv))

# 2. Adaptive threshold
adaptive = cv2.adaptiveThreshold(qr_gray, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, 
                                 cv2.THRESH_BINARY, 11, 2)
preprocessing_methods.append(("Adaptive", adaptive))

adaptive_inv = cv2.adaptiveThreshold(qr_gray, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, 
                                     cv2.THRESH_BINARY_INV, 11, 2)
preprocessing_methods.append(("Adaptive_inv", adaptive_inv))

# 3. Otsu threshold
_, otsu = cv2.threshold(qr_gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
preprocessing_methods.append(("Otsu", otsu))

_, otsu_inv = cv2.threshold(qr_gray, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)
preprocessing_methods.append(("Otsu_inv", otsu_inv))

# 4. Morphological operations to clean up
kernel = np.ones((2,2), np.uint8)
for name, img_data in [("Adaptive", adaptive), ("Otsu", otsu)]:
    cleaned = cv2.morphologyEx(img_data, cv2.MORPH_CLOSE, kernel)
    preprocessing_methods.append((f"{name}_cleaned", cleaned))

# Save all preprocessing versions
print("\nSaving preprocessed versions...")
for name, processed in preprocessing_methods:
    processed_img = Image.fromarray(processed)
    processed_img.save(f"qr_optimal_{name}.png")
    print(f"✓ Saved: qr_optimal_{name}.png")

# Create large versions of best candidates
best_candidates = ["Adaptive", "Otsu", "Threshold_127", "Threshold_127_inv"]
for name in best_candidates:
    for method_name, method_img in preprocessing_methods:
        if method_name == name:
            large = cv2.resize(method_img, (method_img.shape[1]*4, method_img.shape[0]*4),
                             interpolation=cv2.INTER_NEAREST)
            large_img = Image.fromarray(large)
            large_img.save(f"qr_optimal_{name}_large.png")
            print(f"✓ Saved large: qr_optimal_{name}_large.png")
            break

print("\n" + "=" * 70)
print("ATTEMPTING DECODING")
print("=" * 70)

detector = cv2.QRCodeDetector()

qr_found = False
for name, processed in preprocessing_methods:
    # Convert to BGR for detector
    processed_bgr = cv2.cvtColor(processed, cv2.COLOR_GRAY2BGR)
    
    retval, decoded_info, points, straight_qrcode = detector.detectAndDecodeMulti(processed_bgr)
    
    if retval and decoded_info:
        print(f"\n✓✓✓ QR CODE DETECTED WITH {name.upper()}!")
        qr_found = True
        
        for i, data in enumerate(decoded_info):
            if data and len(data) > 0:
                print(f"\nQR Code {i+1} Data:")
                print(f"{data}")
                
                # Check if it's a URL
                if data.startswith('http://') or data.startswith('https://'):
                    print(f"\n{'='*70}")
                    print(f"✓✓✓ LINK FOUND: {data}")
                    print(f"{'='*70}")
                    qr_found = True
                else:
                    print(f"Text: {data}")

# Try original enhanced image with different methods
if not qr_found:
    print("\nTrying full enhanced image with optimal preprocessing...")
    
    full_methods = [
        ("Adaptive", cv2.adaptiveThreshold(img_gray, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY, 11, 2)),
        ("Otsu", cv2.threshold(img_gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)[1]),
        ("Inverted", cv2.bitwise_not(img_gray)),
    ]
    
    for name, processed in full_methods:
        processed_bgr = cv2.cvtColor(processed, cv2.COLOR_GRAY2BGR)
        retval, decoded_info, points, straight_qrcode = detector.detectAndDecodeMulti(processed_bgr)
        
        if retval and decoded_info:
            print(f"\n✓✓✓ QR CODE FOUND IN FULL IMAGE WITH {name.upper()}!")
            for i, data in enumerate(decoded_info):
                if data and len(data) > 0:
                    print(f"\nQR Code Data: {data}")
                    if data.startswith('http://') or data.startswith('https://'):
                        print(f"✓✓✓ LINK FOUND: {data}")

print("\n" + "=" * 70)
print("RECOMMENDED FILES FOR MANUAL SCANNING")
print("=" * 70)

print("\nBest files to try scanning:")
print("  1. qr_optimal_Adaptive_large.png")
print("  2. qr_optimal_Otsu_large.png")
print("  3. qr_optimal_Threshold_127_large.png")
print("  4. qr_precise_region.png (original region)")
print("  5. enhanced_full_red_focus_max.png (full enhanced image)")

print("\nNote: The barcode results you got earlier (UPC_A, RSS_EXPANDED) are false positives.")
print("The actual QR code should contain a link or text. Try scanning the large processed versions.")

print("\n" + "=" * 70)




