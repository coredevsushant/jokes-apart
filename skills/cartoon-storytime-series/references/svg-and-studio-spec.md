# Stage, SVG & Dual-Renderer Specification

## 1. Logical Stage & Palette
- **Logical Stage:** `1080×1920` (9:16), CSS-scaled via `transform: scale(...)` inside `.stage-viewport`. All studio controls live **outside** `#stage`.
- **Fonts:** Google Fonts `Baloo 2` (700/800) + `Noto Sans Devanagari` (700/800), fallback `sans-serif`.
- **Vector Ink Style:** Thick dark outlines (`stroke: #1C1410; stroke-width: 5px–8px; stroke-linecap: round; stroke-linejoin: round;`) + 2-tone flat cel shading.
- **Core Palette:**
  - Terracotta left building `#C86D4A` (shade `#A35032`, rim `#DC8460`)
  - Teal-grey right building `#5B7B84` (shade `#405A62`, rim `#7698A2`)
  - Sky `#CFE4F2`
  - Heat tint `rgba(255, 87, 34, 0.35)`
  - Anger tint `rgba(229, 57, 53, 0.32)`
  - Highlight yellow `#FFD23F`
  - Danger red `#E53935`
  - Protagonist shirt `#3B9AE1` (default) / Antagonist vest `#7A1E2C` (default)
- **Subtitle Safe Zone:** Fixed in bottom 18% (`bottom: 66px; left: 64px; right: 64px;`), rounded translucent box (`rgba(15, 18, 22, 0.85)`, `border-radius: 20px`), bold `46px` white text, word-by-word `#FFD23F` highlight + `scale(1.07)`. Auto-hide box when `scene.subtitle` is blank (`""`).

## 2. Reusable Inline SVG Builder Functions
All functions return pure inline `<svg xmlns="http://www.w3.org/2000/svg" ...>` strings with **zero external URLs** and **zero `<foreignObject>`**:
- `svgAlley()` (`1080×1920`) — main two-building perspective setting.
- `svgLeftBalconyFront()` (`1080×1920`) — foreground railing + plants layered **in front of** protagonist busts on wide shots.
- `svgProtagonist(mood)` (`420×490`) — `"shocked"`, `"overheated"`, `"distressed"`, `"clever"`, `"crying"` (add `"relaxed"` for Part 2 resolution).
- `svgAntagonist(mood)` (`440×500`) — `"defensive"`, `"angry"` (with raised finger; add `"panicked"` or `"defeated"` for Part 2 karma).
- `svgHeatAC({ includeDynamic })` (`1080×1920`) — pass `includeDynamic: false` for Canvas 2D so rotating fan blades & wavy orange heat ribbons animate smoothly at 30fps!
- `svgDilemmaCard(type, label)` (`640×620`) — `"hammer-ac"`, `"scissors-wire"`, `"hand-wall"` + bold circular red `X` badge + Devanagari label.
- `svgSecretCard()` (`680×600`) — dark navy glowing `? सीक्रेट!` card.
- `svgWaterDripsDom()`, `svgAcOffOverlayDom()`, `svgThermometer(progress)`, `svgComicBurst()`, `svgPoliceSirenIcon()`.
- **Part 2 Extras:** Add `svgTwistDiagram(step)` for the animated cause-effect reveal and `svgFollowEndCard()` (`फ़ॉलो करो! | लाइक | शेयर | + फ़ॉलो`).

## 3. Dual-Renderer Fidelity (DOM + Offscreen Canvas 2D)
- **Live preview:** Real HTML/SVG DOM with CSS zoom-in (`.camera-rig`), `.spring-in`, `.bob-soft`, `.shake-angry`, and animated SVG waves/drips/smoke.
- **PNG & `.webm` export:** Pre-bake static SVG strings into offscreen `<canvas>` bitmaps via `data:image/svg+xml;charset=utf-8,${encodeURIComponent(svg)}` cached in `bitmapCache` (`Map`). Draw dynamic layers (AC fan rotation, sine-wave heat ribbons, falling blue water drops, rising thermometer mercury, smoke puffs, spring pops, tints, end cards, rounded subtitle box) live per frame at `1080×1920` / `30fps`.
- **Audio muxing:** Decode uploaded or base64-embedded MP3/WAV via Web Audio `AudioContext.decodeAudioData()` into `state.audioBuffer`. Drive live playback time off `audioStartOffset + (now - audioStartWall)` so visuals never drift from voiceover. During `.webm` recording, connect `AudioBufferSourceNode` to `audioCtx.createMediaStreamDestination()` and merge video+audio tracks into `new MediaRecorder(stream, options)`.

## 4. Studio Controls Checklist (Outside Stage)
- `Play / Pause`, `Restart`, `Prev / Next`, timeline scrubber, clickable scene pills (`1–N` in a compact grid), live timer (`00.0s / XX.Xs`).
- `Upload Voiceover (.mp3 / .wav)` + filename/duration readout + `Remove` button.
- `Current PNG`, `All N PNGs`, `Record Full Video (.webm)` (30fps) with progress bar + status line.
- Collapsible `Live SCENES JSON Editor` with `Apply` and `Defaults`.

## 5. Known Gotchas
- **CSS transform clash:** Never apply `translateX(-50%)` on the same element as `.spring-in`; position an outer wrapper via explicit `left` + `width`.
- **SVG clipping on Canvas bake:** Keep hair steam, raised hands, and sparkles strictly inside each SVG's `viewBox`.
- **Layer occlusion:** Keep hanging plants shifted sideways away from character heads; place full-frame `heat`/`anger` tints *under* foreground badges (`पुलिस केस`, `तंदूर!`, thermometer) so callouts stay razor-sharp.
- **Audio auto-load on `file://`:** Embedding base64 MP3 keeps the file 100% self-contained with zero CORS issues; call `ensureEmbeddedAudioLoaded()` lazily on first click if `AudioContext` starts suspended.
