---
name: cartoon-explainer-reel
description: >-
  Generates a self-contained 1080x1920 (9:16) 2D Cel-Shaded Indian Vector Cartoon
  explainer video and PNG/MP4 studio HTML app with per-business character styles,
  motion presets, top-left creator branding, audio pause-sync, and CloneVoice-ready
  Hindi voiceover scripts. Use when the user asks to create a cartoon explainer
  video HTML, mascot reel studio, or multi-business animated 9:16 demo.
---

# Cartoon Explainer Reel Generator (`1080×1920` Studio)

Create a **zero-backend, single-file `1080×1920` (9:16)** **2D Cel-Shaded Indian Vector Cartoon** explainer video and **PNG / MP4 (`H.264 + AAC`)** studio HTML application inside `marketing/`.

## Token-Saving Rule (Code-First, Minimal-LLM)

**DO NOT regenerate the ~2,900-line HTML file from scratch using LLM output tokens.**
1. Use the bundled deterministic Python scripts in `scripts/` whenever customizing branding, segments, scripts, avatars, or audio timings:
   - [build_reel.py](./scripts/build_reel.py) — clones [notifier-cartoon-reel.html](./examples/notifier-cartoon-reel.html), embeds a base64 `--avatar`, swaps `CONFIG` / `THEMES` from a small JSON file, and runs `node --check`.
   - [analyze_audio.py](./scripts/analyze_audio.py) — decodes any `.mp3`/`.wav` locally via headless `OfflineAudioContext` and outputs exact `durationMs`, `speechStartMs`, and `speechEndMs` pause windows with **zero LLM audio/token usage**.
2. **Only** edit the HTML/SVG code directly with the LLM when:
   - Adding a brand-new SVG character anatomy/shop prop not yet in `scripts/build_reel.py`, or
   - Visual verification shows a layout/clipping issue that code parameterization alone cannot fix.

## Reference Files & Complete Working Example

- **Complete working 5-business reference implementation:** [notifier-cartoon-reel.html](./examples/notifier-cartoon-reel.html)
- **Deterministic HTML builder script:** [build_reel.py](./scripts/build_reel.py)
- **Deterministic MP3 pause/timing analyzer:** [analyze_audio.py](./scripts/analyze_audio.py)
- **Optional offline zero-shot voice cloner starter:** [clone_voice.py](./scripts/clone_voice.py)
- **Character anatomy, SVG recipes, palettes & per-business shop environments:** [character-style-guide.md](./references/character-style-guide.md)
- **Exact 8-scene storyboard, DOM + Canvas 2D dual-renderer, Motion Engine, MP4 Duration Fix & CloneVoice rules:** [storyboard-and-architecture.md](./references/storyboard-and-architecture.md)

## Content, Privacy & Grooming Rules

1. **QR Scan Accuracy (Every New Order vs One-Time):**
   - If customers must scan per order (e.g., tailor, laundry, repair, or multi-shop bot demos), NEVER use `"पहली बार"` / `"1st बार"` / `"1 बार QR"`.
   - Use `"नए ऑर्डर पे बस QR स्कैन"`, `"नया ऑर्डर • QR चेक-इन"`, `"स्कैन ✓"`, and `"✓ हर ऑर्डर पे QR"`.
2. **Creator Contact Privacy:**
   - Default `CONFIG.contactPhone` to `""` so personal phone numbers never leak into Outro CTA pills (`handleText` falls back to `@handle` cleanly when `contactPhone` is blank). Only populate a phone number if the user explicitly asks for it.
3. **Zero-Pricing / Shared Bot Boards:**
   - Do **not** include `रेट लिस्ट` or `₹` customer pricing if the product is a status/notification bot. Wall chalkboards should show the 4-step workflow instead.
