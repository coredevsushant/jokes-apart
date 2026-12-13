# Hinglish Phonetics Dictionary for CloneVoice (`HIN Hindi`)

Use this verified lookup table when writing Hindi/Hinglish voiceover scripts for CloneVoice (especially **Alok Malhotra** and **Amit Kumar**).

## Verified Word Mappings

| Intended Word | Avoid (Causes Glitch) | Use Instead (Verified) | Notes from Audio Tests |
| :--- | :--- | :--- | :--- |
| WhatsApp | `व्हाट्सएप` | `वॉट्सऐप` (or test `WhatsApp`) | `व्हाट्सएप` flattens into *"वाटसेप"* on Alok Malhotra; `वॉट्सऐप` uses open `ऑ` + `ऐ` for natural Indian pronunciation. |
| Button | `button` | `बटन` | English `button` softened to *"बतन"* on Alok; Devanagari `बटन` fixed it cleanly. |
| Customers | `कस्टमर्स` | `कस्टमर` | `कस्टमर्स` sounded like *"कष्टमर्स"* (V1 00:02); singular/collective `कस्टमर` was 100% crisp (V3 00:02). |
| 99 Rupees | `99 रुपए` (if modern vibe wanted) | `नाइंटी नाइन रुपए` | `99 रुपए` reads as *"निन्यानवे रुपए"*; `नाइंटी नाइन रुपए` sounded sharp and modern in V2 & V3. |
| Zero | `जीरो` | `ज़ीरो` | Nukta `ज़` keeps crisp *Z* instead of *J*. |
| Free / Free trial | `फ्री` | `फ़्री` / `फ़्री ट्रायल` | Nukta `फ़` keeps crisp *F* instead of *Ph*. |
| Phone | `फोन` | `फ़ोन` | Cleaner *F* sound in conversational Hindi. |
| Photo | `फोटो` | `फ़ोटो` | Cleaner *F* sound. |
| Profile link | `प्रोफाइल लिंक` | `प्रोफ़ाइल लिंक` | Crisp *F* sound and clean pacing. |
| Complete | `Complete` | `कम्प्लीट` | Clean Hindi prosody without English code-switch stiffness. |
| Notification | `notification` | `नोटिफिकेशन` | Natural flow inside Hindi sentences. |
| Automation | `automation` | `ऑटोमेशन` | Smooth delivery on Alok & Amit. |
| Servicing | `servicing` | `सर्विसिंग` | Crisp; avoids clipped *"सर्विसिन"* heard on legacy voices. |
| Google review | `Google review` | `गूगल रिव्यू` | Prevents slurring into *"गूगलिव्यू"*. |
| One-click | `one-click` | `वन-क्लिक` | Clean hyphenated compound. |
| Alerts | `alerts` | `अलर्ट्स` | Always pair with a clean Devanagari number or digit (`50 अलर्ट्स`). |

## Nukta Quick Rule

Always use nuktas on common English/Urdu loanwords in `HIN Hindi`:
- **F sound:** `फ़` (`फ़ोन`, `फ़ोटो`, `फ़्री`, `सिर्फ़`, `प्रोफ़ाइल`, `ऑफ़िस`, `फ़ास्ट`)
- **Z sound:** `ज़` (`ज़ीरो`, `बिज़नेस`, `ज़बरदस्त`, `चार्जेज़`, `साइज` -> `साइज़`)

## Train More: Custom Word Log

Add new tricky words here after testing them in CloneVoice:

| Intended Word | First Attempt | What It Sounded Like | Working Spelling | Voice Tested |
| :--- | :--- | :--- | :--- | :--- |
| *(Example: UPI)* | `UPI` | *(log result)* | `यू पी आई` | Alok Malhotra |
| *(Add yours)* | | | | |
