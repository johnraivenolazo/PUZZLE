#!/usr/bin/env python3
"""
Clean and fix the perspective-corrected QR code
Convert red QR code to black/white and remove noise
"""

from PIL import Image, ImageEnhance, ImageFilter
import numpy as np
import cv2

print("=" * 70)
print("CLEANING PERSPECTIVE-CORRECTED QR CODE")
print("=" * 70)

img_path = "perspective-corrected (1).png"

# Load the perspective-corrected image
print(f"\nLoading: {img_path}")
img = Image.open(img_path)
print(f"Image size: {img.size}")
print(f"Image mode: {img.mode}")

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
width, height = img.size

print(f"\nImage dimensions: {width}x{height}")

print("\n" + "=" * 70)
print("STEP 1: REMOVE BACKGROUND NOISE")
print("=" * 70)

# Convert to OpenCV format
img_cv = cv2.cvtColor(img_array, cv2.COLOR_RGB2BGR)

# Convert to HSV for better color manipulation
img_hsv = cv2.cvtColor(img_cv, cv2.COLOR_BGR2HSV)

# Create mask for red pixels (QR code)
# Red in HSV: hue around 0-10 or 170-180
lower_red1 = np.array([0, 50, 50])
upper_red1 = np.array([10, 255, 255])
lower_red2 = np.array([170, 50, 50])
upper_red2 = np.array([180, 255, 255])

# Create masks for red range
mask1 = cv2.inRange(img_hsv, lower_red1, upper_red1)
mask2 = cv2.inRange(img_hsv, lower_red2, upper_red2)
red_mask = cv2.bitwise_or(mask1, mask2)

print("✓ Created red color mask")

# Invert mask to get non-red areas (background)
background_mask = cv2.bitwise_not(red_mask)

# Set background to white
img_cleaned = img_cv.copy()
img_cleaned[background_mask > 0] = [255, 255, 255]  # White background

# Save cleaned version
img_cleaned_rgb = cv2.cvtColor(img_cleaned, cv2.COLOR_BGR2RGB)
img_cleaned_pil = Image.fromarray(img_cleaned_rgb)
img_cleaned_pil.save("qr_cleaned_background.png")
print("✓ Saved background-cleaned version: qr_cleaned_background.png")

print("\n" + "=" * 70)
print("STEP 2: CONVERT RED QR CODE TO BLACK/WHITE")
print("=" * 70)

# Convert to grayscale for processing
img_gray = cv2.cvtColor(img_cv, cv2.COLOR_BGR2GRAY)

# Method 1: Use the red mask to create black/white QR code
# Red pixels (QR code) -> Black, Background -> White
qr_binary = np.zeros_like(img_gray, dtype=np.uint8)
qr_binary[red_mask > 0] = 0  # Black for QR code
qr_binary[red_mask == 0] = 255  # White for background

qr_binary_img = Image.fromarray(qr_binary)
qr_binary_img.save("qr_red_to_bw_method1.png")
print("✓ Saved Method 1: qr_red_to_bw_method1.png")

# Method 2: Convert red to black using color distance
# Find pixels that are closer to red (have higher red component)
img_r, img_g, img_b = cv2.split(img_cv)

# Red pixels have high R and low G, B
red_threshold = (img_r > 100) & (img_g < 50) & (img_b < 50)

qr_binary2 = np.zeros_like(img_gray, dtype=np.uint8)
qr_binary2[red_threshold] = 0  # Black for QR code
qr_binary2[~red_threshold] = 255  # White for background

qr_binary2_img = Image.fromarray(qr_binary2)
qr_binary2_img.save("qr_red_to_bw_method2.png")
print("✓ Saved Method 2: qr_red_to_bw_method2.png")

# Method 3: Use grayscale and threshold
# Use cleaned image for grayscale
img_gray_cleaned = cv2.cvtColor(img_cleaned, cv2.COLOR_BGR2GRAY)

# Apply threshold - red pixels will be darker in grayscale
_, qr_binary3 = cv2.threshold(img_gray_cleaned, 127, 255, cv2.THRESH_BINARY_INV)

qr_binary3_img = Image.fromarray(qr_binary3)
qr_binary3_img.save("qr_red_to_bw_method3.png")
print("✓ Saved Method 3: qr_red_to_bw_method3.png")

print("\n" + "=" * 70)
print("STEP 3: CLEAN UP NOISE")
print("=" * 70)

# Apply morphological operations to clean up noise
kernel = np.ones((2,2), np.uint8)

best_result = None
best_method = None

