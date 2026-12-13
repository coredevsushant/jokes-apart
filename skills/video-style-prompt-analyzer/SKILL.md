---
name: video-style-prompt-analyzer
description: Reverse-engineer any Instagram Reel, YouTube Short, YouTube video, web video URL, or uploaded video file (MP4, MOV, WebM) into an ultra-detailed, zero-ambiguity replication prompt. Produces copy-paste prompts detailed enough for any AI model (including GPT-3.5 / ChatGPT 3, Claude, or Gemini) to generate matching single-file HTML/CSS/JS animated videos with PNG/WebM export, or matching AI image and video prompts. Use whenever the user shares an Instagram link, Reel, YouTube Short, or uploaded video and asks to analyze it, replicate its style, or create a detailed prompt for similar HTML videos, slides, or images.
---
# Video Style Prompt Analyzer

Reverse-engineer any short-form or long-form video into a blueprint-grade replication prompt with exact hex colors, pixel safe zones, typography rules, SVG/character geometry, scene-by-scene storyboards, motion timings, and export logic.

## When to Use

- The user shares an Instagram Reel URL, YouTube Short URL, YouTube link, or web video link and asks for a prompt to replicate that style.

- The user uploads a video file (MP4, MOV, WebM) and wants a detailed prompt to recreate similar videos, slides, or images.

- The user asks for a single master prompt that generates an HTML/CSS/JS animated video and PNG slide generator matching a reference video.

- The user wants a prompt explicit enough that smaller or older models (such as GPT-3.5 / ChatGPT 3) can follow it step-by-step without skipping code or guessing visual details.

## Reference Assets

Consult the bundled files for exact structure and worked examples:

- `assets/html-video-prompt-template.md` - Reusable skeleton for the single-file HTML/CSS/JS video and PNG generator master prompt.

- `references/example-saas-ui-explainer.md` - Worked example for a 2D flat-vector SaaS UI-card explainer Reel.

- `references/example-cartoon-ui-explainer.md` - Worked example for a 2D cartoon illustration and UI mockup explainer Reel.

## Workflow

### Step 1: Ingest and Inspect the Video

Choose the inspection method based on the input type so no visual or structural details are missed:

1. **Uploaded Video File**: Extract key frames, duration, resolution, audio/transcript, and scene transitions directly from the uploaded video.

2. **Instagram Reel or Social URL**: Open the URL in a browser tool (static web fetchers are usually blocked by login walls) to inspect the creator handle, caption, hashtags, audio label, visual style, and scene-by-scene progression.

3. **YouTube Short or YouTube Video**: Read the video metadata, transcript, and visual frames to capture pacing, hook structure, visual overlays, and on-screen text.

If audio is muted or unavailable during inspection, note that explicitly and reconstruct pacing from on-screen subtitles and visual beats.

### Step 2: Run the 10-Point Visual Audit

Extract concrete, measurable specs across all 10 dimensions rather than vague adjectives:

1. **Aspect Ratio and Resolution**: Exact canvas ratio (default 9:16 at 1080x1920 for Reels/Shorts, or 16:9 at 1920x1080 for landscape).

2. **Visual / Art Style**: Flat 2D vector, cel-shaded cartoon, dark-mode SaaS UI, kinetic typography, or photorealistic live-action. Note stroke widths (for example, 2.5px or 5px outlines), border radii, and shadow styles.

3. **Exact Color Palette**: Extract exact hex codes for background gradients, primary brand accent, secondary accents, card surfaces, primary text, muted subtext, and highlight colors.

4. **Background Pattern and Depth**: Solid gradient, low-opacity tiled watermark icons, blurred interior scene, chalkboard/textured wall, starry sky, or radial sunburst rays.

5. **Layout Zones and Safe Zones**: Divide the frame into vertical zones (Top Header/Badge Zone, Center Focal Zone, Bottom Character/Subtitle Zone) and protect platform UI overlays (top 15% and bottom 18% to 22%).

6. **Persistent Chrome**: Top brand logo pill, thin top progress bar (or explicitly none), and step progress segments.

7. **Typography and Subtitle Styling**: Font family style (rounded geometric sans, Devanagari/Hindi bold, condensed display), text stroke/shadow, and whether subtitles sit inside an opaque dark pill or use borderless outlined text with active-word color highlighting.

8. **Subjects, Characters, and Props**: For every recurring character or icon, document exact skin tone hex, hair/beard/glasses, shirt color, expression states, and core props (phone mockup, desktop dashboard, QR standee, thought cloud, padlock).

9. **Scene-by-Scene Storyboard**: Log every scene with start/end timestamps (typically 2s to 4.5s per beat), background state, top callout, center focal visual, character placement, and subtitle text.

10. **Transitions and Motion Timing**: Hard cuts vs. diagonal color wipes, spring pop-in curves, staggered card delays (for example, 0.25s per card), and subtle idle icon motion.

### Step 3: Select the Output Prompt Mode

Match the deliverable format to what the user requested:

- **HTML Video and Image Generator Prompt (Default when HTML or single master prompt is requested)**: Use `assets/html-video-prompt-template.md` to produce ONE complete, copy-paste-ready master prompt inside a single fenced code block. Include an editable `YOUR CONTENT` block at the top (5 to 6 bracketed fields) so the user can swap topics in seconds.

- **AI Image and Video Prompts (When the user asks for Midjourney, Ideogram, Nano Banana, Kling, Runway, or VideoExpress)**: Output a Master Design System Image Prompt, Slide-by-Slide Image Prompts for each layout archetype, an Image-to-Video Motion Prompt, and a Transition Prompt.

- **Hybrid Request**: Deliver the single HTML master prompt first, then add a concise Image/Video prompt adaptation if needed.

### Step 4: Enforce Model-Proof Specificity (GPT-3.5 / ChatGPT 3 Safe)

Older or smaller AI models cut corners when instructions are abstract. Apply these rules to every generated prompt so any model produces complete, high-fidelity output:

- **Explicit Completion Lock**: State at the top of the prompt that the model must output 100% of the code, all inline SVGs, and all scenes with zero placeholder comments or skipped sections.

- **Hardcode Every Number**: Always provide exact hex codes, pixel dimensions, font weights, stroke widths, border radii, and scene durations in seconds.

- **Self-Contained Inline SVGs**: Instruct the target model to generate reusable JS functions returning inline SVG strings for characters, backgrounds, and props so exported PNGs and videos never break due to external URLs or CORS errors.

- **Built-In Export Controls Outside the Stage**: Require Play/Pause, Restart, Scene Selector, 1080x1920 PNG Export (current slide and all slides), WebM Video Recording via Canvas + MediaRecorder, optional MP3/WAV voiceover audio muxing, and a live JSON Script Editor drawer placed outside the 9:16 stage.

## Gotchas

- **Never rely on vague style words**: Replace phrases like "modern clean look" with exact hex codes, border-radius values, shadow specs, and outline thicknesses.

- **Avoid external image URLs in HTML prompts**: External URLs break Canvas PNG/WebM exports because of CORS tainting. Always mandate pure inline SVGs and CSS gradients.

- **Keep subtitles out of platform overlays**: Always place Reels and Shorts subtitles in the bottom 16% to 22% safe zone so Instagram and YouTube buttons do not cover them.

- **Separate editable variables from visual rules**: Put the user's topic, brand name, price hook, language, and CTA keyword in a small editable block at the top of the prompt so they never have to hunt through the visual spec to reuse it.

- **Verify muted audio**: If the source video was inspected silently, state clearly that audio tone was inferred from subtitles and include a voiceover pacing note instead of inventing music credits.
