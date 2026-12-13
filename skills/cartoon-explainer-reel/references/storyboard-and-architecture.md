# Storyboard, Dual-Renderer & Export Architecture

## 1. Exact `1080×1920` Vertical Layout & Safe Zones
- **Stage Container (`#stage`):** `width: 1080px; height: 1920px; transform-origin: top left;` auto-scaled to fit `.preview-pane`. `?clean=1` hides `.controls-pane` and `.preview-meta`.
- **No UI Chrome Inside Frame:** Keep all playback/export buttons outside `#stage` and render **no progress bar** inside the video frame.
- **Top Zone (`0% – 18%` / `0–345px`):**
  - `.stage-topleft-bg`: Curved gradient corner ribbon (`680×240`).
  - `.brand-header` (`top: 26px; left: 36px;`): Dark-to-primary gradient pill with `64px` `#FBBF24`-ringed circular avatar (`CREATOR_AVATAR_DATA_URL`), `28px` white handle (`@coredevsushant`), and `18px` subtag (`Brand • City`).
  - `.seg-header-pill` (`top: 34px; right: 36px;`): Frosted white pill with segment icon + label.
  - `.scene-header-wrap` (`top: 152px;`): Scene banner pill (`top-banner-pill`), yellow display header (`72px`, `#FFD23F` with `7px` `#1C1410` stroke), or dual callout (`bannerText` + red `badgeText`).
- **Center Focal Zone (`18% – 72%` / `345–1382px`):** Main UI card, street stalls, QR standee, tilted `-4deg` smartphone, monitor + printer, thought bubble, locked teaser + 4 cards, or outro QR + 3 CTA pills.
- **Bottom Zone (`72% – 100%` / `1382–1920px`):**
  - Character busts positioned at `bottom: 190px–210px`.
  - `.subtitle-container` (`bottom: 150px; left: 54px; right: 54px;`): **NO opaque box**. White `56px` bold text with `6px` `#111111` outer stroke (`-webkit-text-stroke: 6px #111111; paint-order: stroke fill; text-shadow: 0 6px 0 #111111;`). Active spoken word turns `#FFD23F` and scales `1.08`.

## 2. Exact 8-Scene Storyboard Contract (~26.5s)

| # | Key | Duration | Top Header | Center Focal Zone | Bottom Character |
| :---: | :--- | :---: | :--- | :--- | :--- |
| 1 | `hook` | `3000ms` | Pill (`hookBanner`) | Blurred shop + white pain quote card | `svgShopkeeper("worried")` center |
| 2 | `multi_shop` | `3000ms` | Left Yellow (`QR #1→#4`) | Sky blue + clouds + 3 striped shop stalls w/ mini QR standees | `svgPresenter("holdingQR")` left |
| 3 | `customer_enter` | `3000ms` | Pill (`1st टाइम सिर्फ QR स्कैन`) | Sharp shop + `svgQRStandee()` on counter | `svgCustomer("entering")` right |
| 4 | `mobile_flow` | `3500ms` | 3 staggered green pills | Blurred shop + `-4deg` tilted phone (shop header, order card, language pills, price, green CTA) | `svgCustomer("happy")` right |
| 5 | `desktop_dashboard` | `3500ms` | Dual callout (banner + red `❌` pill) | Sharp shop + desktop monitor (`Completed` w/ pulsing click ring) + `svgPrinter(false)` | `svgShopkeeper("relaxed")` left |
| 6 | `future_vision` | `3500ms` | Left Yellow (`पर सोचो...`) | Starry navy night sky (`#141824`) + thought bubble (mini phone → orange arrow → `svgPrinter(true)`) | `svgShopkeeper("thinking")` right |
| 7 | `teaser_lock` | `3500ms` | Center Yellow (`अगला धमाका 💥`) | Night sky w/ gold rays + locked `#FFD23F` card w/ crossed chains & padlock + tilted stamp + 4 staggered shop cards (`✓`) | None |
| 8 | `outro_cta` | `3500ms` | Center Yellow (`FREE डेमो चाहिए?`) | Blurred shop + white sunburst + glowing `svgQRStandee()` + 3 stacked pills (`CTA`, `DM`, `Handle`) | `svgPresenter("waving")` left + `svgShopkeeper("relaxed")` right |

## 3. Critical Engineering Gotchas (Read Before Coding)

1. **CSS Transform Collision:**
   - NEVER put `transform: translateX(-50%)` or `transform: rotate(-4deg)` on the same DOM element that has `.anim-spring` (`@keyframes springPop`), because `springPop` animates `transform: scale(...)` and will override `translateX(-50%)`, pushing centered cards off-screen to the right.
   - **Solution:** Position an outer wrapper with explicit `left: <px>; width: <px>;` (e.g. `(1080 - width) / 2`) and place `.anim-spring` on the inner element.
2. **Canvas Tainting Prevention on `file://`:**
   - NEVER use `<foreignObject>` with external stylesheets or `blob:` URLs inside SVG `<image>` tags when drawing to `#exportCanvas`.
   - Convert every inline SVG string to an `HTMLImageElement` via:
     ```js
     img.src = `data:image/svg+xml;charset=utf-8,${encodeURIComponent(svgMarkup)}`;
     ```
   - Cache preloaded `HTMLImageElement` objects per `bizId` in a `Map` before rendering PNGs or recording `.webm`.
3. **Motion Engine Sync:**
   - Mirror `MOTION_STATE` (`preset`, `enableWipe`, `enableCharBob`, `enableCameraZoom`, `speed`) identically in `renderDomAtTime(ms)` and `renderFrameToCanvas(ctx, ms)`.
   - Diagonal wipe (`WIPE_MS = 620`) uses `clipBandPolygon(s0, s1, 1080, 1920)` in both CSS `clip-path: polygon(...)` and Canvas `ctx.clip()`.
4. **Audio Muxing in `.webm`:**
   - Combine `exportCanvas.captureStream(fps)` with `audioCtx.createMediaElementSource(audioEl)` -> `audioCtx.createMediaStreamDestination()` into `new MediaStream([...videoTracks, ...audioTracks])` passed to `MediaRecorder`.
5. **CloneVoice Hindi Voiceover Formatting:**
   - Include a dedicated drawer generating copy-paste Devanagari lines with nuktas (`वॉट्सऐप`, `फ़ोन`, `फ़ोटो`, `फ़्री`, `सिर्फ़`, `ज़ीरो`, `गूगल रिव्यू`), zero `...`, zero `—`, zero quotes, and punchy `।` / `?` / `!` endings.
