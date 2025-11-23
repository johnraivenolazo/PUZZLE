#!/usr/bin/env python3
"""
Final QR code extraction - manual region selection and conversion
"""

from PIL import Image, ImageEnhance, ImageFilter
import numpy as np
import cv2

print("=" * 70)
print("FINAL QR CODE EXTRACTION")
print("=" * 70)

img_path = "enhanced_full_red_focus_max.png"

# Load the enhanced image
print(f"\nLoading: {img_path}")
img = Image.open(img_path)
print(f"Image size: {img.size}")
print(f"Image mode: {img.mode}")

width, height = img.size

# Convert to RGB if needed
if img.mode != 'RGB':
    if img.mode == 'RGBA':
        background = Image.new('RGB', img.size, (255, 255, 255))
        background.paste(img, mask=img.split()[3])
        img_rgb = background
    else:
        img_rgb = img.convert('RGB')
else:
    img_rgb = img

# Convert to numpy array
img_array = np.array(img_rgb)

print("\n" + "=" * 70)
print("EXTRACTING QR CODE REGION")
print("=" * 70)

# Based on description, QR code is in left-center area, tilted
# Extract left region (QR code area)
left_x = 0
left_y = 0
right_x = width // 2
right_y = height

# Extract region
qr_region = img_rgb.crop((left_x, left_y, right_x, right_y))
qr_array = np.array(qr_region)

# Convert to OpenCV
qr_cv = cv2.cvtColor(qr_array, cv2.COLOR_RGB2BGR)
qr_gray = cv2.cvtColor(qr_cv, cv2.COLOR_BGR2GRAY)

print(f"Extracted region: {qr_region.size}")

# Save for inspection
qr_region.save("qr_region_final.png")
print("Saved QR region: qr_region_final.png")

print("\n" + "=" * 70)
print("CONVERTING TO PROPER QR CODE FORMAT")
print("=" * 70)

# Convert to grayscale if needed
if len(qr_array.shape) == 3:
    qr_gray_pil = Image.fromarray(qr_array).convert('L')
else:
    qr_gray_pil = Image.fromarray(qr_array)

# Apply various processing to make QR code scannable
print("\nCreating processed versions...")

# 1. Simple threshold
qr_gray_array = np.array(qr_gray_pil)
_, binary = cv2.threshold(qr_gray_array, 127, 255, cv2.THRESH_BINARY)
binary_img = Image.fromarray(binary)
binary_img.save("qr_binary_final.png")
print("✓ Saved binary: qr_binary_final.png")

# 2. Inverted binary
_, binary_inv = cv2.threshold(qr_gray_array, 127, 255, cv2.THRESH_BINARY_INV)
binary_inv_img = Image.fromarray(binary_inv)
binary_inv_img.save("qr_binary_inv_final.png")
print("✓ Saved inverted binary: qr_binary_inv_final.png")

# 3. Adaptive threshold
adaptive = cv2.adaptiveThreshold(qr_gray_array, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
                                 cv2.THRESH_BINARY, 11, 2)
adaptive_img = Image.fromarray(adaptive)
adaptive_img.save("qr_adaptive_final.png")
print("✓ Saved adaptive threshold: qr_adaptive_final.png")

# 4. Adaptive threshold inverted
adaptive_inv = cv2.adaptiveThreshold(qr_gray_array, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
                                     cv2.THRESH_BINARY_INV, 11, 2)
adaptive_inv_img = Image.fromarray(adaptive_inv)
adaptive_inv_img.save("qr_adaptive_inv_final.png")
print("✓ Saved inverted adaptive: qr_adaptive_inv_final.png")

# 5. Otsu threshold
_, otsu = cv2.threshold(qr_gray_array, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
otsu_img = Image.fromarray(otsu)
otsu_img.save("qr_otsu_final.png")
print("✓ Saved Otsu threshold: qr_otsu_final.png")

# 6. Inverted Otsu
_, otsu_inv = cv2.threshold(qr_gray_array, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)
otsu_inv_img = Image.fromarray(otsu_inv)
otsu_inv_img.save("qr_otsu_inv_final.png")
print("✓ Saved inverted Otsu: qr_otsu_inv_final.png")

# 7. Create large versions for better scanning
for name, img_data in [("binary", binary), ("binary_inv", binary_inv), 
                       ("adaptive", adaptive), ("otsu", otsu)]:
    large = cv2.resize(img_data, (img_data.shape[1]*4, img_data.shape[0]*4),
                      interpolation=cv2.INTER_NEAREST)
    large_img = Image.fromarray(large)
    large_img.save(f"qr_{name}_large_final.png")
    print(f"✓ Saved large {name}: qr_{name}_large_final.png")

print("\n" + "=" * 70)
print("ATTEMPTING DECODING")
print("=" * 70)

detector = cv2.QRCodeDetector()

# Try all versions
versions = [
    ("Original", qr_cv),
    ("Grayscale", cv2.cvtColor(qr_gray, cv2.COLOR_GRAY2BGR)),
    ("Binary", cv2.cvtColor(binary, cv2.COLOR_GRAY2BGR)),
    ("Binary Inverted", cv2.cvtColor(binary_inv, cv2.COLOR_GRAY2BGR)),
    ("Adaptive", cv2.cvtColor(adaptive, cv2.COLOR_GRAY2BGR)),
    ("Otsu", cv2.cvtColor(otsu, cv2.COLOR_GRAY2BGR)),
]

found = False
for name, img_version in versions:
    retval, decoded_info, points, straight_qrcode = detector.detectAndDecodeMulti(img_version)
    if retval and decoded_info:
        print(f"\n✓✓✓ QR CODE DETECTED IN {name.upper()}!")
        found = True
        for i, data in enumerate(decoded_info):
            if data:
                print(f"\nQR Code {i+1} Data:")
                print(f"{data}")
                if data.startswith('http://') or data.startswith('https://'):
                    print(f"\n✓✓✓ LINK FOUND: {data}")
                    print(f"\n{'='*70}")
                    print(f"SOLUTION: {data}")
                    print(f"{'='*70}")

if not found:
    print("\n⚠ QR code not detected automatically")
    print("\nTry scanning these files manually:")
    print("  - qr_binary_final.png")
    print("  - qr_binary_inv_final.png")
    print("  - qr_adaptive_final.png")
    print("  - qr_otsu_final.png")
    print("  - qr_binary_large_final.png (best for phone scanning)")

print("\n" + "=" * 70)




