---
name: cartoon-explainer-reel
description: >-
  Generates a self-contained 1080x1920 (9:16) 2D Cel-Shaded Indian Vector Cartoon
  explainer video and PNG/WebM studio HTML app with per-business character styles,
  motion presets, top-left creator branding, and CloneVoice-ready Hindi voiceover
  scripts. Use when the user asks to create a cartoon explainer video HTML, mascot
  reel studio, or multi-business animated 9:16 demo.
---

# Cartoon Explainer Reel Generator (`1080×1920` Studio)

Create a **zero-backend, single-file `1080×1920` (9:16)** **2D Cel-Shaded Indian Vector Cartoon** explainer video and PNG/WebM studio HTML application inside `marketing/`.

## Reference Files & Complete Working Example

- **Complete working 5-business reference implementation (100% self-contained):** [notifier-cartoon-reel.html](./examples/notifier-cartoon-reel.html)
- **Character anatomy, SVG recipes, palettes & per-business shop environments:** [character-style-guide.md](./references/character-style-guide.md)
- **Exact 8-scene storyboard, DOM + Canvas 2D dual-renderer, Motion Engine & CloneVoice rules:** [storyboard-and-architecture.md](./references/storyboard-and-architecture.md)

## Exact Step-by-Step Replication Guide

Follow these steps strictly in order when generating a new studio from any project's context:

### Step 1: Extract Product Context (Never Invent Fake Features)
1. Read `context.md`, `README.md`, or existing `marketing/` / `pamphlet/` files to extract:
   - **Brand Name** (`CONFIG.brandName`), **Creator Handle** (`CONFIG.creatorHandle`), **City** (`CONFIG.city`), **Phone** (`CONFIG.contactPhone`), and **CTA Keyword** (`CONFIG.ctaKeyword`).
   - **3–5 Target Business Segments** (`THEMES`): Each segment MUST have distinct colors (`primary`, `bright`, `soft`, `highlight`), a real sample shop name, real sample order/bill/plate ID, real pricing, 4 local shop names (`shops4`), 4 chalkboard rate items (`chalkItems`), and a realistic customer pain quote (`hookQuote`).
   - **Creator Avatar:** If the user provides an avatar image, resize to `160×160` JPEG and embed as `const CREATOR_AVATAR_DATA_URL = "data:image/jpeg;base64,..."` (never use external image URLs).

### Step 2: Build Distinct Per-Business Characters & Shop Backgrounds
Do **NOT** reuse the same character or shop room across segments. Follow [character-style-guide.md](./references/character-style-guide.md):
- Vary **face shape (`headRx`)**, **skin tone**, **hairstyle/headgear** (bun, cap, parted silver hair, bandana, spiky hair + loupe), **glasses** (none, round, rectangular), **facial hair** (bindi, goatee, mustache, full beard), **wardrobe prop** (measuring tape, apron, hanger badge, pocket wrench, pocket screwdriver), **customer design**, AND **shop interior props & counter color** (`tailor` mannequin + wood counter, `car_wash` ceramic tiles + soapy car + blue counter, `laundry` garment rack + teal counter, `garage` hazard stripe + tire + tool pegboard + steel counter, `repair` circuit lines + LED phone cabinet + dark violet desk).

### Step 3: Enforce the 3-Zone `1080×1920` Stage & Top-Left Creator Branding
See [storyboard-and-architecture.md](./references/storyboard-and-architecture.md) for exact pixel coordinates:
- **Zero buttons and ZERO progress bar inside `#stage`** (all controls live in `.controls-pane` outside the 9:16 stage).
- **Top Zone (`0–18%`):** Curved top-left gradient ribbon (`.stage-topleft-bg`), top-left creator pill (`.brand-header` at `top: 26px; left: 36px;` with `64px` `#FBBF24`-ringed circular avatar + handle + subtag), top-right segment badge (`.seg-header-pill` at `top: 34px; right: 36px;`), and scene banner or yellow outlined header at `top: 152px`.
- **Center Focal Zone (`18–72%`):** Hook quote card, 3-stall street view, QR standee, `-4deg` tilted smartphone mockup, desktop dashboard monitor + printer, starry night thought bubble, locked feature teaser card + 4 staggered shop cards, or glowing outro QR + 3 stacked CTA pills.
- **Bottom Zone (`72–100%`):** Character busts + centered `56px` white subtitles with `6px` `#111111` outer stroke (`-webkit-text-stroke: 6px #111111; paint-order: stroke fill; text-shadow: 0 6px 0 #111111;`) and **NO opaque background box**, highlighting the spoken word in `#FFD23F` scaled `1.08`.

### Step 4: Dual-Renderer (DOM + Offscreen `<canvas>`) & Motion Options
- Implement **every** scene identically in DOM (`renderDomAtTime`) and `<canvas id="exportCanvas" width="1080" height="1920">` (`renderFrameToCanvas`).
- **Critical SVG-to-Canvas Rule:** Convert inline SVGs using `data:image/svg+xml;charset=utf-8,${encodeURIComponent(svgMarkup)}` (never `blob:` URLs inside SVG images and never external font/image URLs inside SVGs) so `exportCanvas.toBlob()` and `captureStream()` work cleanly even over `file://`.
- **Critical CSS Animation Anti-Collision Rule:** Never put `transform: translateX(-50%)` or `rotate(-4deg)` on the **same element** as `.anim-spring` (which animates `transform`), or the animation will overwrite centering/tilt. Always use an outer positioning wrapper (`left: 130px; width: 820px;`) and put `.anim-spring` on an inner child.
- Include **Motion Options**: `Snappy Cartoon`, `Dynamic Wipe`, and `Clean Minimal` presets + toggles for `Diagonal Wipe`, `Character Bounce` (`charIdleBob`), and `Camera Zoom`, plus `0.5×–2.0×` speed and `30/60 fps` `.webm` recording with `.mp3/.wav` `AudioContext` muxing.

### Step 5: CloneVoice Hindi Voiceover Script Drawer
- Read and apply the `clonevoice-hindi-voiceover` skill rules for every segment's `cloneVoiceScenes[]`:
  - Write English words phonetically in Devanagari with nuktas (`वॉट्सऐप`, `क्यू आर`, `बटन`, `कस्टमर`, `फ़ोन`, `फ़ोटो`, `फ़्री`, `सिर्फ़`, `ज़ीरो`, `गूगल रिव्यू`, `नाइंटी नाइन रुपए`).
  - **Never** include ellipses (`...`), em-dashes (`—`), or quotes (`"..."`) in CloneVoice scripts; terminate every beat cleanly with `।`, `?`, or `!`.

### Step 6: Mandatory Verification Before Finishing
1. Extract the `<script>` block and run `node --check` (`exit code 0`).
2. Render studio (`1440×900`) and clean 9:16 views (`?biz=...&clean=1&slide=...&pause=1` at `540×960`) across **all business segments** using headless Edge/Chrome and inspect the PNG screenshots to verify zero clipping, zero text overlap, and crisp character/background contrast.
