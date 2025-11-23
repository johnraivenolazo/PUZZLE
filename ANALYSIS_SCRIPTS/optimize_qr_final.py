#!/usr/bin/env python3
"""
Final optimization of the cleaned QR code for maximum scannability
"""

from PIL import Image
import numpy as np
import cv2

print("=" * 70)
print("FINAL QR CODE OPTIMIZATION")
print("=" * 70)

# Load the best cleaned version
img_path = "qr_clean_final.png"

print(f"\nLoading: {img_path}")
img = Image.open(img_path)
img_array = np.array(img)

print(f"Image size: {img.size}")
print(f"Image mode: {img.mode}")

# Convert to grayscale if needed
if len(img_array.shape) == 3:
    img_gray = cv2.cvtColor(img_array, cv2.COLOR_RGB2GRAY)
else:
    img_gray = img_array.copy()

print("\n" + "=" * 70)
print("APPLYING FINAL OPTIMIZATIONS")
print("=" * 70)

# Ensure binary format (0 or 255 only)
_, binary = cv2.threshold(img_gray, 127, 255, cv2.THRESH_BINARY)

print("✓ Converted to binary format")

# Apply noise removal
kernel = np.ones((3,3), np.uint8)

# Remove small noise spots
denoised = cv2.morphologyEx(binary, cv2.MORPH_OPEN, kernel, iterations=1)
# Fill small holes
denoised = cv2.morphologyEx(denoised, cv2.MORPH_CLOSE, kernel, iterations=1)

print("✓ Removed noise")

# Sharpen the edges for better scanning
# Use median filter to reduce noise while preserving edges
median = cv2.medianBlur(denoised, 3)
# Re-threshold to make sharp
_, sharp = cv2.threshold(median, 127, 255, cv2.THRESH_BINARY)

print("✓ Sharpened edges")

# Create multiple size versions
versions = [
    ("Original", sharp),
    ("2x", cv2.resize(sharp, (sharp.shape[1]*2, sharp.shape[0]*2), interpolation=cv2.INTER_NEAREST)),
    ("3x", cv2.resize(sharp, (sharp.shape[1]*3, sharp.shape[0]*3), interpolation=cv2.INTER_NEAREST)),
    ("4x", cv2.resize(sharp, (sharp.shape[1]*4, sharp.shape[0]*4), interpolation=cv2.INTER_NEAREST)),
]

print("\n" + "=" * 70)
print("CREATING OPTIMIZED VERSIONS")
print("=" * 70)

for name, version_img in versions:
    version_pil = Image.fromarray(version_img)
    filename = f"qr_optimized_{name.lower().replace('x', 'x').replace('original', '1x')}.png"
    version_pil.save(filename)
    print(f"✓ Saved: {filename}")

# Also try inverted version (sometimes scanners work better with inverted)
inverted = cv2.bitwise_not(sharp)
inverted_pil = Image.fromarray(inverted)
inverted_pil.save("qr_optimized_inverted.png")
print("✓ Saved: qr_optimized_inverted.png")

# Large inverted version
inverted_4x = cv2.resize(inverted, (inverted.shape[1]*4, inverted.shape[0]*4), 
                        interpolation=cv2.INTER_NEAREST)
inverted_4x_pil = Image.fromarray(inverted_4x)
inverted_4x_pil.save("qr_optimized_inverted_4x.png")
print("✓ Saved: qr_optimized_inverted_4x.png")

print("\n" + "=" * 70)
print("TESTING QR CODE DETECTION")
print("=" * 70)

detector = cv2.QRCodeDetector()

test_files = [
    ("Optimized 1x", sharp),
    ("Optimized 2x", versions[1][1]),
    ("Optimized 4x", versions[3][1]),
    ("Inverted 4x", inverted_4x),
]

qr_found = False
for name, img_data in test_files:
    # Convert to BGR for detector
    if len(img_data.shape) == 2:
        img_bgr = cv2.cvtColor(img_data, cv2.COLOR_GRAY2BGR)
    else:
        img_bgr = img_data
    
    retval, decoded_info, points, straight_qrcode = detector.detectAndDecodeMulti(img_bgr)
    
    if retval and decoded_info:
        print(f"\n✓✓✓ QR CODE DETECTED IN {name.upper()}!")
        qr_found = True
        for i, data in enumerate(decoded_info):
            if data and len(data) > 0:
                print(f"\nQR Code {i+1} Data:")
                print(f"{data}")
                if data.startswith('http://') or data.startswith('https://'):
                    print(f"\n{'='*70}")
                    print(f"✓✓✓ LINK FOUND: {data}")
                    print(f"{'='*70}")
                    print(f"\nSOLUTION: {data}")
                    qr_found = True

if not qr_found:
    print("\n⚠ QR code not automatically detected")
    print("The cleaned files should still be scannable manually")

print("\n" + "=" * 70)
print("FINAL SUMMARY")
print("=" * 70)

print("\n✓✓✓ BEST FILES TO SCAN:")
print("\n1. qr_optimized_4x.png (LARGE - BEST FOR SCANNING!)")
print("2. qr_optimized_inverted_4x.png (INVERTED LARGE)")
print("3. qr_optimized_3x.png")
print("4. qr_clean_final_large.png")

print("\n→ Upload qr_optimized_4x.png to https://zxing.org/w/decode.jspx")
print("→ Or scan with your phone QR scanner app")

print("\n" + "=" * 70)




