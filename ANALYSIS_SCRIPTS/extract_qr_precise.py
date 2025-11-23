#!/usr/bin/env python3
"""
Precisely extract and correct the QR code from enhanced image
Apply perspective correction and convert to proper QR code format
"""

from PIL import Image, ImageEnhance
import numpy as np
import cv2

print("=" * 70)
print("PRECISE QR CODE EXTRACTION AND PERSPECTIVE CORRECTION")
print("=" * 70)

img_path = "enhanced_full_red_focus_max.png"

# Load the enhanced image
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

# Convert to OpenCV format
img_array = np.array(img_rgb)
img_cv = cv2.cvtColor(img_array, cv2.COLOR_RGB2BGR)
img_gray = cv2.cvtColor(img_cv, cv2.COLOR_BGR2GRAY)

width, height = img.size

print("\n" + "=" * 70)
print("STEP 1: EXTRACT QR CODE REGION")
print("=" * 70)

# QR code is in the left-center area, tilted diagonally
# Extract left region
left_width = width // 2
qr_region = img_rgb.crop((0, 0, left_width, height))

# Convert to OpenCV
qr_array = np.array(qr_region)
qr_cv = cv2.cvtColor(qr_array, cv2.COLOR_RGB2BGR)
qr_gray = cv2.cvtColor(qr_cv, cv2.COLOR_BGR2GRAY)

print(f"Extracted QR region: {qr_region.size}")

# Save for inspection
qr_region.save("qr_region_extracted.png")
print("Saved QR region to: qr_region_extracted.png")

print("\n" + "=" * 70)
print("STEP 2: PERSPECTIVE CORRECTION")
print("=" * 70)

# Find QR code corners using contour detection
# QR codes have 3 finder patterns (large squares)
thresh = cv2.adaptiveThreshold(qr_gray, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, 
                                cv2.THRESH_BINARY, 11, 2)

# Find contours
contours, hierarchy = cv2.findContours(thresh, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)

print(f"Found {len(contours)} contours")

# Find large square contours (finder patterns)
squares = []
for i, cnt in enumerate(contours):
    peri = cv2.arcLength(cnt, True)
    approx = cv2.approxPolyDP(cnt, 0.04 * peri, True)
    
    # Look for squares
    if len(approx) == 4:
        area = cv2.contourArea(cnt)
        # Finder patterns are relatively large
        if 1000 < area < 50000:
            squares.append((approx, area, cnt))

squares.sort(key=lambda x: x[1], reverse=True)
print(f"Found {len(squares)} potential finder patterns")

# Find the QR code boundary by looking for large rectangular contour
large_rects = []
for cnt in contours:
    peri = cv2.arcLength(cnt, True)
    approx = cv2.approxPolyDP(cnt, 0.02 * peri, True)
    
    if len(approx) == 4:
        area = cv2.contourArea(cnt)
        if area > 50000:  # Large enough to be QR code boundary
            large_rects.append((approx, area))

large_rects.sort(key=lambda x: x[1], reverse=True)

if large_rects:
    print(f"Found {len(large_rects)} potential QR code boundaries")
    
    # Use the largest rectangle
    qr_boundary, area = large_rects[0]
    print(f"Using boundary with area: {area}")
    
    # Get corner points
    pts = qr_boundary.reshape(-1, 2)
    print(f"Corner points:\n{pts}")
    
    # Visualize corners
    vis_img = qr_cv.copy()
    for pt in pts:
        cv2.circle(vis_img, tuple(map(int, pt)), 20, (0, 255, 0), -1)
        cv2.circle(vis_img, tuple(map(int, pt)), 25, (255, 255, 0), 3)
    
    vis_pil = Image.fromarray(cv2.cvtColor(vis_img, cv2.COLOR_BGR2RGB))
    vis_pil.save("qr_corners_detected.png")
    print("Saved corner visualization to: qr_corners_detected.png")
    
    # Sort corners: top-left, top-right, bottom-left, bottom-right
    sum_pts = pts.sum(axis=1)
    top_left = pts[sum_pts.argmin()]
    bottom_right = pts[sum_pts.argmax()]
    
    diff_pts = np.diff(pts, axis=1).flatten()
    top_right = pts[diff_pts.argmin()]
    bottom_left = pts[diff_pts.argmax()]
    
    # Define source points (tilted)
    src_pts = np.float32([top_left, top_right, bottom_left, bottom_right])
    
    # Calculate destination size
    width_1 = np.linalg.norm(top_right - top_left)
    width_2 = np.linalg.norm(bottom_right - bottom_left)
    height_1 = np.linalg.norm(bottom_left - top_left)
    height_2 = np.linalg.norm(bottom_right - top_right)
    
    w = max(int(width_1), int(width_2))
    h = max(int(height_1), int(height_2))
    
    print(f"Corrected size: {w}x{h}")
    
    # Destination points (straight rectangle)
    dst_pts = np.float32([[0, 0], [w, 0], [0, h], [w, h]])
    
    # Get perspective transform matrix
    M = cv2.getPerspectiveTransform(src_pts, dst_pts)
    
    # Apply transformation
    corrected = cv2.warpPerspective(qr_cv, M, (w, h))
    
    # Save corrected image
    corrected_img = Image.fromarray(cv2.cvtColor(corrected, cv2.COLOR_BGR2RGB))
    corrected_img.save("qr_corrected_straight.png")
    print("✓ Saved perspective-corrected QR code: qr_corrected_straight.png")
    
    # Also save grayscale version
    corrected_gray = cv2.cvtColor(corrected, cv2.COLOR_BGR2GRAY)
    corrected_gray_img = Image.fromarray(corrected_gray)
    corrected_gray_img.save("qr_corrected_gray.png")
    print("✓ Saved grayscale version: qr_corrected_gray.png")
    
