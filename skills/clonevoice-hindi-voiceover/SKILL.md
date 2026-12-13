---
name: clonevoice-hindi-voiceover
description: Generate clean, copy-paste-ready Hindi and Hinglish text-to-speech voiceover transcripts for CloneVoice (app.clonevoice.ai) Reels, Shorts, and explainers. Use when the user asks to write, rewrite, or optimize a Hindi or Hinglish voiceover transcript for CloneVoice, fix TTS pronunciation, diction, pauses, or emphasis, or train and update the phonetics dictionary from test audio. Outputs transcript text only without opening the browser or generating audio.
---

# CloneVoice Hindi Voiceover

Generate clean, expressive, copy-paste-ready Hindi and Hinglish voiceover transcripts optimized for CloneVoice (`HIN Hindi`, System voices such as **Alok Malhotra** or **Amit Kumar**).

## Output Contract (Transcript Only)

- **Generate the transcript text only.** Do not open CloneVoice, do not run browser automation, and do not generate audio files.
- Present the final Hindi/Hinglish script in a single clean, copy-paste-ready block with zero stage directions, zero timestamps, and zero extra headers inside the script text.
- Only include a brief note about CloneVoice Preview Segments pause tags (`[short_pause]` / `[long_pause]`) or Speed (`1.1x`) if the user asks for pacing notes; otherwise keep the response strictly focused on the ready-to-paste transcript.

## When to Use

- Converting or writing a Hindi/Hinglish Reel, Short, or explainer transcript for CloneVoice.
- Fixing mispronounced English loanwords (such as WhatsApp, button, notification, or numbers) in CloneVoice Hindi scripts.
- Rewriting sentences to fix swallowed pauses, awkward hitches, or flat keyword emphasis.
- Auditing an uploaded `.mp3` to return a corrected transcript and update `references/hinglish_phonetics_dictionary.md` or `references/training_log.md`.

## Core Transcript Rules

### 1. Clean Devanagari Phonetics

Consult `references/hinglish_phonetics_dictionary.md` before finalizing any transcript.

- Write English loanwords phonetically in Devanagari with exact nuktas (`फ़`, `ज़`) so the Hindi model does not stumble on code switching.
- Spell **WhatsApp** as `वॉट्सऐप` (with `ऑ` and `ऐ`) instead of `व्हाट्सएप`, which flattens into *"वाटसेप"* on Alok Malhotra.
- Avoid consonant clusters that trigger retroflex glitches: use `कस्टमर` instead of `कस्टमर्स` (which can sound like *"कष्टमर्स"*).
- Spell hard English consonants cleanly in Devanagari (for example, `बटन` instead of `button` so it does not soften to *"बतन"*).
- Spell numbers the way Indians say them in Reels: use `नाइंटी नाइन रुपए` for modern SaaS punch, or `99 रुपए` only when traditional *"निन्यानवे"* fits the tone.

### 2. Punctuation, Pauses, and Emphasis

Consult `references/pause_and_pacing_playbook.md` for the full pause matrix.

- **Never use ellipses (`...`)** in CloneVoice Hindi transcripts. Ellipses confuse the segmenter and cause skipped or garbled lines.
- **Never use em-dashes (`—`) or decorative quotes (`"..."`)** inside short Reel lines; they trigger unnatural mid-phrase hitches.
- Use standard Devanagari purna viram (`।`), `?`, `!`, and sparing commas (`,`) for clean sentence rhythm.
- Highlight key words using **clause position** instead of mid-phrase pauses or ALL CAPS:
  - Put the power word at the end of a short sentence with `!` (for example, `अभी कमेंट में लिखो, लिंक!` instead of `अभी कमेंट में लिंक लिखो`).
  - Isolate punchlines as short standalone sentences (`रुक जाओ!`, `कोई नया ऐप नहीं!`, `ज़ीरो मंथली रेंट!`, `बिल्कुल फ़्री!`).
- Only insert inline `[short_pause]` or `[long_pause]` markers if the user explicitly asks for Preview Segments tag placement; keep the default copy-paste transcript clean of raw bracket tags so CloneVoice never reads them aloud.

### 3. Training Loop (When User Uploads Test Audio)

When the user uploads a generated `.mp3` for review:

1. Listen to the full audio and identify exact timestamps (`MM:SS`) for any mispronounced word, swallowed pause, or unnatural break.
2. Output the corrected copy-paste transcript immediately.
3. Log verified fixes in `references/training_log.md` and add newly solved word spellings to `references/hinglish_phonetics_dictionary.md`.

## Gotchas

- **Raw `[short_pause]` text in the initial Script box:** Do not put bracket tags in the main copy-paste transcript unless requested; in CloneVoice, pause tags are added via **Add Expression** on the Preview Segments screen, not typed blindly into the initial box.
- **Blank lines alone do not guarantee pauses:** Always end sentences cleanly with `।`, `?`, or `!` rather than relying on line breaks alone.
- **Mid-sentence pauses create dead air:** Fix emphasis by restructuring the sentence so the key word lands on `!` or `,` rather than breaking a phrase in half.
