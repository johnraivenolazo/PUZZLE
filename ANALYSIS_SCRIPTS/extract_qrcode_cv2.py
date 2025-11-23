#!/usr/bin/env python3
"""
Extract and correct QR code perspective using OpenCV
"""

from PIL import Image
import numpy as np
import cv2

img_path = "u8x31u98x11xx12.png"

print("=" * 70)
print("QR CODE EXTRACTION AND PERSPECTIVE CORRECTION")
print("=" * 70)

# Load image
img = Image.open(img_path)
print(f"\nImage size: {img.size}")
print(f"Image mode: {img.mode}")

# Convert to RGB if needed
if img.mode == 'RGBA':
    background = Image.new('RGB', img.size, (0, 0, 0))
    background.paste(img, mask=img.split()[3])
    img_rgb = background
else:
    img_rgb = img

# Convert PIL to OpenCV format
img_cv = cv2.cvtColor(np.array(img_rgb), cv2.COLOR_RGB2BGR)
gray = cv2.cvtColor(img_cv, cv2.COLOR_BGR2GRAY)

width, height = img.size
print(f"\nImage dimensions: {width}x{height}")

print("\n" + "=" * 70)
print("STEP 1: LOCATING QR CODE")
print("=" * 70)

# Method 1: Use OpenCV QRCodeDetector
print("\n1. Using OpenCV QRCodeDetector...")
detector = cv2.QRCodeDetector()

# Try detecting on full image
retval, decoded_info, points, straight_qrcode = detector.detectAndDecodeMulti(img_cv)

if retval:
    print(f"   ✓ Found {len(decoded_info)} QR code(s)!")
    for i, (data, pts, straight) in enumerate(zip(decoded_info, points, straight_qrcode)):
        if data:
            print(f"\n   QR Code {i+1}:")
            print(f"   Data: {data}")
            
            if data.startswith('http://') or data.startswith('https://'):
                print(f"   ✓✓✓ LINK FOUND: {data}")
            
            # Save straight QR code
            if straight is not None and straight.size > 0:
                straight_img = Image.fromarray(straight)
                straight_img.save(f"qr_straight_{i+1}.png")
                print(f"   Saved straight QR code to: qr_straight_{i+1}.png")
else:
    print("   ✗ No QR code detected in full image")