4. **Character Style & Grooming:**
   - Tailor and Garage shopkeepers in the reference template are **male, clean-shaven** busts (`tailor`: neat parted hair + magenta shirt + yellow tape; `garage`: square jaw + red headband + pocket wrench). Customize per-business characters in `svgShopkeeper` / `svgCustomer` as needed.

## Voiceover Cloning Options (Hindi)
- **Best polish:** Copy lines from the studio's **Hindi Voiceover Script (CloneVoice Ready)** drawer and generate `.mp3` on CloneVoice (`app.clonevoice.ai`), then attach per business (`audioByBiz`) or embed via `build_reel.py --audio ... --audio-biz ...`.
- **Offline open-source cloning with Python code:** Run [clone_voice.py](./scripts/clone_voice.py) inside a dedicated Python `3.11`/`3.12` `uv` environment with `ai4bharat/IndicF5` or `coqui-tts` (`XTTS-v2`) using an existing reference voice clip + new script.

## Studio Editing & Export Features
- **Per-Page Caption & Title Editor:** Clicking any scene pill or scrubbing updates `#pageHeaderInput` and `#pageSubtitleInput` in Panel 2 (`↺ Reset Page` restores that scene's defaults without touching audio timings).
- **Pre-Baked Bitmap Export Pipeline:** `svgToImage()` pre-rasterizes inline SVGs (including `<feGaussianBlur>`) onto offscreen `<canvas>` elements once, `stepFrame` avoids per-frame DOM reflows, `AudioContext` unlocks synchronously on click, and `setInterval` + `rAF` + audio-stall fallback prevent mid-export freezes.
- **System / Browser Requirements:** Desktop **Chrome or Edge (`126+`)** (supports `MediaRecorder` H.264+AAC `.mp4`; Safari/Firefox fall back to `.webm`), keep the browser tab active/visible while recording, standard dual-core+ CPU with `4 GB+` RAM (works smoothly at `30 fps` / `3.5 Mbps`), and internet access only for Google Fonts (`Baloo 2` + `Noto Sans Devanagari`).

## Fast Code-First Workflow (New Brand or Shop Type)

1. **Extract Context (`CONFIG` + `THEMES` JSON):**
   - Read `context.md` / `README.md` for `brandName`, `creatorHandle`, `city`, `contactPhone`, `ctaKeyword`, and 3–5 segments (`THEMES`: colors, `sampleShop`, `sampleOrder`, `boardLines`, `hookQuote`, `cloneVoiceScenes`).
   - Do **not** include service pricing or unbuilt features if the product is a shared bot or newly launched.
2. **Build HTML via Script (`0` HTML output tokens):**
   ```powershell
   python .agents/skills/cartoon-explainer-reel/scripts/build_reel.py `
     --config path/to/config.json `
     --avatar path/to/headshot.jpg `
     --out marketing/index.html `
     --verify
   ```
3. **Sync Voiceover Pauses via Script (`0` LLM tokens):**
   ```powershell
   python .agents/skills/cartoon-explainer-reel/scripts/analyze_audio.py `
     --audio path/to/voiceover.mp3 `
     --scenes 7
   ```
   Or use the built-in **`⇄ Sync Scenes to Audio (Pause-Aware)`** button inside the Studio HTML.
4. **Custom SVG Characters / Layouts (Only If Needed):**
   - Follow [character-style-guide.md](./references/character-style-guide.md) (`#1C1410` `5px–6px` ink outlines, 2-tone cel shading, clean-shaven or distinct facial hair/glasses/wardrobe prop per segment) and [storyboard-and-architecture.md](./references/storyboard-and-architecture.md) (no `translateX(-50%)` on `.anim-spring` elements, `data:image/svg+xml` for Canvas 2D).
5. **Verify Before Finishing:**
   - Confirm `node --check` passes (`exit code 0`).
   - Render studio (`1440×900`) and clean 9:16 views (`?biz=...&clean=1&slide=...&pause=1` at `540×960`) in headless Edge/Chrome and inspect screenshots.
