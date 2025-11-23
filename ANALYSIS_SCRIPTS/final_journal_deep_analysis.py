#!/usr/bin/env python3
"""
FINAL DEEP ANALYSIS of Journal Plain Text
Looking for ANYTHING that could be submission instructions or next clue
"""

import re
import zipfile
import os

journal_text = """Field Research Division – Bearden Reserve

 Compiled by: Dr. H. Kessler

Location: Sector B-12, Bearden Ridge

Document Type: Field Notes (Confidential)



[BEGIN TRANSCRIPT #14 – 

"They say if you follow the bears long enough, you'll find the den. But I think now the den follows you."]

Day 47

Deeply lethargic. The bear in Den 13 hasn't moved in thirty-nine days. The air here has weight—like something breathing through the rock. The collar emits that same low pulse, but the tone has... harmonics now. It's as though the sound is learning to speak back.

 We're told to stay. The containment field hums steadily, but sometimes I feel it pause—as if listening. I can hear my heartbeat reflected in the static. I think the bear's pulse syncs with mine when I write.





Day 51 

Everything looks the same. Everyone else is gone. Their gear is untouched, their data tablets still recording. No struggle. No blood. No tracks. Only that muffled thump in the walls—steady, rhythmic, like a second heart for the mountain.

When I press my ear to the stone, I swear I can hear... a voice. Not words, exactly—just the shape of words. I marked the spot. The rock feels soft there. Warm.





Day 58

Now the breathing is constant. The thermal scans show absence—a negative space shaped like a thing that used to be a bear. It's not missing. It's inverted.

 The collar's still transmitting. But it's not telemetry anymore—it's coordinates. Recursive ones.

I listened to the frequency through the headset and—God, the sound. It said my name, in my voice, but backwards.

I don't think I'm in Sector B-12 anymore. The terrain rearranges itself when I close my eyes.





Day 63 

We were wrong. It didn't need the den. It is the den. The forest outside pulses, expands, contracts—breathes. When I step outside, my breath comes out white, and the ground answers with its own exhale.

The signal follows me now. I hear it in the electric buzz of my teeth.

I looked at my reflection in the visor. The eyes blinked out of sync.





Day 67 

All I do is sleep now. I dream of soil pressing around me like warm fur. When I breathe, I taste roots and blood. I see through its eyes. The forest floor is moving, everything writhing like muscle.

When it eats, I feel full. When it sleeps, I vanish.

There's a new signal embedded in the static now. A phrase repeated endlessly:

thedenisopen thedenisopen thedenisopen





Day 71 

Keep dreaming. The others whisper from beneath the moss. Their mouths filled with light, not sound. I tried to dig one up. I found no body—just a hollow with a heartbeat.

We're all part of something large, slow, and patient.

The signal's origin now matches my own pulse.

I think the collar is inside me.





Day 75 

Everything dissolves around the edges. Even the words.

The breathing is coming from within my chest cavity. I can feel its rhythm overwriting mine, carving tunnels through my ribs.

When I sleep, I wake up deeper.

It knows the code.

It is the code.





Day 79

Silence is a lie. The quiet is only what it sounds like when something enormous is listening.

The den hums inside my skull, rearranging letters on my log. I type a sentence, and something else finishes it for me.

I don't know if this is me anymore.

(If you are reading this: it already has your scent.)





Day 81 

Can't feel my hands. The pen keeps moving. I can't stop it.

My mouth keeps forming words I never think. The language is geometric now—made of breath and pressure, not sound.

It showed me how the world looks from below. The roots glow. The bones are just antennae. The bears were just vessels.





Day 84

Oh, the things we've remembered. The old names, the first hunger, the way the dirt hums when you whisper into it.

There are patterns in the decay—fractals repeating in fur, in bark, in flesh.

If I listen closely enough, I can hear the spaces between atoms—tiny, screaming echoes.

(there's something hidden in the split between words: [REDACTED])





Day 88

Den is not a place. It's a process. A folding inward.

The air tastes metallic, charged, alive.

The mountain is awake now, and it remembers every step we took on its skin.

Our bodies were never intruders; we were invitations.

Day 92

 Eat. Sleep. Dream. Repeat.

The pattern becomes everything.

The dirt above me feels thinner every day.

Sometimes I think I can see through it—the sky a pulsing membrane of light and sound.

The dream is no longer a dream. It's writing back.

[TRANSMISSION CONTINUES — UNAUTHORIZED SIGNAL DETECTED]"""

print("=" * 80)
print("🔍 FINAL DEEP JOURNAL ANALYSIS")
print("=" * 80)

