# Master HTML Video & Image Generator Prompt Template

Use this skeleton when generating a single copy-pasteable prompt from any analyzed video. Replace every `[PLACEHOLDER]` with exact measurements extracted during the 10-Point Visual Audit.

```text
You are an expert Frontend Motion-Graphics Developer and SVG Illustrator.
Create ONE complete, self-contained HTML file (`index.html`, pure HTML + CSS + vanilla JavaScript - no React, no build tools, no external image URLs) that builds a [ASPECT_RATIO, e.g., 9:16 vertical] animated explainer video AND downloadable PNG slide generator matching the exact style below.

CRITICAL RULE FOR COMPLETION:
Do NOT skip code, do NOT write `// ... add remaining scenes`, and do NOT use placeholder boxes. Write 100% of the inline SVGs, CSS animations, all [N] scenes, and the PNG/Video export code in full.

==================================================
=== YOUR CONTENT (EDIT ONLY THESE FIELDS) ===
==================================================
1. BRAND_NAME: "[YOUR BRAND]"
2. WEBSITE_HANDLE: "[YOUR WEBSITE OR @HANDLE]"
3. LANGUAGE_SCRIPT: "[e.g., Hinglish / Hindi Devanagari / English]"
4. TOPIC_HEADLINE: "[YOUR MAIN TOPIC OR HOOK]"
5. KEY_OFFER_OR_PRICE: "[e.g., ₹12,000-₹18,000]"
6. CTA_KEYWORD: "[e.g., LINK or QR]"

==================================================
=== 1. CANVAS, SAFE ZONES & TYPOGRAPHY ===
==================================================
- Stage Resolution: Exact [WIDTH]x[HEIGHT] logical space (default 1080x1920 for 9:16), CSS-scaled proportionally to fit the browser viewport. Keep all controls OUTSIDE the stage.
- Google Fonts: Load [FONT_FAMILIES] with fallback `sans-serif`.
- Vertical Layout Zones:
  - TOP ZONE (0% to [X]%): [Persistent brand header pill / progress bar spec + scene title badge].
  - CENTER FOCAL ZONE ([X]% to [Y]%): [Main UI mockup / cards / illustrations].
  - BOTTOM ZONE ([Y]% to 100%): [Characters if any + subtitle placement in bottom 16%-22% safe zone].
- Subtitle Style: [Exact pill box OR borderless stroked text, font size, stroke width, active-word highlight hex].
- Progress Bar: [Exact top bar height & hex, or NONE].

==================================================
=== 2. EXACT COLOR PALETTE & ART STYLE ===
==================================================
Art Style: [Exact style description, outline stroke hex and px width, card radius, shadow spec].
Exact Hex Codes:
- Background: [HEX_1 to HEX_2 + watermark/blur/pattern details]
- Primary Accent: [HEX]
- Secondary Accent: [HEX]
- Card Surface: [HEX]
- Primary Text: [HEX]
- Muted Subtext: [HEX]
- Highlight / Warning / Success: [HEX LIST]

==================================================
=== 3. REUSABLE INLINE SVG COMPONENTS ===
==================================================
Write clean JS functions returning inline SVG strings (zero external image URLs so Canvas export never taints):
- Characters / Avatars: [Exact character functions, skin/hair/clothing hexes, expression parameters, or "None - flat vector icons only"].
- Backgrounds: [Exact background SVG function(s) with optional blur parameter].
- Core Props & UI Mockups: [Exact SVG/HTML component specs: smartphone mockup, dashboard, notification cards, standee, icons].

==================================================
=== 4. EXACT [N]-SCENE STORYBOARD & TIMINGS ===
==================================================
Store all [N] scenes in a `SCENES` JS array (total ~[TOTAL_SECONDS]s, [2.5s-4.5s] per scene):
- SCENE 1 (0.0s-[T1]s) - [Scene Name]:
  - Background: [Exact background state]
  - Top Callout: [Exact badge/headline]
  - Center Focal Visual: [Exact cards/icons/UI]
  - Bottom / Character: [Exact character pose or empty]
  - Animation: [Exact entrance/stagger/transition]
  - Subtitle: "[Exact sample line matching language]"
[Repeat cleanly for Scenes 2 through N, ending with the CTA Outro scene]

==================================================
=== 5. STUDIO CONTROLS & EXPORT ENGINE (OUTSIDE STAGE) ===
==================================================
Add a sleek dark control panel outside the stage with:
1. Playback: `Play / Pause`, `Restart`, `Prev / Next Scene`, scene jump pills, and live timecode.
2. Image Export ([WIDTH]x[HEIGHT] PNG): `Download Current Scene (PNG)` and `Download All Scenes (PNGs)` via offscreen Canvas rendering.
3. Video Export (`.webm`): `Record Full Video (.webm)` resetting to Scene 1, capturing 30fps via `canvas.captureStream(30)` + `MediaRecorder`, and downloading on completion.
4. Audio Muxing: `Upload Voiceover (.mp3/.wav)` input mixed into the MediaRecorder stream via `AudioContext.createMediaStreamDestination()`.
5. Live Script Editor: Collapsible JSON textarea bound to `SCENES` with an `Apply Changes` button.

Output ONLY the complete, working `index.html` code.
```