for method_name, qr_img_array in [
    ("Method1", qr_binary),
    ("Method2", qr_binary2),
    ("Method3", qr_binary3),
]:
    print(f"\nCleaning {method_name}...")
    
    # Remove small noise (opening operation)
    cleaned = cv2.morphologyEx(qr_img_array, cv2.MORPH_OPEN, kernel)
    
    # Fill small holes (closing operation)
    cleaned = cv2.morphologyEx(cleaned, cv2.MORPH_CLOSE, kernel)
    
    # Remove isolated pixels
    # Find contours
    contours, _ = cv2.findContours(cleaned, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    
    # Filter out small noise contours
    min_area = 10  # Minimum area for a valid module
    noise_mask = np.zeros_like(cleaned)
    
    for cnt in contours:
        area = cv2.contourArea(cnt)
        if area < min_area:
            # Fill small noise with white
            cv2.drawContours(noise_mask, [cnt], -1, 255, -1)
    
    # Remove noise
    cleaned[noise_mask > 0] = 255
    
    # Save cleaned version
    cleaned_img = Image.fromarray(cleaned)
    cleaned_img.save(f"qr_cleaned_{method_name.lower()}.png")
    print(f"✓ Saved cleaned: qr_cleaned_{method_name.lower()}.png")
    
    # Create large version for scanning
    large = cv2.resize(cleaned, (cleaned.shape[1]*3, cleaned.shape[0]*3),
                      interpolation=cv2.INTER_NEAREST)
    large_img = Image.fromarray(large)
    large_img.save(f"qr_cleaned_{method_name.lower()}_large.png")
    print(f"✓ Saved large version: qr_cleaned_{method_name.lower()}_large.png")
    
    if best_result is None:
        best_result = cleaned
        best_method = method_name

print("\n" + "=" * 70)
print("STEP 4: FINAL OPTIMIZATION")
print("=" * 70)

# Use the best method and apply additional optimizations
print(f"\nOptimizing best result ({best_method})...")

# Apply Gaussian blur slightly to smooth edges
blurred = cv2.GaussianBlur(best_result, (3, 3), 0)
# Re-threshold to make it sharp again
_, sharp = cv2.threshold(blurred, 127, 255, cv2.THRESH_BINARY)

# Final cleanup
kernel_clean = np.ones((3,3), np.uint8)
sharp = cv2.morphologyEx(sharp, cv2.MORPH_CLOSE, kernel_clean)
sharp = cv2.morphologyEx(sharp, cv2.MORPH_OPEN, kernel_clean)

# Save final optimized version
sharp_img = Image.fromarray(sharp)
sharp_img.save("qr_clean_final.png")
print("✓ Saved final optimized: qr_clean_final.png")

# Create large version
large_final = cv2.resize(sharp, (sharp.shape[1]*4, sharp.shape[0]*4),
                        interpolation=cv2.INTER_NEAREST)
large_final_img = Image.fromarray(large_final)
large_final_img.save("qr_clean_final_large.png")
print("✓ Saved large final version: qr_clean_final_large.png")

print("\n" + "=" * 70)
print("STEP 5: TEST QR CODE DETECTION")
print("=" * 70)

detector = cv2.QRCodeDetector()

# Test all cleaned versions
test_files = [
    ("Final Optimized", sharp),
    ("Method 3 Cleaned", qr_binary3),
    ("Method 1 Cleaned", qr_binary),
]

for name, img_data in test_files:
    img_bgr = cv2.cvtColor(img_data, cv2.COLOR_GRAY2BGR)
    retval, decoded_info, points, straight_qrcode = detector.detectAndDecodeMulti(img_bgr)
    
    if retval and decoded_info:
        print(f"\n✓✓✓ QR CODE DETECTED IN {name.upper()}!")
        for i, data in enumerate(decoded_info):
            if data and len(data) > 0:
                print(f"\nQR Code Data: {data}")
                if data.startswith('http://') or data.startswith('https://'):
                    print(f"✓✓✓ LINK FOUND: {data}")
                    print(f"\n{'='*70}")
                    print(f"SOLUTION: {data}")
                    print(f"{'='*70}")

print("\n" + "=" * 70)
print("SUMMARY")
print("=" * 70)

print("\n✓ Cleaned QR code files created:")
print("  1. qr_clean_final.png (BEST - use this!)")
print("  2. qr_clean_final_large.png (Large version for scanning)")
print("  3. qr_cleaned_method1.png")
print("  4. qr_cleaned_method2.png")
print("  5. qr_cleaned_method3.png")

print("\n→ Try scanning: qr_clean_final_large.png")
print("→ Or upload: qr_clean_final.png to https://zxing.org/w/decode.jspx")

print("\n" + "=" * 70)

