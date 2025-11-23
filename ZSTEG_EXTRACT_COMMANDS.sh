#!/bin/bash
# Extract full data from each zsteg detection

IMAGE="DOWNLOADED_FILES/u8x31u98x11xx12.png"
OUTPUT_DIR="FINDINGS/ZSTEG_EXTRACTED"
mkdir -p "$OUTPUT_DIR"

echo "=== EXTRACTING DATA FROM EACH ZSTEG DETECTION ==="
echo ""

# Extract each detection to a file
echo "1. Extracting b1,bgr,lsb,xy (Adobe Photoshop Color swatch)..."
zsteg "$IMAGE" -E "b1,bgr,lsb,xy" "$OUTPUT_DIR/b1_bgr_lsb_xy.bin"
file "$OUTPUT_DIR/b1_bgr_lsb_xy.bin"
echo ""

echo "2. Extracting b2,r,lsb,xy (text: jUUUUUU@)..."
zsteg "$IMAGE" -E "b2,r,lsb,xy" "$OUTPUT_DIR/b2_r_lsb_xy.bin"
file "$OUTPUT_DIR/b2_r_lsb_xy.bin"
head -50 "$OUTPUT_DIR/b2_r_lsb_xy.bin" 2>/dev/null | strings
echo ""

echo "3. Extracting b2,g,lsb,xy (text: UU@QEUU@)..."
zsteg "$IMAGE" -E "b2,g,lsb,xy" "$OUTPUT_DIR/b2_g_lsb_xy.bin"
file "$OUTPUT_DIR/b2_g_lsb_xy.bin"
head -50 "$OUTPUT_DIR/b2_g_lsb_xy.bin" 2>/dev/null | strings
echo ""

echo "4. Extracting b2,rgb,lsb,xy (text: UUEUUUUA)..."
zsteg "$IMAGE" -E "b2,rgb,lsb,xy" "$OUTPUT_DIR/b2_rgb_lsb_xy.bin"
file "$OUTPUT_DIR/b2_rgb_lsb_xy.bin"
head -50 "$OUTPUT_DIR/b2_rgb_lsb_xy.bin" 2>/dev/null | strings
echo ""

echo "5. Extracting b2,bgr,lsb,xy (text: UUUUUUUZ)..."
zsteg "$IMAGE" -E "b2,bgr,lsb,xy" "$OUTPUT_DIR/b2_bgr_lsb_xy.bin"
file "$OUTPUT_DIR/b2_bgr_lsb_xy.bin"
head -50 "$OUTPUT_DIR/b2_bgr_lsb_xy.bin" 2>/dev/null | strings
echo ""

echo "6. Extracting b2,rgba,lsb,xy (text: CCCCCCWWWWWW)..."
zsteg "$IMAGE" -E "b2,rgba,lsb,xy" "$OUTPUT_DIR/b2_rgba_lsb_xy.bin"
file "$OUTPUT_DIR/b2_rgba_lsb_xy.bin"
head -50 "$OUTPUT_DIR/b2_rgba_lsb_xy.bin" 2>/dev/null | strings
echo ""

echo "7. Extracting b4,r,lsb,xy (text: #33DDDD3\")..."
zsteg "$IMAGE" -E "b4,r,lsb,xy" "$OUTPUT_DIR/b4_r_lsb_xy.bin"
file "$OUTPUT_DIR/b4_r_lsb_xy.bin"
head -50 "$OUTPUT_DIR/b4_r_lsb_xy.bin" 2>/dev/null | strings
echo ""

echo "8. Extracting b4,g,lsb,xy (text: \"#334DC3\")..."
zsteg "$IMAGE" -E "b4,g,lsb,xy" "$OUTPUT_DIR/b4_g_lsb_xy.bin"
file "$OUTPUT_DIR/b4_g_lsb_xy.bin"
head -50 "$OUTPUT_DIR/b4_g_lsb_xy.bin" 2>/dev/null | strings
echo ""

echo "9. Extracting b4,b,lsb,xy (text: \"\"334DC3\")..."
zsteg "$IMAGE" -E "b4,b,lsb,xy" "$OUTPUT_DIR/b4_b_lsb_xy.bin"
file "$OUTPUT_DIR/b4_b_lsb_xy.bin"
head -50 "$OUTPUT_DIR/b4_b_lsb_xy.bin" 2>/dev/null | strings
echo ""

echo "10. Extracting b4,rgb,msb,xy (text: HDDDDDDD)..."
zsteg "$IMAGE" -E "b4,rgb,msb,xy" "$OUTPUT_DIR/b4_rgb_msb_xy.bin"
file "$OUTPUT_DIR/b4_rgb_msb_xy.bin"
head -50 "$OUTPUT_DIR/b4_rgb_msb_xy.bin" 2>/dev/null | strings
echo ""

echo "11. Extracting b4,rgba,lsb,xy (text: \"/\"/\"/\"/\"/\")..."
zsteg "$IMAGE" -E "b4,rgba,lsb,xy" "$OUTPUT_DIR/b4_rgba_lsb_xy.bin"
file "$OUTPUT_DIR/b4_rgba_lsb_xy.bin"
head -50 "$OUTPUT_DIR/b4_rgba_lsb_xy.bin" 2>/dev/null | strings
echo ""

echo "12. Extracting b4,abgr,msb,xy (text: HODODODODOD)..."
zsteg "$IMAGE" -E "b4,abgr,msb,xy" "$OUTPUT_DIR/b4_abgr_msb_xy.bin"
file "$OUTPUT_DIR/b4_abgr_msb_xy.bin"
head -50 "$OUTPUT_DIR/b4_abgr_msb_xy.bin" 2>/dev/null | strings
echo ""

echo "=== SUMMARY ==="
echo "All extracted files saved in: $OUTPUT_DIR/"
ls -lh "$OUTPUT_DIR/"

echo ""
echo "=== SEARCHING FOR CLUES ==="
grep -r -i "den\|bear\|hawk\|fox\|wolf\|eagle\|thedenisopen\|password\|submit" "$OUTPUT_DIR/" 2>/dev/null || echo "No matches found"
grep -r -E "http|https|www|\.com|\.org|\.gov" "$OUTPUT_DIR/" 2>/dev/null || echo "No URLs found"