# Method 2: Extract left side and try detecting
print("\n2. Extracting left side (where QR code is located)...")
left_region = img_rgb.crop((0, 0, width // 2, height))
left_array = np.array(left_region)
left_cv = cv2.cvtColor(left_array, cv2.COLOR_RGB2BGR)

# Save left region
left_img = Image.fromarray(left_array)
left_img.save("qr_left_region.png")
print("   Saved left region to: qr_left_region.png")

# Try detecting in left region
retval, decoded_info, points, straight_qrcode = detector.detectAndDecodeMulti(left_cv)

if retval:
    print(f"   ✓ Found {len(decoded_info)} QR code(s) in left region!")
    for i, (data, pts, straight) in enumerate(zip(decoded_info, points, straight_qrcode)):
        if data:
            print(f"\n   QR Code {i+1}:")
            print(f"   Data: {data}")
            
            if data.startswith('http://') or data.startswith('https://'):
                print(f"   ✓✓✓ LINK FOUND: {data}")
            
            # Save straight QR code
            if straight is not None and straight.size > 0:
                straight_img = Image.fromarray(straight)
                straight_img.save(f"qr_straight_left_{i+1}.png")
                print(f"   Saved straight QR code to: qr_straight_left_{i+1}.png")
else:
    print("   ✗ No QR code detected in left region")

# Method 3: Enhance contrast and try again
print("\n3. Enhancing contrast and trying again...")
left_gray = cv2.cvtColor(left_cv, cv2.COLOR_BGR2GRAY)

# Apply adaptive threshold
thresh = cv2.adaptiveThreshold(left_gray, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
                                cv2.THRESH_BINARY, 11, 2)

# Invert if needed
inverted = cv2.bitwise_not(thresh)

# Save enhanced images
thresh_img = Image.fromarray(thresh)
thresh_img.save("qr_left_thresh.png")
inverted_img = Image.fromarray(inverted)
inverted_img.save("qr_left_inverted.png")

print("   Saved threshold images to: qr_left_thresh.png, qr_left_inverted.png")

# Convert back to BGR for detector
thresh_bgr = cv2.cvtColor(thresh, cv2.COLOR_GRAY2BGR)
inverted_bgr = cv2.cvtColor(inverted, cv2.COLOR_GRAY2BGR)

# Try detecting in enhanced images
for name, img_test in [("threshold", thresh_bgr), ("inverted", inverted_bgr)]:
    retval, decoded_info, points, straight_qrcode = detector.detectAndDecodeMulti(img_test)
    if retval:
        print(f"   ✓ Found QR code in {name} image!")
        for i, (data, pts, straight) in enumerate(zip(decoded_info, points, straight_qrcode)):
            if data:
                print(f"   Data: {data}")
                if data.startswith('http://') or data.startswith('https://'):
                    print(f"   ✓✓✓ LINK FOUND: {data}")
                if straight is not None and straight.size > 0:
                    straight_img = Image.fromarray(straight)
                    straight_img.save(f"qr_straight_{name}_{i+1}.png")
                    print(f"   Saved to: qr_straight_{name}_{i+1}.png")

print("\n" + "=" * 70)
print("STEP 2: PERSPECTIVE CORRECTION")
print("=" * 70)

# Method 4: Manual perspective correction using detected points
print("\n4. Attempting perspective correction from detected points...")

# Try to detect QR code corners even if decode fails
retval, decoded_info, points, straight_qrcode = detector.detectAndDecodeMulti(left_cv)

if points is not None and len(points) > 0:
    print(f"   Found {len(points)} potential QR code(s)")
    
    for i, pts in enumerate(points):
        if pts is not None and len(pts) > 0:
            print(f"\n   QR Code {i+1} corners:")
            pts = pts.reshape(-1, 2)
            print(f"   Points: {pts}")
            
            # Draw corners for visualization
            vis_img = left_cv.copy()
            for pt in pts:
                cv2.circle(vis_img, tuple(map(int, pt)), 10, (0, 255, 0), -1)
            
            vis_pil = Image.fromarray(cv2.cvtColor(vis_img, cv2.COLOR_BGR2RGB))
            vis_pil.save(f"qr_corners_{i+1}.png")
            print(f"   Saved corner visualization to: qr_corners_{i+1}.png")
            
            # If we have 4 corners, do perspective correction
            if len(pts) == 4:
                # Sort corners: top-left, top-right, bottom-left, bottom-right
                pts_sorted = pts.copy()
                
                # Top-left: smallest sum
                # Bottom-right: largest sum
                sum_pts = pts_sorted.sum(axis=1)
                top_left_idx = sum_pts.argmin()
                bottom_right_idx = sum_pts.argmax()
                
                # Top-right: smallest difference
                # Bottom-left: largest difference
                diff_pts = np.diff(pts_sorted, axis=1).flatten()
                top_right_idx = diff_pts.argmin()
                bottom_left_idx = diff_pts.argmax()
                
                # Ensure we have unique indices
                indices = [top_left_idx, top_right_idx, bottom_left_idx, bottom_right_idx]
                if len(set(indices)) == 4:
                    src_pts = np.float32([
                        pts_sorted[top_left_idx],
                        pts_sorted[top_right_idx],
                        pts_sorted[bottom_left_idx],
                        pts_sorted[bottom_right_idx]
                    ])
                    
                    # Calculate destination size
                    width_1 = np.linalg.norm(src_pts[1] - src_pts[0])
                    width_2 = np.linalg.norm(src_pts[3] - src_pts[2])
                    height_1 = np.linalg.norm(src_pts[2] - src_pts[0])
                    height_2 = np.linalg.norm(src_pts[3] - src_pts[1])
                    
                    w = max(int(width_1), int(width_2))
                    h = max(int(height_1), int(height_2))
                    
                    dst_pts = np.float32([
                        [0, 0],
                        [w, 0],
                        [0, h],
                        [w, h]
                    ])
                    
                    # Get perspective transform
                    M = cv2.getPerspectiveTransform(src_pts, dst_pts)
                    
                    # Apply transformation
                    corrected = cv2.warpPerspective(left_cv, M, (w, h))
                    
                    # Save corrected image
                    corrected_img = Image.fromarray(cv2.cvtColor(corrected, cv2.COLOR_BGR2RGB))
                    corrected_img.save(f"qr_corrected_{i+1}.png")
                    print(f"   ✓ Saved perspective-corrected QR code to: qr_corrected_{i+1}.png")
                    
                    # Try detecting in corrected image
                    corrected_gray = cv2.cvtColor(corrected, cv2.COLOR_BGR2GRAY)
                    retval_corrected, decoded_info_corrected, points_corrected, straight_corrected = detector.detectAndDecodeMulti(corrected)
                    
                    if retval_corrected:
                        print(f"   ✓✓✓ QR CODE DETECTED IN CORRECTED IMAGE!")
                        for data in decoded_info_corrected:
                            if data:
                                print(f"   Data: {data}")
                                if data.startswith('http://') or data.startswith('https://'):
                                    print(f"   ✓✓✓ LINK: {data}")

# Method 5: Try different regions of left side
print("\n5. Trying different regions of left side...")

# QR code might be in different positions on the left
regions = [
    ("top-left", (0, 0, width // 2, height // 2)),
    ("bottom-left", (0, height // 2, width // 2, height)),
    ("center-left", (0, height // 4, width // 2, 3 * height // 4))
]

for name, (x1, y1, x2, y2) in regions:
    region = img_rgb.crop((x1, y1, x2, y2))
    region_array = np.array(region)
    region_cv = cv2.cvtColor(region_array, cv2.COLOR_RGB2BGR)
    
    retval, decoded_info, points, straight_qrcode = detector.detectAndDecodeMulti(region_cv)
    if retval:
        print(f"   ✓ Found QR code in {name} region!")
        for data in decoded_info:
            if data:
                print(f"   Data: {data}")
                if data.startswith('http://') or data.startswith('https://'):
                    print(f"   ✓✓✓ LINK: {data}")

print("\n" + "=" * 70)
print("SUMMARY")
print("=" * 70)

print("\nFiles created:")
print("  - qr_left_region.png (left half of image)")
print("  - qr_left_thresh.png (thresholded)")
print("  - qr_left_inverted.png (inverted)")
print("  - qr_corrected_*.png (perspective-corrected)")
print("  - qr_straight_*.png (straightened QR codes)")

print("\n→ Check these files for the QR code and any detected links")

print("\n" + "=" * 70)




