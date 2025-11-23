#!/bin/bash
# Simple Stegseek Usage Examples
# Run these commands in WSL

echo "=== STEGSEEK SIMPLE USAGE ==="
echo ""

# Example 1: Try with a wordlist
echo "Example 1: Using wordlist"
echo "Command: stegseek image.png wordlist.txt output"
echo ""

# Example 2: Try with rockyou.txt (common passwords)
echo "Example 2: Using rockyou.txt (if available)"
echo "Command: stegseek image.png /usr/share/wordlists/rockyou.txt output"
echo ""

# Example 3: Try without password
echo "Example 3: Try without password"
echo "Command: stegseek image.png '' output"
echo ""

# Example 4: Check specific image from puzzle
if [ -f "DOWNLOADED_FILES/u8x31u98x11xx12.png" ]; then
    echo "Example 4: Checking original image"
    echo "Creating wordlist..."
    cat > /tmp/puzzle_words.txt << EOF
thedenisopen
ROAD6120
den
bear
password
EOF
    
    echo "Running: stegseek DOWNLOADED_FILES/u8x31u98x11xx12.png /tmp/puzzle_words.txt /tmp/extracted"
    stegseek "DOWNLOADED_FILES/u8x31u98x11xx12.png" /tmp/puzzle_words.txt /tmp/extracted
    if [ -f "/tmp/extracted" ]; then
        echo "✓ Found hidden data!"
        file /tmp/extracted
        head -20 /tmp/extracted
    fi
fi

