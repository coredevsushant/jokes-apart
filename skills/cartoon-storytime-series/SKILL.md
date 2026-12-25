---
name: cartoon-storytime-series
description: >-
  Generates self-contained 1080x1920 (9:16) 2D Cel-Shaded Indian Vector Cartoon
  2-part storytime Reels/Shorts studio HTML apps (Part 1: Cliffhanger ending with
  Comment CTA; Part 2: Clever twist reveal with Follow-for-similar-videos CTA),
  complete with CloneVoice-ready Hindi voiceover scripts, exact MP3 pause-sync,
  base64 embedded audio, PNG slides, and 30fps WebM export. Use when the user
  asks to create a Part 1/Part 2 cartoon storytime video, cliffhanger reel,
  neighbor/clever-trick animated story, or follow-for-more storytime HTML.
---

# Cartoon Storytime Series Studio (`Part 1 Cliffhanger` + `Part 2 Reveal`)

Create zero-backend, single-file **`1080×1920` (9:16)** **2D Cel-Shaded Indian Vector Cartoon** storytime videos as a **2-part viral Reels/Shorts series**:
- **Part 1 (`Cliffhanger`):** Hook → Flash-forward teaser → `REWIND` → Escalation → 3 Dilemma Cards → `? सीक्रेट!` → Payoff glimpse → **Comment Cliffhanger End Card** (`कमेंट | ??? | मुझे पता है! | पार्ट टू कब? | आपका जवाब`).
- **Part 2 (`Reveal + Follow CTA`):** 1-line Recap → Mystery re-flash → 3-step Clever Legal/Zero-Touch Twist Reveal → Antagonist karma reaction → Happy Resolution → **Follow End Card** (`ऐसी और कहानियों के लिए फॉलो करो! | लाइक | शेयर | + फॉलो`).

## Companion Skills (Read When Relevant)

- **`clonevoice-hindi-voiceover`** — For generating clean, nukta-accurate, ellipsis-free CloneVoice Hindi TTS voiceover scripts.
- **`cartoon-explainer-reel`** — Reuses `scripts/analyze_audio.py` for exact millisecond speech/silence pause detection on generated `.mp3` / `.wav` voiceovers.

## Reference Files & Helpers

- **Part 1 & Part 2 Beat Sheets + Story Brief Template:** [story-formula.md](./references/story-formula.md)
- **Stage, Palette, Inline SVG Specs, Dual Renderer & Engineering Gotchas:** [svg-and-studio-spec.md](./references/svg-and-studio-spec.md)
- **Audio Embed Helper Script:** [embed_audio.py](./scripts/embed_audio.py) — injects any `.mp3`/`.wav` as base64 into `EMBEDDED_VOICEOVER_NAME` / `EMBEDDED_VOICEOVER_B64` and validates `node --check`.
- **Working Part 1 Reference Template (no audio blob):** [part1-template.html](./examples/part1-template.html)

## Fast End-to-End Workflow

### 1. Define the 6-Field Story Brief
Collect or confirm from the user:
1. `STORY_TITLE` (Hindi title, e.g., `"बालकनी और AC का झगड़ा"`)
2. `PROTAGONIST` (name + shirt color/look, e.g., `"मोहन"`, sky-blue shirt `#3B9AE1`)
3. `ANTAGONIST` (name + look/wardrobe, e.g., `"रामलाल"`, white kurta + maroon vest `#7A1E2C` + mustache + gold chain)
4. `CONFLICT_PROP` (visual problem, e.g., `"AC Outdoor Unit blowing orange heat + dripping water"`)
5. `TWIST_SECRET` (clever zero-touch/legal trick revealed in **Part 2**)
6. `PART_MODE`: `"part1"` (cliffhanger), `"part2"` (reveal + follow CTA), or `"both"`

