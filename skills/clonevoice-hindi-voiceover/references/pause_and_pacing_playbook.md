# Pause, Emphasis, and Pacing Playbook for CloneVoice (`HIN Hindi`)

CloneVoice's Hindi TTS reacts differently to punctuation and tags than English TTS. Follow these verified rules from V1, V2, and V3 tests.

## 1. Punctuation Behavior Matrix

| Symbol / Control | Actual Behavior in CloneVoice Hindi | Recommendation |
| :--- | :--- | :--- |
| `...` (Ellipsis) | **Breaks TTS** - causes skipped/hallucinated lines (observed in V2 at 00:09-00:11). | **NEVER use.** |
| `—` / `"..."` (Em-dash & Quotes) | Creates unpredictable mid-phrase hitches (e.g., *"भाई क्या... सिस्टम है"* in V1). | **Avoid** inside short Reel lines. |
| `।` (Devanagari Purna Viram) | Reliable short sentence stop (~0.25-0.35s). | **Use** as primary sentence ender. |
| `?` / `!` | Good rising/punchy inflection, but can rush straight into the next line if followed immediately by a hook. | Pair with a Preview Segments pause tag before big hooks. |
| `,` (Comma) | Very light micro-beat (~0.1-0.15s); sometimes ignored at `1.1x` speed. | Use sparingly for natural breathing, not for dramatic stops. |
| Blank line (`\n\n`) | Often merged by CloneVoice's auto-segmenter with little or no pause. | Good for readability, but do not rely on it alone for dramatic pauses. |

## 2. Preview Segments Expression Tags (`Add Expression`)

Access these **after** clicking *Create New Audio*, on the **Preview Segments** screen (up to 5 tags per segment):

- **`[short_pause]` (~0.4-0.6s):**
  - **DO use** between two distinct sentences or before a dialogue quote:
    - `अगली बार कस्टमर को बस प्यार से बोलो। [short_pause] सर, गाड़ी होते ही...`
    - `...पहले 50 अलर्ट्स बिल्कुल फ़्री! [short_pause] फ़्री ट्रायल चाहिए?`
  - **DO NOT use** in the middle of a grammatical phrase:
    - Bad: `अभी कमेंट में [short_pause] लिंक लिखो` (creates an unnatural ~0.75s dead-air cut).
    - Good: `अभी कमेंट में लिखो, लिंक! या प्रोफ़ाइल लिंक चेक करो।` (puts the keyword at the end of a clause with `!` so the voice naturally stresses it without dead air).

- **`[long_pause]` (~0.8-1.0s):**
  - **DO use** right before a major pattern-interrupt hook when `?` alone swallows the pause:
    - `आप काम छोड़कर फ़ोन उठा रहे हो? [long_pause] रुक जाओ! [short_pause] अब ये करो।`

## 3. Highlighting Keywords Without Dead Air

Because `Emotion Style (BETA)` is disabled for Hindi and ALL CAPS does not add stress, emphasize power words using **clause position** instead of mid-phrase pauses:

- Put the highlighted word at the **end of a short sentence** with `!`:
  - Instead of: `अभी कमेंट में [short_pause] लिंक लिखो`
  - Write: `अभी कमेंट में लिखो, लिंक!`
- Isolate short punchlines as their own sentence with `!`:
  - `कोई नया ऐप नहीं!`
  - `ज़ीरो मंथली रेंट!`
  - `बिल्कुल फ़्री!`

## 4. Speed Settings for Instagram Reels

- **Default `1.0x`:** ~40-41s for a 540-character Hindi script (slightly slow for Reels).
- **Recommended `Fast 1.1x`:** ~36-39s, crisp, natural, zero robotic artifacts (verified in V3).
- **Tight cut `1.15x`:** ~34-35s for fast-paced hooks (test before shipping to ensure consonants stay clean).
