---
name: reel-html-generator
description: >-
  Generates a self-contained 1080x1920 (9:16) vertical video demo, slide deck,
  and offscreen-canvas PNG/WebM studio HTML app in a project's marketing/
  folder. Use when the user asks to create a reel HTML, video demo studio,
  9:16 product demo, or invokes /reel-html-generator.
---

# Reel HTML Generator (`1080×1920` Studio)

Create a zero-backend, single-file `1080×1920` (9:16) vertical video demo and slide studio HTML application inside `marketing/`.

## References & Examples

- **Design tokens, 5 business palettes, and layout specs:** [style-guide.md](./references/style-guide.md)
- **Full working Hindi multi-business reference implementation:** [notifier-reel-demo.html](./examples/notifier-reel-demo.html)

## Generation Procedure

1. **Read Project Context:**
   - Read the project's context/README and any existing `pamphlet/` or `marketing/` assets to extract real brand name, product workflow, target segments, pricing packs, and contact CTA.
   - Confirm target language (e.g., Hindi `hi`, Marathi `mr`, or English `en`) and font stack (`Plus Jakarta Sans` + `Noto Sans Devanagari` + `Nirmala UI` for Devanagari/English).

2. **Build the Dual-Renderer Architecture (DOM + Offscreen Canvas):**
   - **Logical Stage (`#stage`):** Fixed `1080×1920` logical canvas auto-scaled via `transform: scale(...)` to fit `.preview-pane`, plus `?clean=1` borderless full-viewport mode.
   - **Synced Offscreen Export Canvas (`<canvas id="exportCanvas" width="1080" height="1920">`):** Mirror every slide layout, SVG icon (`svgToDataUrl` cached as `HTMLImageElement`), tiled 6% watermark, diagonal 0.7s section wipe, and bottom safe-zone karaoke subtitle pill so PNG and `.webm` exports match the live DOM preview.
   - **Studio Sidebar (`420px` `.controls-pane`):** Include business theme switcher (if multi-segment), playback + scrubber + speed (`0.5×–2.0×`) + browser TTS preview, 1080×1920 PNG export (current & all slides), `.mp3`/`.wav` audio upload + `Sync Slides to Audio` + `MediaRecorder` `.webm` video export, Quick Edit customizer, TTS Script drawer, and Live JSON Editor drawer.

3. **Apply Distinct Color Themes & Slide Pacing:**
   - Give each business segment a clearly separated palette (never reuse near-identical dark blues/slates across segments—e.g. Burnt Orange for Garage vs. Electric Violet for Repair). See [style-guide.md](./references/style-guide.md).
   - Structure 6–9 slides (~30–37s total): `hook` → `problem` → `step` cards / live chat walkthrough (`wa_step2`, `wa_step3`) → interactive `pricing` → `cta`.

4. **Verify Before Finishing:**
   - Extract the `<script>` block and run `node --check` to confirm zero JavaScript syntax errors.
   - Render studio (`1440×900`) and clean 9:16 (`540×960` with `?clean=1&slide=...&pause=1`) views in headless Chrome/Edge and inspect screenshots to confirm no text clipping, overlap, or theme contrast issues.