else:
    print("⚠ Could not find QR code boundary automatically")
    print("Creating manual extraction regions...")
    
    # Manual region extraction (if automatic fails)
    # QR code is typically in left-center area
    manual_regions = [
        ("left-center", (0, height//4, width//2, 3*height//4)),
        ("left-full", (0, 0, width//2, height)),
    ]
    
    for name, (x1, y1, x2, y2) in manual_regions:
        region = img_rgb.crop((x1, y1, x2, y2))
        region.save(f"qr_manual_{name}.png")
        print(f"Saved manual region: qr_manual_{name}.png")

print("\n" + "=" * 70)
print("STEP 3: CONVERT TO PROPER QR CODE FORMAT")
print("=" * 70)

# Convert corrected QR code to proper black/white format
if 'corrected' in locals():
    # Convert to grayscale if not already
    if len(corrected.shape) == 3:
        corrected_gray = cv2.cvtColor(corrected, cv2.COLOR_BGR2GRAY)
    else:
        corrected_gray = corrected
    
    # Apply threshold to make it proper black/white
    _, binary = cv2.threshold(corrected_gray, 127, 255, cv2.THRESH_BINARY)
    
    # Also try inverted
    _, binary_inv = cv2.threshold(corrected_gray, 127, 255, cv2.THRESH_BINARY_INV)
    
    # Save binary versions
    binary_img = Image.fromarray(binary)
    binary_img.save("qr_binary.png")
    print("Saved binary QR code: qr_binary.png")
    
    binary_inv_img = Image.fromarray(binary_inv)
    binary_inv_img.save("qr_binary_inverted.png")
    print("Saved inverted binary QR code: qr_binary_inverted.png")
    
    # Also create a larger version for better scanning
    binary_large = cv2.resize(binary, (binary.shape[1]*3, binary.shape[0]*3), 
                              interpolation=cv2.INTER_NEAREST)
    binary_large_img = Image.fromarray(binary_large)
    binary_large_img.save("qr_binary_large.png")
    print("Saved large binary QR code: qr_binary_large.png")

print("\n" + "=" * 70)
print("STEP 4: ATTEMPT DECODING")
print("=" * 70)

detector = cv2.QRCodeDetector()

if 'corrected' in locals():
    # Try corrected color image
    retval, decoded_info, points, straight_qrcode = detector.detectAndDecodeMulti(corrected)
    if retval and decoded_info:
        print("✓✓✓ QR CODE DETECTED IN CORRECTED IMAGE!")
        for i, data in enumerate(decoded_info):
            if data:
                print(f"\nQR Code Data: {data}")
                if data.startswith('http://') or data.startswith('https://'):
                    print(f"✓✓✓ LINK FOUND: {data}")
    
    # Try binary versions
    for name, img_data in [("binary", binary), ("binary_inverted", binary_inv)]:
        img_bgr = cv2.cvtColor(img_data, cv2.COLOR_GRAY2BGR)
        retval, decoded_info, points, straight_qrcode = detector.detectAndDecodeMulti(img_bgr)
        if retval and decoded_info:
            print(f"✓✓✓ QR CODE DETECTED IN {name.upper()} VERSION!")
            for i, data in enumerate(decoded_info):
                if data:
                    print(f"QR Code Data: {data}")
                    if data.startswith('http://') or data.startswith('https://'):
                        print(f"✓✓✓ LINK FOUND: {data}")

print("\n" + "=" * 70)
print("SUMMARY")
print("=" * 70)

print("\nFiles created:")
print("  - qr_region_extracted.png (QR code region)")
print("  - qr_corners_detected.png (corner visualization)")
print("  - qr_corrected_straight.png (perspective-corrected)")
print("  - qr_corrected_gray.png (grayscale version)")
print("  - qr_binary.png (black/white version)")
print("  - qr_binary_inverted.png (inverted black/white)")
print("  - qr_binary_large.png (large version for scanning)")

print("\n→ If QR code not decoded automatically, try scanning:")
print("   - qr_binary.png")
print("   - qr_binary_inverted.png")
print("   - qr_binary_large.png")
print("   with a phone QR scanner or online QR decoder")

print("\n" + "=" * 70)




