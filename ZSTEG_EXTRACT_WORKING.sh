#!/bin/bash
# Working zsteg extraction commands

IMAGE="DOWNLOADED_FILES/u8x31u98x11xx12.png"
OUTPUT_DIR="FINDINGS/ZSTEG_EXTRACTED"
mkdir -p "$OUTPUT_DIR"

echo "=== EXTRACTING WITH ZSTEG (Working Syntax) ==="
echo ""

# Method 1: Use zsteg with output redirection
echo "Method 1: Extracting b4,g,lsb,xy (Color code #334DC3)..."
zsteg "$IMAGE" -E "b4,g,lsb,xy" > "$OUTPUT_DIR/b4_g_lsb_xy.txt" 2>&1
if [ -f "$OUTPUT_DIR/b4_g_lsb_xy.txt" ] && [ -s "$OUTPUT_DIR/b4_g_lsb_xy.txt" ]; then
    echo "✓ Extracted to: $OUTPUT_DIR/b4_g_lsb_xy.txt"
    echo "Size: $(stat -c%s "$OUTPUT_DIR/b4_g_lsb_xy.txt") bytes"
    echo "First 100 chars:"
    head -c 100 "$OUTPUT_DIR/b4_g_lsb_xy.txt"
    echo ""
else
    echo "✗ No output file created"
fi
echo ""

# Method 2: Try using zsteg -o (output) flag if available
echo "Method 2: Trying -o flag..."
zsteg "$IMAGE" -E "b4,g,lsb,xy" -o "$OUTPUT_DIR/b4_g_output.bin" 2>&1
if [ -f "$OUTPUT_DIR/b4_g_output.bin" ] && [ -s "$OUTPUT_DIR/b4_g_output.bin" ]; then
    echo "✓ Extracted to: $OUTPUT_DIR/b4_g_output.bin"
    file "$OUTPUT_DIR/b4_g_output.bin"
else
    echo "✗ -o flag didn't work"
fi
echo ""

# Method 3: Use zsteg with pipe to file
echo "Method 3: Using pipe..."
zsteg "$IMAGE" -E "b4,g,lsb,xy" | dd of="$OUTPUT_DIR/b4_g_piped.bin" bs=1 2>/dev/null
if [ -f "$OUTPUT_DIR/b4_g_piped.bin" ] && [ -s "$OUTPUT_DIR/b4_g_piped.bin" ]; then
    echo "✓ Extracted via pipe to: $OUTPUT_DIR/b4_g_piped.bin"
    file "$OUTPUT_DIR/b4_g_piped.bin"
    echo "First 50 bytes:"
    hexdump -C "$OUTPUT_DIR/b4_g_piped.bin" | head -3
else
    echo "✗ Pipe method didn't work"
fi
echo ""

# Method 4: Just show what zsteg detects (simpler)
echo "Method 4: Full zsteg output..."
zsteg "$IMAGE" -a > "$OUTPUT_DIR/full_zsteg_output.txt" 2>&1
echo "✓ Full output saved to: $OUTPUT_DIR/full_zsteg_output.txt"
echo ""

# Check what files were created
echo "=== FILES CREATED ==="
ls -lh "$OUTPUT_DIR/"
echo ""

# Try to read the most promising one
if [ -f "$OUTPUT_DIR/b4_g_lsb_xy.txt" ]; then
    echo "=== CONTENT OF b4_g_lsb_xy.txt ==="
    cat "$OUTPUT_DIR/b4_g_lsb_xy.txt"
    echo ""
fi

