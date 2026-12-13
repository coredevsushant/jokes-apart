# CloneVoice Hindi Voiceover Training Log

Use this log to track real audio experiments and continuously improve the skill. Whenever you test a new script or voice in CloneVoice, add a row and update `hinglish_phonetics_dictionary.md` or `pause_and_pacing_playbook.md`.

## Verified Experiment History

### Experiment 0: 28-Voice System Male Audit (`HIN Hindi`)
- **Top Winners:**
  - `Alok Malhotra` (40.20s at 1.0x): Deep, warm, trustworthy founder tone; best overall for heart-to-heart business Reels.
  - `Amit Kumar` (39.89s at 1.0x): Bright, punchy conversational Reel energy; zero errors.
  - `Rajesh Malhotra` (39.60s) & `Kiran Sharma` (38.64s): Clean backups.
- **Disqualified:** 7 Indian voices (`Rahul Joshi`, `Rohan Verma`, `Aditya Gupta`, `Gaurav Kapoor`, `Varun Mehta`, `Sanjay Patel`, `Vikram Khanna`) had word drops/glitches; all 17 legacy Western-named voices were too slow (48-62s) and flat (`Kohle` was actually female).

### Experiment 1: `Alok V1 Devanagari Pauses` (41s, 1.0x)
- **What Worked:** `बटन` fixed *"बतन"*; `प्यार से बोलो। सर...` separated cleanly; zero skipped words.
- **What Failed:**
  - `कस्टमर्स` sounded like *"कष्टमर्स"* (00:02).
  - `भाई, क्या सिस्टम है!` hitched between *"क्या"* and *"सिस्टम है"* (00:10).
  - Blank lines did not pause before `रुक जाओ!` (00:07) or `फ़्री ट्रायल चाहिए?` (00:37).

### Experiment 2: `Alok V2 Emphasis Beats` (41s, 1.0x)
- **What Worked:** `नाइंटी नाइन रुपए` sounded sharp and modern (00:33).
- **What Failed:** Ellipses (`...`) triggered a major hallucination at 00:09-00:11, skipping *"बोलेगा, भाई क्या सिस्टम है!"*. **Rule locked:** Never use `...` in CloneVoice Hindi.

### Experiment 3: `Alok V3 Final Pauses` (39s, Fast 1.1x + `[short_pause]`)
- **What Worked:** `1.1x` speed sounded completely natural; `कस्टमर` fixed *"कष्टमर्स"*; `[short_pause]` before `फ़्री ट्रायल चाहिए?` worked cleanly.
- **What Failed:**
  - `व्हाट्सएप` sounded flat (*"वाटसेप"*) at 00:12, 00:15, 00:24 -> **Next test:** `वॉट्सऐप` vs `WhatsApp`.
  - `[short_pause]` before `रुक जाओ!` got swallowed (00:06) -> **Next test:** `[long_pause]` before `रुक जाओ!`.
  - `[short_pause]` mid-phrase (`कमेंट में [short_pause] लिंक लिखो`, 00:36-00:37) caused an awkward dead-air cut -> **Fix:** Restructure clause to `अभी कमेंट में लिखो, लिंक!`.
  - `भाई क्या सिस्टम है!` had a tiny *"स"* hiss after `भाई` (00:08) -> **Fix:** `भाई! क्या सिस्टम है!`.
  - `बोलो। सर,` ran together (00:11) -> **Fix:** Add `[short_pause]` between `बोलो।` and `सर,`.

---

## Template: Log Your Next Training Experiment

Copy and fill this block after listening to your next CloneVoice test:

```markdown
### Experiment N: [Audio Name] ([Length], [Speed]x, [Voice])
- **Script Changes Tested:**
- **Timestamps That Sounded Perfect:**
- **Timestamps With Glitches (MM:SS - issue):**
- **New Rule to Add to Skill:**
```
