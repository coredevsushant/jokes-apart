"""
Optional Offline Zero-Shot Voice Cloner Starter (No Paid APIs).

Supports cloning a speaker voice from a clean 6-15s reference WAV/MP3 clip
and synthesizing new Hindi/Hinglish speech using either:
  - Coqui XTTS-v2 (`coqui-tts`, language="hi")
  - AI4Bharat IndicF5 (`IndicF5` on Hugging Face)

Requires a dedicated Python 3.11/3.12 environment (not Python 3.13) with torch
and ffmpeg installed, for example via `uv`:
  uv venv --python 3.11 .venv-tts
  uv pip install --python .venv-tts coqui-tts torch torchaudio

Usage:
  .venv-tts/Scripts/python.exe clone_voice.py `
    --engine xtts `
    --ref-audio path/to/reference.mp3 `
    --text "कस्टमर आता है, और हर नए ऑर्डर पे बस एक क्यू आर स्कैन करता है।" `
    --out out.wav
"""

import argparse
from pathlib import Path


def run_xtts(ref_audio: Path, text: str, lang: str, out_path: Path) -> None:
    try:
        import torch
        from TTS.api import TTS
    except ImportError as exc:
        raise SystemExit(
            "Missing XTTS dependencies. Create a Python 3.11 venv and install:\n"
            "  uv venv --python 3.11 .venv-tts\n"
            "  uv pip install --python .venv-tts coqui-tts torch torchaudio"
        ) from exc

    device = "cuda" if torch.cuda.is_available() else "cpu"
    tts = TTS("tts_models/multilingual/multi-dataset/xtts_v2").to(device)
    tts.tts_to_file(text=text, speaker_wav=str(ref_audio), language=lang, file_path=str(out_path))


def run_indicf5(ref_audio: Path, ref_text: str, text: str, out_path: Path) -> None:
    try:
        from transformers import AutoModel
        import soundfile as sf
    except ImportError as exc:
        raise SystemExit(
            "Missing IndicF5 dependencies. Create a Python 3.11 venv and install Hugging Face IndicF5 requirements + soundfile + torch."
        ) from exc

    if not ref_text:
        raise SystemExit("--ref-text (exact transcript of --ref-audio) is required for IndicF5.")

    model = AutoModel.from_pretrained("ai4bharat/IndicF5", trust_remote_code=True)
    audio = model(text, ref_audio_path=str(ref_audio), ref_text=ref_text)
    sf.write(str(out_path), audio, samplerate=24000)


def main() -> None:
    ap = argparse.ArgumentParser(description="Zero-shot offline voice cloning starter for Hindi scripts.")
    ap.add_argument("--engine", choices=["xtts", "indicf5"], default="xtts")
    ap.add_argument("--ref-audio", required=True, help="Reference voice clip (.wav/.mp3).")
    ap.add_argument("--ref-text", default="", help="Exact transcript of --ref-audio (required for indicf5).")
    ap.add_argument("--text", help="Target script text to synthesize.")
    ap.add_argument("--text-file", help="Path to UTF-8 text file containing script lines.")
    ap.add_argument("--lang", default="hi", help="Language code for XTTS (default: hi).")
    ap.add_argument("--out", required=True, help="Output audio file (.wav).")
    args = ap.parse_args()

    text = args.text or (Path(args.text_file).read_text(encoding="utf-8") if args.text_file else "")
    if not text.strip():
        raise SystemExit("Provide --text or --text-file.")

    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    ref_audio = Path(args.ref_audio)

    if args.engine == "indicf5":
        run_indicf5(ref_audio, args.ref_text, text, out_path)
    else:
        run_xtts(ref_audio, text, args.lang, out_path)

    print(f"Synthesized cloned voice -> {out_path}")


if __name__ == "__main__":
    main()
