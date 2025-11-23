#!/bin/bash
# Extract all file types found by zsteg

IMAGE="DOWNLOADED_FILES/u8x31u98x11xx12.png"
OUTPUT_DIR="FINDINGS/ZSTEG_EXTRACTED"
mkdir -p "$OUTPUT_DIR"

echo "=== EXTRACTING ALL FILES FROM ZSTEG ==="
echo ""

# Most important: FAX file!
echo "1. EXTRACTING FAX FILE (b5,rgba,lsb,xy)..."
zsteg "$IMAGE" -E "b5,rgba,lsb,xy" -o "$OUTPUT_DIR/FAX_file.tiff" 2>&1
if [ -f "$OUTPUT_DIR/FAX_file.tiff" ] && [ -s "$OUTPUT_DIR/FAX_file.tiff" ]; then
    echo "✓ FAX file extracted!"
    file "$OUTPUT_DIR/FAX_file.tiff"
    ls -lh "$OUTPUT_DIR/FAX_file.tiff"
else
    echo "Trying different extraction method..."
    zsteg "$IMAGE" -E "b5,rgba,lsb,xy" > "$OUTPUT_DIR/FAX_file.raw" 2>&1
    if [ -f "$OUTPUT_DIR/FAX_file.raw" ] && [ -s "$OUTPUT_DIR/FAX_file.raw" ]; then
        echo "✓ FAX data extracted to raw file"
        file "$OUTPUT_DIR/FAX_file.raw"
    fi
fi
echo ""

# Packed data
echo "2. EXTRACTING PACKED DATA (b5p,abgr,msb,xy)..."
zsteg "$IMAGE" -E "b5p,abgr,msb,xy" -o "$OUTPUT_DIR/packed_data.bin" 2>&1
if [ -f "$OUTPUT_DIR/packed_data.bin" ] && [ -s "$OUTPUT_DIR/packed_data.bin" ]; then
    echo "✓ Packed data extracted!"
    file "$OUTPUT_DIR/packed_data.bin"
    ls -lh "$OUTPUT_DIR/packed_data.bin"
else
    zsteg "$IMAGE" -E "b5p,abgr,msb,xy" > "$OUTPUT_DIR/packed_data.raw" 2>&1
    if [ -f "$OUTPUT_DIR/packed_data.raw" ] && [ -s "$OUTPUT_DIR/packed_data.raw" ]; then
        echo "✓ Packed data extracted to raw file"
        file "$OUTPUT_DIR/packed_data.raw"
    fi
fi
echo ""

# ADCP file
echo "3. EXTRACTING ADCP FILE (b7p,abgr,msb,xy)..."
zsteg "$IMAGE" -E "b7p,abgr,msb,xy" -o "$OUTPUT_DIR/ADCP_file.bin" 2>&1
if [ -f "$OUTPUT_DIR/ADCP_file.bin" ] && [ -s "$OUTPUT_DIR/ADCP_file.bin" ]; then
    echo "✓ ADCP file extracted!"
    file "$OUTPUT_DIR/ADCP_file.bin"
else
    zsteg "$IMAGE" -E "b7p,abgr,msb,xy" > "$OUTPUT_DIR/ADCP_file.raw" 2>&1
    if [ -f "$OUTPUT_DIR/ADCP_file.raw" ] && [ -s "$OUTPUT_DIR/ADCP_file.raw" ]; then
        echo "✓ ADCP data extracted to raw file"
        file "$OUTPUT_DIR/ADCP_file.raw"
    fi
fi
echo ""

# Color swatches
echo "4. EXTRACTING COLOR SWATCHES..."
zsteg "$IMAGE" -E "b1,bgr,lsb,xy" -o "$OUTPUT_DIR/color_swatch_18720.aco" 2>&1
zsteg "$IMAGE" -E "b8,rgba,lsb,xy" -o "$OUTPUT_DIR/color_swatch_255_lsb.aco" 2>&1
zsteg "$IMAGE" -E "b8,rgba,msb,xy" -o "$OUTPUT_DIR/color_swatch_255_msb.aco" 2>&1

echo ""
echo "=== SUMMARY ==="
ls -lh "$OUTPUT_DIR/"
echo ""

echo "=== TRYING TO VIEW/OPEN FILES ==="
# Try to convert FAX to viewable image
if [ -f "$OUTPUT_DIR/FAX_file.tiff" ] || [ -f "$OUTPUT_DIR/FAX_file.raw" ]; then
    echo "FAX file found - try to convert to PNG:"
    if command -v convert &> /dev/null; then
        if [ -f "$OUTPUT_DIR/FAX_file.tiff" ]; then
            convert "$OUTPUT_DIR/FAX_file.tiff" "$OUTPUT_DIR/FAX_file.png" 2>&1
            echo "Converted to PNG: $OUTPUT_DIR/FAX_file.png"
        fi
    fi
    echo "Try viewing with: gimp, feh, or any image viewer"
fi

