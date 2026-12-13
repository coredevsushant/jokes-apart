# Examples & How to Train This Skill Further

## Files Included

1. **`garage_reel_v4_fixed.txt`** - Production-ready V4 Garage Reel script using `वॉट्सऐप`, fixed `भाई! क्या सिस्टम है!`, clean dialogue separation (`बोलो। [short_pause] सर,`), `[long_pause]` before `रुक जाओ!`, and natural clause-end emphasis (`अभी कमेंट में लिखो, लिंक!`).
2. **`whatsapp_and_pause_ab_test.txt`** - A 15-second calibration test comparing `वॉट्सऐप` vs `व्हाट्सऐप` vs `WhatsApp` plus the exact `[long_pause]` + clause-end emphasis beats.

## How to Train & Expand the Skill

1. Run `whatsapp_and_pause_ab_test.txt` in CloneVoice on **Alok Malhotra** (`HIN Hindi`, `Fast 1.1x`).
2. Download the `.mp3` and upload it back to Gemini with a prompt like:
   > *"Audit this CloneVoice test audio using my clonevoice-hindi-voiceover skill, tell me which option won, and update the skill's phonetics dictionary and training log."*
3. Every time you discover a new tricky word (e.g., `UPI`, `QR code`, `invoice`, `PDF`, `booking`) or a better pause rule, add it to `references/hinglish_phonetics_dictionary.md` and `references/training_log.md`, then ask Gemini to update the saved skill.