### 2. Write the CloneVoice-Ready Hindi Voiceover Script(s)
Follow `clonevoice-hindi-voiceover` rules strictly:
- Copy-paste-ready Devanagari block **only** inside the script block (no timestamps, no stage directions, no quotes).
- **Never** use ellipses (`...`), em-dashes (`—`), or raw `[short_pause]` brackets inside the main script.
- Spell English loanwords phonetically in Devanagari with nuktas (`एसी`, `सिर्फ़`, `चीज़`, `तरफ़`, `आख़िर`, `फ़ॉलो`, `कॉलोनी`, `पार्ट टू`).
- Avoid tight hyphenated reduplications that TTS rushes (`बार-बार` → `बार बार` or `हर थोड़ी देर में`).

### 3. Build the HTML Studio (`1080×1920`, Pure HTML/CSS/JS)
- Clone [part1-template.html](./examples/part1-template.html) when possible to save tokens and keep the proven dual DOM + Canvas 2D renderer, playback engine, JSON editor, PNG slide export, and 30fps `MediaRecorder` `.webm` export.
- Swap `STORY_TITLE`, `DEFAULT_SCENES`, custom setting/prop SVGs, character moods (`shocked`, `overheated`, `distressed`, `clever`, `crying`; `defensive`, `angry`, plus `defeated`/`surprised` for Part 2), and the end card (`cliffhanger` for Part 1 vs `follow_cta` for Part 2).
- Never use external image URLs or `<foreignObject>` inside SVGs.

### 4. Sync Exact Audio Pauses & Embed Voiceover (When MP3/WAV Provided)
1. Listen to the voiceover with `read_file` to verify the exact spoken wording and flag any TTS mispronunciations.
2. Run pause detection to get exact millisecond boundaries:
   ```powershell
   python "C:\Users\Admin\.agents\skills\cartoon-explainer-reel\scripts\analyze_audio.py" `
     --audio "path/to/voiceover.mp3" --min-silence 140
   ```
3. Map every phrase verbatim into `DEFAULT_SCENES` (`start` / `end` contiguous with zero gaps). Tuck any `REWIND` flash (`350–450ms`) cleanly inside a natural breath pause with empty `subtitle: ""` so the subtitle box auto-hides.
4. Embed the MP3/WAV directly into the HTML so playback & `.webm` muxing work out of the box on `file://`:
   ```powershell
   python "C:\Users\Admin\.agents\skills\cartoon-storytime-series\scripts\embed_audio.py" `
     --html "path/to/index.html" `
     --audio "path/to/voiceover.mp3"
   ```

### 5. Mandatory Verification Before Finishing
- Confirm `node --check` passes (`exit code 0`) on the extracted `<script>`.
- Verify every inline SVG builder returns balanced `<svg>...</svg>` with zero `undefined` or `NaN`.
- Verify `DEFAULT_SCENES` timestamps are contiguous from `0ms` to `durationMs` (+ optional `400–600ms` end-card hold).
- Verify all required on-screen badges, Part 1 cliffhanger card OR Part 2 follow-for-more card, and zero external image URLs.

## Hard Rules / Anti-Gotchas
1. **Part 1 NEVER reveals the secret** — cut straight from the result (`फिर बंद! / टक!`, `भागो!`) to `आख़िर ... क्या किया?` + Comment End Card.
2. **Part 2 ALWAYS ends with a Follow CTA** — show a clean animated Follow End Card (`ऐसी और कहानियों के लिए फ़ॉलो करो!` + `लाइक`, `शेयर`, `+ फ़ॉलो` chips) and speak the follow line at the end.
3. **Foreground railings layer OVER characters** so characters stand naturally inside balconies, and keep hanging plants clear of character faces.
4. **No `translateX(-50%)` on `.spring-in` elements** — position outer wrappers with explicit `left` + `width` and animate the inner child.
5. **Subtitle safe zone:** Bottom 18% (`bottom: 66px`), dark rounded box `rgba(15, 18, 22, 0.85)`, `border-radius: 20px`, `46px` white bold text with `#FFD23F` word-by-word highlight. Auto-hide when `subtitle` is empty.
