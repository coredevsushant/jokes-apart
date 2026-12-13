# Worked Example 2: 2D Indian Cartoon + UI Mockup Explainer Reel

## Reference Profile
- **Style Archetype**: 9:16 2D cel-shaded cartoon illustration with thick dark-brown/black outlines (`5px` `#1C1410`) paired with crisp flat smartphone and desktop UI mockups (modeled on local-business storytelling Reels).
- **Canvas**: 1080x1920 vertical (9:16).
- **Palette**:
  - Shop & Brand Warmth: Vibrant orange `#F26522`, warm wood brown `#D98245`, cream wall `#E8DFD1`.
  - High-Contrast Teaser Scenes: Deep navy `#141824` with muted gold radial sunburst rays (`rgba(255, 210, 63, 0.12)`) and white star dots.
  - Accents: Highlight yellow/gold `#FFD23F`, success teal/sage green `#3B9A6E`, alert red-orange `#D94E34`, sky blue `#C8DAE8`, purple `#8E44AD`.
- **Persistent Chrome**: Top-center white rounded brand pill (`border-radius: 999px`) with mini storefront/QR SVG icon + brand name. No progress bar inside the frame.
- **Subtitles**: Borderless bold `56px` Devanagari/Hindi white text with thick `6px` black stroke (`-webkit-text-stroke: 6px #111111; paint-order: stroke fill;`) and bright yellow `#FFD23F` active-word highlight in the bottom safe zone.
- **Recurring Characters (Reusable Inline SVG Busts)**:
  1. Shopkeeper: Short black hair, full beard, orange collared shirt (`#F26522`), expressions (`worried`, `relaxed`, `thinking`).
  2. Presenter/Founder: Smiling man with round glasses, blue collared shirt (`#2E86DE`), poses (`holdingQR`, `waving`).
  3. Customer: Young clean-shaven man, teal/cyan collared shirt (`#17A2B8`), expressions (`entering`, `happy`).
- **8-Scene Storyboard**:
  1. Hook (0.0s-3.0s): Blurred shop background, orange top banner, worried shopkeeper peeking over wooden counter.
  2. Multi-Shop Street View (3.0s-6.0s): Sky blue outdoor street with 3 striped-awning stalls (`QR #1` to `#4` counter) and presenter holding QR card.
  3. Customer Enters Shop (6.0s-9.0s): Unblurred shop interior with `रेट लिस्ट` chalkboard, counter QR standee, and customer sliding in.
  4. Mobile Upload Flow (9.0s-12.5s): Blurred shop, 3 sequential green checkmark pills (`Scan`, `Upload`, `Price`), tilted smartphone mockup (`-4deg`) with file/copies/price/Send UI, happy customer at bottom-right.
  5. Desktop Dashboard (12.5s-16.0s): Unblurred counter with desktop monitor showing live incoming order + black desktop printer, `No Number Save` red-cross pill, relaxed shopkeeper.
  6. Future Vision Thought Bubble (16.0s-19.5s): Dark starry navy sky, thinking shopkeeper at bottom-right, large white thought cloud showing `Phone Pay -> Sparkling Auto-Printer`.
  7. Next Big Feature Teaser (19.5s-23.0s): Dark navy with rotating gold sunburst rays, chained card with shiny gold padlock, tilted stamp badge, and 4 color-coded shop QR cards popping in sequentially with green checkmarks.
  8. Call to Action Outro (23.0s-26.5s): Blurred shop with white radial rays behind central QR standee, pulsing orange `Comment "QR"` pill, white DM pill, dark website handle pill, presenter waving + shopkeeper smiling side-by-side.

## Why This Level of Detail Works Even on GPT-3.5 / ChatGPT 3
- Every character is defined as a deterministic inline SVG function with explicit skin/shirt/expression rules rather than vague art direction.
- Every scene specifies exact start/end timestamps, background blur state, top/center/bottom elements, and exact subtitle strings.
- Canvas PNG and `.webm` MediaRecorder exports rely strictly on inline SVGs and CSS gradients so the generated HTML works offline on first open.