# ============================================================================
# ANALYSIS 1: Extract ALL Unique Phrases
# ============================================================================
print("\n" + "=" * 80)
print("📝 ANALYSIS 1: KEY PHRASES & CODES")
print("=" * 80)

key_phrases = [
    "thedenisopen",
    "DENWAKESCODE",
    "It knows the code",
    "It is the code",
    "[REDACTED]",
    "split between words",
    "TRANSMISSION CONTINUES",
    "UNAUTHORIZED SIGNAL DETECTED"
]

print("\n🔑 Key phrases found:")
for phrase in key_phrases:
    if phrase.lower() in journal_text.lower():
        print(f"   ✓ {phrase}")

# ============================================================================
# ANALYSIS 2: Numbers and Coordinates
# ============================================================================
print("\n" + "=" * 80)
print("🔢 ANALYSIS 2: ALL NUMBERS")
print("=" * 80)

numbers = re.findall(r'\b\d+\b', journal_text)
unique_numbers = sorted(set(numbers), key=lambda x: int(x))

print(f"\n📊 Unique numbers: {', '.join(unique_numbers)}")
print(f"\n💡 Special numbers:")
print(f"   - Transcript #: 14")
print(f"   - Den number: 13")
print(f"   - Days unmoved: 39")
print(f"   - Sector: B-12")
print(f"   - Day entries: 47, 51, 58, 63, 67, 71, 75, 79, 81, 84, 88, 92")

# ============================================================================
# ANALYSIS 3: Parenthetical Clues
# ============================================================================
print("\n" + "=" * 80)
print("📌 ANALYSIS 3: PARENTHETICAL CLUES")
print("=" * 80)

parens = re.findall(r'\([^)]+\)', journal_text)
print(f"\n📝 Found {len(parens)} parenthetical statements:")
for i, p in enumerate(parens, 1):
    print(f"   {i}. {p}")

# ============================================================================
# ANALYSIS 4: Quoted Text
# ============================================================================
print("\n" + "=" * 80)
print("💬 ANALYSIS 4: QUOTED TEXT")
print("=" * 80)

quotes = re.findall(r'"([^"]+)"', journal_text)
print(f"\n📝 Found {len(quotes)} quoted statements:")
for i, q in enumerate(quotes, 1):
    print(f"   {i}. \"{q}\"")

# ============================================================================
# ANALYSIS 5: Bracketed Instructions
# ============================================================================
print("\n" + "=" * 80)
print("📋 ANALYSIS 5: BRACKETED INSTRUCTIONS")
print("=" * 80)

brackets = re.findall(r'\[([^\]]+)\]', journal_text)
print(f"\n📝 Found {len(brackets)} bracketed items:")
for i, b in enumerate(brackets, 1):
    print(f"   {i}. [{b}]")

# Check what's around [REDACTED]
redacted_context = re.search(r'(.{100})\[REDACTED\](.{100})', journal_text, re.DOTALL)
if redacted_context:
    before = redacted_context.group(1).strip()
    after = redacted_context.group(2).strip()
    print(f"\n🔍 Context around [REDACTED]:")
    print(f"   Before: ...{before[-50:]}")
    print(f"   After: {after[:50]}...")

# ============================================================================
# ANALYSIS 6: "Split between words" Clue
# ============================================================================
print("\n" + "=" * 80)
print("🔍 ANALYSIS 6: 'SPLIT BETWEEN WORDS' CLUE")
print("=" * 80)

# Find the exact text around "split between words"
split_context = re.search(r'(.{200})split between words(.{200})', journal_text, re.IGNORECASE | re.DOTALL)
if split_context:
    full_context = split_context.group(0)
    print(f"\n📝 Full context:")
    print(f"   {full_context}")
    
    # Extract words around [REDACTED]
    words_before_redacted = re.findall(r'\b\w+\b', split_context.group(1))[-5:]
    words_after_redacted = re.findall(r'\b\w+\b', split_context.group(2))[:5]
    
    print(f"\n🔤 Words before [REDACTED]: {' '.join(words_before_redacted)}")
    print(f"🔤 Words after [REDACTED]: {' '.join(words_after_redacted)}")
    
    # Try combining
    if words_before_redacted and words_after_redacted:
        last_before = words_before_redacted[-1]
        first_after = words_after_redacted[0]
        print(f"\n💡 'Split between words' combinations:")
        print(f"   - Last + First: {last_before}{first_after}")
        print(f"   - Last + First (with space): {last_before} {first_after}")
        print(f"   - First + Last: {first_after}{last_before}")

