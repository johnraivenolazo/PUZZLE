#!/bin/bash
# Comprehensive Stegseek Analysis for All Puzzle Images
# Run this in WSL

echo "=== STEGSEEK COMPREHENSIVE ANALYSIS ==="
echo ""

# Create wordlist from puzzle clues
WORDLIST="FINDINGS/stegseek_wordlist.txt"

echo "Creating wordlist from puzzle clues..."
cat > "$WORDLIST" << 'EOF'
# Puzzle Solution
thedenisopen

# Journal keywords
den
bear
Bearden
B-12
ROAD6120
Den13
forest
road
northern
kessler
H1D-D17-D29-D38-D3N_

# Poem animals
hawk
fox
wolf
bear
eagle

# Common passwords (from puzzle context)
password
ROAD6120
denisopen
the den is open
Bearden
BearDen
SectorB12
B12
den13
road6120
6120

# Numbers from puzzle
6120
47
51
58
63
67
71
75
79
81
84
88
92

# Combined patterns
thedenisopen
denisopen
ROAD6120
Bearden6120

# Empty password (sometimes works)
EOF

# Add all unique words from journal (if available)
if [ -f "DOWNLOADED_FILES/BRN_OBS47_Journal_Kessler_EXTRACTED.txt" ]; then
    echo "Extracting words from journal..."
    # Extract words and add to wordlist
    grep -oE '\b[a-zA-Z]{4,}\b' "DOWNLOADED_FILES/BRN_OBS47_Journal_Kessler_EXTRACTED.txt" | sort -u >> "$WORDLIST" 2>/dev/null
fi

# Remove duplicates and empty lines
sort -u "$WORDLIST" -o "$WORDLIST"
sed -i '/^$/d' "$WORDLIST"

echo "Wordlist created: $WORDLIST ($(wc -l < "$WORDLIST") lines)"
echo ""

# Find all image files
echo "Finding all image files..."
IMAGES=()

# Original image
if [ -f "DOWNLOADED_FILES/u8x31u98x11xx12.png" ]; then
    IMAGES+=("DOWNLOADED_FILES/u8x31u98x11xx12.png")
fi

# Camera frames
for i in {01..23}; do
    if [ -f "DOWNLOADED_FILES/Forest Road Incident – DO NOT OPEN/camera_frame_$i.png" ]; then
        IMAGES+=("DOWNLOADED_FILES/Forest Road Incident – DO NOT OPEN/camera_frame_$i.png")
    fi
    if [ -f "DOWNLOADED_FILES/Forest Road Incident – DO NOT OPEN/bear_dashcam_frame$i.jpg" ]; then
        IMAGES+=("DOWNLOADED_FILES/Forest Road Incident – DO NOT OPEN/bear_dashcam_frame$i.jpg")
    fi
done

# Any other images
find "DOWNLOADED_FILES" -type f \( -iname "*.png" -o -iname "*.jpg" -o -iname "*.jpeg" -o -iname "*.bmp" \) 2>/dev/null | while read img; do
    IMAGES+=("$img")
done

echo "Found ${#IMAGES[@]} image files to analyze"
echo ""

# Create output directory
mkdir -p "FINDINGS/STEGSEEK_EXTRACTED"

# Function to run stegseek on an image
run_stegseek() {
    local image="$1"
    local basename=$(basename "$image" | sed 's/\.[^.]*$//')
    local output_dir="FINDINGS/STEGSEEK_EXTRACTED/${basename}"
    
    mkdir -p "$output_dir"
    
    echo "=== Analyzing: $basename ==="
    
    # Try stegseek with wordlist
    echo "  [1/3] Running stegseek with wordlist..."
    if stegseek "$image" "$WORDLIST" "$output_dir/${basename}_extracted" 2>&1 | tee "$output_dir/stegseek_output.txt"; then
        echo "  ✓ Success! Check $output_dir/"
        # List extracted files
        if [ -f "$output_dir/${basename}_extracted" ]; then
            file "$output_dir/${basename}_extracted"
            echo ""
        fi
    else
        echo "  ✗ No data found with wordlist"
    fi
    
    # Try stegseek brute force (with limited attempts)
    echo "  [2/3] Running stegseek brute force (rockyou.txt)..."
    if [ -f "/usr/share/wordlists/rockyou.txt" ]; then
        if timeout 300 stegseek "$image" /usr/share/wordlists/rockyou.txt "$output_dir/${basename}_bruteforce" 2>&1 | tee -a "$output_dir/stegseek_output.txt"; then
            echo "  ✓ Brute force found password!"
            file "$output_dir/${basename}_bruteforce"
        else
            echo "  ✗ Brute force timeout/no match"
        fi
    else
        echo "  ! rockyou.txt not found, skipping brute force"
    fi
    
    # Try stegseek without password (sometimes works)
    echo "  [3/3] Trying stegseek without password..."
    if stegseek "$image" "" "$output_dir/${basename}_nopass" 2>&1 | tee -a "$output_dir/stegseek_output.txt"; then
        echo "  ✓ Success without password!"
        file "$output_dir/${basename}_nopass"
    else
        echo "  ✗ No data without password"
    fi
    
    echo ""
}

# Analyze each image
for image in "${IMAGES[@]}"; do
    if [ -f "$image" ]; then
        run_stegseek "$image"
    fi
done

echo ""
echo "=== ANALYSIS COMPLETE ==="
echo "Results saved in: FINDINGS/STEGSEEK_EXTRACTED/"
echo ""
echo "Checking for extracted files..."
find "FINDINGS/STEGSEEK_EXTRACTED" -type f ! -name "*.txt" -exec file {} \; | head -20

