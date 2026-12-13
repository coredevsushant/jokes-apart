# Worked Example 1: 2D Flat-Vector SaaS UI-Card Explainer Reel

## Reference Profile
- **Style Archetype**: Faceless 9:16 2D flat-vector motion graphics and floating UI notification card explainer (modeled on Indian AI/automation SaaS Reels).
- **Canvas**: 1080x1920 vertical (9:16).
- **Palette**:
  - Background gradient: `#F4FAF6` to `#E9F6EE` with 6% opacity watermarked domain line-art icons.
  - Primary accent: Deep emerald green `#1E6B43`.
  - Card surface: Pure white `#FFFFFF` with `16px` border-radius and soft drop shadow (`0 10px 28px rgba(26, 31, 28, 0.08)`).
  - Text: Dark charcoal `#1A1F1C`, muted slate `#526058`.
  - Subtitle box: Solid dark charcoal rounded pill `#1A1F1C` with bold white text and `#6EE7B7` active-word highlight.
- **Persistent Chrome**: Thin `6px` emerald-green progress bar along the top edge + centered brand name below it.
- **Transitions**: Snappy `0.7s` diagonal emerald-green wipe sweeping bottom-left to top-right with a centered bouncing white-outlined SVG icon between major sections.
- **Structure (5 Core Archetypes)**:
  1. Hook + Price Headline (green category pill, bold price range, 3 flat-vector icons on mint halo).
  2. Problem Breakdown (`PROBLEM SAMJHO` header + 2 stacked white pain-point cards).
  3. 5-Step Workflow Walkthrough (`STEP N` green pill + 5-segment horizontal progress bar + 3 stacked WhatsApp-style notification cards).
  4. 3-Tier Pricing Summary (`PRICING` pill + featured white card with thick emerald top border and checkmark list).
  5. Outro / Comment CTA (`Follow krlo +`, headline, solid emerald `Comment "LINK"` button, `OR`, outlined `Link in Profile` button).

## Sample Generated Output Prompt (HTML Video & PNG Generator)

```text
Build a single, self-contained HTML file (`index.html`, pure HTML + CSS + vanilla JavaScript, zero backend, zero external image URLs) that acts as a 9:16 vertical motion-graphics video and PNG slide generator replicating a clean 2D flat-vector UI-card SaaS explainer Reel.

CRITICAL RULE: Do NOT skip scenes, inline SVGs, or export functions. Output 100% working code.

=== YOUR CONTENT ===
- Topic: [e.g., WhatsApp Lab Report Automation]
- Brand / Handle: [e.g., @yourbrand.ai]
- Language / Voiceover Style: Hinglish, crisp conversational sentences
- Price / Value Hook: ₹12,000-₹18,000
- CTA Keyword: LINK

=== VISUAL DESIGN SYSTEM ===
1. Stage: 1080x1920 logical 9:16 stage scaled to fit preview viewport; all controls outside stage.
2. Background: Vertical mint-white gradient (`#F4FAF6` to `#E9F6EE`) + tiled 6% opacity domain SVG watermark icons.
3. Colors: Primary emerald `#1E6B43`, white cards `#FFFFFF` (`18px` radius, soft shadow), charcoal text `#1A1F1C`, slate subtext `#526058`, dark-outlined (`2.5px`) flat 2D inline SVG icons with warm red/amber/blue accents.
4. Persistent Chrome: Top `6px` emerald progress bar filling 0% to 100%, centered brand text below it, and a bottom safe-zone (bottom 18%) dark charcoal pill (`#1A1F1C`) with word-by-word `#6EE7B7` highlighted subtitles.

=== SLIDES (7-9 SCENES, 2.5s-4s EACH) ===
Store in a `SCENES` array covering:
1. Hook + Price Headline (emerald pill, bold price, 3 flat SVG icons).
2. Problem Breakdown (`PROBLEM SAMJHO`, 2 stacked white pain-point cards).
3. Step 1 to Step 5 Workflow Slides (emerald `STEP N` pill, 5-segment progress bar, benefit headline, 3 staggered white notification cards).
4. Pricing Card (`PRICING`, `3 PACKAGES`, featured white card with emerald top border and 4 checkmark items).
5. Outro CTA (`Follow krlo +`, solid emerald `Comment "[CTA_KEYWORD]"`, `OR`, outlined `Link in Profile`).

=== MOTION & EXPORTS ===
- 60fps CSS/JS stagger pop-ins for cards, gentle 2-degree icon bob, and `0.7s` diagonal `#1E6B43` wipe transitions with centered bouncing icon between major sections.
- Outside-stage dark toolbar: Play/Pause, Restart, Scene Scrubber, Download Current Slide PNG (1080x1920), Download All Slides PNGs, Record Full Video (`.webm` via Canvas + MediaRecorder), Optional MP3/WAV audio upload muxing, and a live JSON Script Editor drawer.
```