# ============================================================================
# ANALYSIS 7: Password Candidates from Journal
# ============================================================================
print("\n" + "=" * 80)
print("🔑 ANALYSIS 7: GENERATE PASSWORD CANDIDATES")
print("=" * 80)

password_candidates = []

# From key phrases
password_candidates.extend([
    "thedenisopen",
    "THEDENISOPEN",
    "TheDenIsOpen",
    "DENWAKESCODE",
    "denwakescode",
    "DenWakesCode",
])

# From numbers
password_candidates.extend([
    "14",  # Transcript
    "13",  # Den
    "39",  # Days
    "B12",  # Sector
    "1413",  # Transcript + Den
    "1339",  # Den + Days
    "Den13",
    "DEN13",
    "Transcript14",
    "SectorB12",
])

# From author/location
password_candidates.extend([
    "Kessler",
    "HKessler",
    "DrHKessler",
    "BeardenReserve",
    "BeardenRidge",
])

# From corrupted text hints
password_candidates.extend([
    "DENISMEISTHESOIL",
    "denismeisthesoil",
])

# From "split between words" - words around [REDACTED]
if split_context and words_before_redacted and words_after_redacted:
    last_before = words_before_redacted[-1]
    first_after = words_after_redacted[0]
    password_candidates.extend([
        f"{last_before}{first_after}",
        f"{first_after}{last_before}",
        f"{last_before}{first_after}".lower(),
        f"{last_before}{first_after}".upper(),
    ])

# Remove duplicates
password_candidates = list(dict.fromkeys(password_candidates))

print(f"\nGenerated {len(password_candidates)} password candidates:")
for i, pwd in enumerate(password_candidates, 1):
    print(f"  {i:2d}. {pwd}")

# ============================================================================
# TRY ALL PASSWORDS
# ============================================================================
print("\n" + "=" * 80)
print("🔓 TRYING ALL PASSWORDS ON F89E9HWEFLKJ32.zip")
print("=" * 80)

zip_path = "F89E9HWEFLKJ32.zip"
extract_path = "F89E9HWEFLKJ32_Extracted"

if not os.path.exists(extract_path):
    os.makedirs(extract_path)

success = False
for i, password in enumerate(password_candidates, 1):
    print(f"  #{i:2d}. Trying '{password}'...", end=' ')
    try:
        with zipfile.ZipFile(zip_path, 'r') as zf:
            zf.extractall(extract_path, pwd=password.encode('utf-8'))
            print(f"✅✅✅ SUCCESS! ✅✅✅")
            print(f"\n" + "=" * 80)
            print("🎉🎉🎉 PASSWORD FOUND! 🎉🎉🎉")
            print("=" * 80)
            print(f"\n🔑 Password: '{password}'")
            print(f"📖 Source: Journal analysis")
            success = True
            
            print("\n" + "=" * 80)
            print("📂 EXTRACTED FILES:")
            print("=" * 80)
            for root, dirs, files in os.walk(extract_path):
                for file in files:
                    file_path = os.path.join(root, file)
                    rel_path = file_path.replace(extract_path + os.sep, '')
                    size = os.path.getsize(file_path)
                    print(f"  ✓ {rel_path} ({size:,} bytes)")
            break
    except RuntimeError:
        print("❌")
        pass
    except Exception as e:
        if "password" not in str(e).lower():
            print(f"Error: {e}")
        else:
            print("❌")

if not success:
    print(f"\n\n❌ Tried all {len(password_candidates)} passwords - none worked")

# ============================================================================
# FINAL SUMMARY
# ============================================================================
print("\n" + "=" * 80)
print("📋 FINAL SUMMARY")
print("=" * 80)

print(f"""
Journal Analysis Complete:
- Key phrase: "thedenisopen" (appears 3 times)
- Hidden riddle: DENWAKESCODE (first letters of days)
- Clue: "split between words: [REDACTED]"
- Clue: "It knows the code. It is the code."
- Numbers: 14, 13, 39, B-12, Days 47-92

Password attempts: {len(password_candidates)}
Result: {'✅ FOUND!' if success else '❌ Not found'}

{'CONCLUSION:' if not success else ''}
{'''The password is NOT in the journal text.
Based on professor's statement: "malalaman nila na nasolve na pag nakita nila yung instructions kung pano ipapasa"

The submission instructions must be VISIBLE in:
1. Google Docs comments
2. Google Drive folder description
3. Spreadsheet comments/notes
4. Form confirmation email
5. Another file in Google Drive folder

CHECK THESE LOCATIONS NOW!''' if not success else ''}
""")

print("\n" + "=" * 80)

