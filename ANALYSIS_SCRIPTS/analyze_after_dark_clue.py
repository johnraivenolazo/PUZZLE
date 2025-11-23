#!/usr/bin/env python3
"""
ANALYZE "AFTER DARK" CLUE - Check what comes AFTER "dark" entries!
"""

import os

print("=" * 80)
print("🔍 ANALYZING 'AFTER DARK' CLUE")
print("=" * 80)

# ============================================================================
# INCIDENT NOTES - What comes AFTER "dark"?
# ============================================================================
print("\n" + "=" * 80)
print("📝 INCIDENT NOTES - What comes AFTER 'dark'?")
print("=" * 80)

incident_file = r"C:\Users\aven\Downloads\Compressed\Forest Road Incident – DO NOT OPEN\incident_notes.txt"

with open(incident_file, 'rb') as f:
    incident_content = f.read().decode('utf-8', errors='ignore')

# Find "dark" in the text
dark_pos = incident_content.lower().find('dark')
if dark_pos >= 0:
    after_dark = incident_content[dark_pos + 4:].strip()
    print(f"\n✅ Text AFTER 'dark':")
    print(f"   → '{after_dark}'")
    print(f"   → Full text after 'dark': {incident_content[dark_pos:]}")
    
    # Extract anything after the period
    period_pos = after_dark.find('.')
    if period_pos >= 0:
        after_period = after_dark[period_pos+1:].strip()
        if after_period:
            print(f"\n   💡 After period: '{after_period}'")

# ============================================================================
# FOOTAGE INDEX - What comes AFTER "dark" entries?
# ============================================================================
print("\n" + "=" * 80)
print("📹 FOOTAGE INDEX - What comes AFTER 'dark' entries?")
print("=" * 80)

footage_file = r"C:\Users\aven\Downloads\Compressed\Forest Road Incident – DO NOT OPEN\footage_index.csv"

with open(footage_file, 'rb') as f:
    footage_content = f.read().decode('utf-8', errors='ignore')

# Find lines with "Dark" (case insensitive)
lines = footage_content.split('\n')
dark_indices = []

for i, line in enumerate(lines):
    if 'dark' in line.lower():
        dark_indices.append(i)
        print(f"\n   Row {i+1}: {line.strip()}")

# Check what comes AFTER each "dark" entry
print(f"\n🔍 What comes AFTER 'dark' entries:")
for idx in dark_indices:
    if idx + 1 < len(lines):
        next_line = lines[idx + 1].strip()
        if next_line:
            print(f"\n   ✅ After Row {idx+1} (Dark entry):")
            print(f"      → {next_line}")
    
    # Also check what's at the END of that dark line
    dark_line = lines[idx]
    dark_pos = dark_line.lower().find('dark')
    if dark_pos >= 0:
        after_dark = dark_line[dark_pos + 4:].strip()
        if after_dark:
            print(f"      → After 'dark' in same line: '{after_dark}'")

# ============================================================================
# CHECK LAST LINE - "Dark frame to end"
# ============================================================================
print("\n" + "=" * 80)
print("🔍 CHECKING LAST LINE: 'Dark frame to end'")
print("=" * 80)

last_line = lines[-2] if len(lines) > 1 else lines[-1] if lines else ""
print(f"\n📝 Last line: {last_line.strip()}")

if 'dark frame to end' in last_line.lower():
    print(f"\n   💡 'Dark frame to end' = Last entry")
    print(f"      → Maybe 'end' is a clue?")
    print(f"      → Or maybe submission is at the END?")

# ============================================================================
# INTERPRETATION: "Do not follow the road AFTER dark"
# ============================================================================
print("\n" + "=" * 80)
print("💡 INTERPRETATION: 'Do not follow the road AFTER dark'")
print("=" * 80)

print("""
🔍 Possible meanings:

1. **"AFTER dark" = After the word "dark"**
   → Check what comes after "dark" in text/files
   → Maybe there's a hidden URL/code there

2. **"AFTER dark" = After dark entries in footage**
   → Row 17: "Dark silhouette" 
   → Row 31: "Dark frame to end"
   → Check what comes after these entries

3. **"AFTER dark" = After frame with "dark"**
   → Frame 09: "Dark silhouette"
   → Frame 23: "Dark frame to end"
   → Check frames after these (10, 24, etc.)

4. **"AFTER dark" = Don't follow obvious path after finding "dark"**
   → We found "dark" entries
   → Don't follow obvious path from here
   → Need to look elsewhere

5. **"AFTER dark" = Time-related**
   → "After dark" = night time
   → Maybe check timestamps after dark time?
   → All timestamps are 23:05 (after dark!)

💡 What if "after dark" means:
   → Look for something AFTER we found "dark"
   → Or check what's hidden AFTER the word "dark"
   → Or submission is AFTER "dark" clues
""")

# ============================================================================
# CHECK FRAMES AFTER DARK ENTRIES
# ============================================================================
print("\n" + "=" * 80)
print("🔍 CHECK FRAMES AFTER 'DARK' ENTRIES")
print("=" * 80)

# Frame 09 = "Dark silhouette"
# Frame 10 comes after
# Frame 23 = "Dark frame to end"  
# Frame 24+ would come after, but it's the end

print("\n   📹 Frame 09: 'Dark silhouette'")
print("   📹 Frame 10: (comes after frame 09)")

frame10_line = None
for line in lines:
    if 'bear_dashcam_frame10' in line.lower():
        frame10_line = line
        print(f"      → {frame10_line.strip()}")

print("\n   📹 Frame 23: 'Dark frame to end'")
print("      → This is the last frame")
print("      → Nothing comes after this")

# ============================================================================
# CHECK IF "AFTER DARK" IS A CODE/URL
# ============================================================================
print("\n" + "=" * 80)
print("🔍 CHECK IF 'AFTER DARK' OR VARIATIONS ARE CODES/URLS")
print("=" * 80)

variations = [
    "afterdark",
    "AFTERDARK",
    "after-dark",
    "after_dark",
    "afterdark23",  # Frame 23 is "dark frame to end"
    "afterdark09",  # Frame 09 is "dark silhouette"
]

print(f"\n💡 Possible codes based on 'after dark':")
for var in variations:
    print(f"   - {var}")

# ============================================================================
# SUMMARY
# ============================================================================
print("\n" + "=" * 80)
print("🎯 SUMMARY - 'AFTER DARK' ANALYSIS")
print("=" * 80)

print("""
✅ FOUND:
   - Incident notes: "Do not follow the road after dark"
   - Footage index: Row 17 = "Dark silhouette" (Frame 09)
   - Footage index: Row 31 = "Dark frame to end" (Frame 23)

🔍 "AFTER DARK" POSSIBLE MEANINGS:
   1. After the word "dark" (check what follows)
   2. After dark entries in footage (Frame 10, etc.)
   3. After Frame 23 (but it's the end)
   4. Time-related (all timestamps are 23:05 = after dark!)
   5. Code/password: "afterdark", "AFTERDARK", etc.

🚀 NEXT STEPS:
   1. Check if "afterdark" is password for F89E9HWEFLKJ32.zip
   2. Check frames 10, 24 (if exists) for hidden data
   3. Check what comes after "dark" in raw files
   4. Look for submission links in frames after dark entries
""")

print("\n" + "=" * 80)

