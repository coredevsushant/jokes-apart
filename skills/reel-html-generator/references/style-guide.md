# Reel Studio Style & Color Guide (`1080×1920`)

Reference specifications extracted from `notifier-reel-demo.html` and `xerox_whatsapp_demo/marketing/index.html`.

## 1. Distinct Business Color Palettes

Each segment uses a light tinted `1080×1920` stage gradient (`stageTop` → `stageBot`) paired with crisp `#FFFFFF` `.ui-card` cards, a matching dark studio shell (`studioBg`, `studioPanel`, `studioPanel2`), and a bright `highlight` color for active karaoke subtitle words.

| Segment | Theme | `primary` | `bright` | `soft` | `highlight` | `stageTop → stageBot` | `studioBg` |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `tailor` | Royal Plum | `#9D174D` | `#DB2777` | `#FCE7F3` | `#F9A8D4` | `#FFF5F9 → #FCE7F3` | `#160910` |
| `car_wash` | Ocean Blue | `#0369A1` | `#0284C7` | `#E0F2FE` | `#7DD3FC` | `#F2FAFF → #E0F2FE` | `#08131B` |
| `laundry` | Deep Teal | `#0F766E` | `#0D9488` | `#CCFBF1` | `#5EEAD4` | `#F2FCFA → #DCFCE7` | `#0A1513` |
| `garage` | Burnt Orange | `#C2410C` | `#EA580C` | `#FFEDD5` | `#FDBA74` | `#FFF8F1 → #FFEDD5` | `#1A0E07` |
| `repair` | Electric Violet | `#6D28D9` | `#7C3AED` | `#EDE9FE` | `#C4B5FD` | `#F7F5FF → #EDE9FE` | `#110B1E` |

> Keep `garage` warm (**Burnt Orange**) and `repair` cool (**Electric Violet**) so adjacent workshop segments remain visually unmistakable.

## 2. Logical `1080×1920` Stage Geometry

- **Stage Size:** `width: 1080px; height: 1920px; transform-origin: top left;`
- **Top Progress Bar:** `height: 7px`, full width, filled with `--theme-primary`.
- **Top-Left Stylish Background Accent (`.stage-topleft-bg`):** Curved gradient corner ribbon (`680×240`) with `--theme-primary` / `--theme-bright` glow and subtle geometric border arc on every slide (mirrored on Canvas 2D).
- **Top-Left Creator Pill (`.brand-header`):** Anchored at `top: 26px; left: 38px;` on all slides — dark-to-theme gradient pill with `62px` circular creator headshot (`#FBBF24` ring, embedded base64 JPEG), `@coredevsushant` (`27px` white), and brand/city sub-label (`18px` `--theme-highlight`).
- **Top-Right Segment Pill (`.seg-header-pill`):** Anchored at `top: 34px; right: 38px;` — frosted white pill showing `${icon} ${label}` in `--theme-primary`.
- **Slide Content Safe Area (`.slide-layer`):** `inset: 122px 68px 420px 68px` (leaves room for header at top and subtitle pill + Reels/Shorts UI safe zone at bottom).
- **Bottom Subtitle Zone (`.subtitle-zone`):** `left: 60px; right: 60px; bottom: 295px;`
  - Dark pill `#1A1F1C`, `padding: 24px 38px`, `border-radius: 26px`, `font-size: 35px`.
  - Word-by-word karaoke highlighting across `86%` of the slide duration (`spoken` = `#F1F5F9`, `active` = `--theme-highlight` scaled `1.06`).
- **Watermark:** Subtle `6%` opacity tiled `260×260` SVG line pattern colored with `--theme-primary`.

## 3. Slide Archetypes & Animations

1. **`hook`:** Theme pill badge + 2-line `84px` headline (first line in `--theme-primary`) + `34px` subtext + soft radial halo + 3 white SVG icon cards (center card elevated `-30px`, `scale(1.08)`).
2. **`problem`:** Red `#B91C1C` pill badge + `62px` heading + 2 stacked `.problem-card` cards with tinted `134×134` icon boxes (`red` / `amber`) and status tag pills.
3. **`step`:** Theme pill badge + 3-segment progress bar + `50px` subheadline + 3 stacked `.notif-card` cards (`106×106` tinted icon box + title + tag + description).
4. **`wa_step2` / `wa_step3`:** Theme pill + progress segments + `920px` WhatsApp mockup card (`#075E54` header, `#EFEAE2` chat canvas, `#D9FDD3` outbound / `#FFFFFF` inbound bubbles, single-tap `Completed` button, and Google Review link popup — avoid claiming "5-star" reviews or automated phone calling).
5. **`pricing`:** 3-column tier selector strip (`Starter`, `Popular`, `Value`) that auto-steps across the slide duration (`getActivePricingTierIndex`) + clickable manual selection when paused + large featured detail card with `12px` `--theme-primary` top border and 4 checkmark rows.
6. **`cta`:** Outlined ghost badge + `62px` headline + 3-column value cards + solid `--theme-primary` phone/CTA button + `OR` divider + outlined secondary card.

## 4. Transitions & URL Parameters

- **Section Wipe (`WIPE_MS = 700`):** Diagonal bottom-left to top-right polygon clip sweep (`clipBandPolygon`) in `--theme-primary` with bounced monochrome white SVG icon and label.
- **URL Parameters:**
  - `?biz=<segment_id>` — Loads specific business theme.
  - `?clean=1` — Hides `.controls-pane` and `.preview-meta` for borderless 9:16 capture (auto-plays unless `pause=1`).
  - `?slide=<index>` — Jumps directly to slide `0..N-1`.
  - `?pause=1` — Starts paused at settled animation timestamp for crisp screenshots.
