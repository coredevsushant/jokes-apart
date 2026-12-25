"""
Embed an MP3 or WAV voiceover directly into a cartoon-storytime-series index.html
as a base64 constant (EMBEDDED_VOICEOVER_NAME / EMBEDDED_VOICEOVER_B64), then run
node --check on the extracted inline <script>.

Usage:
  python embed_audio.py --html path/to/index.html --audio path/to/voiceover.mp3
"""

import argparse
import base64
import re
import subprocess
import tempfile
from pathlib import Path


def main() -> None:
    ap = argparse.ArgumentParser(description="Embed MP3/WAV as base64 into index.html.")
    ap.add_argument("--html", required=True, help="Path to target index.html.")
    ap.add_argument("--audio", required=True, help="Path to .mp3 or .wav file.")
    ap.add_argument("--name", default="", help="Display filename (defaults to audio file basename).")
    ap.add_argument("--no-verify", action="store_true", help="Skip node --check.")
    args = ap.parse_args()

    html_path = Path(args.html)
    audio_path = Path(args.audio)
    display_name = args.name or audio_path.name

    html = html_path.read_text(encoding="utf-8")
    b64 = base64.b64encode(audio_path.read_bytes()).decode("ascii")

    name_re = r'const\s+EMBEDDED_VOICEOVER_NAME\s*=\s*["\'][^"\']*["\'];'
    b64_re = r'const\s+EMBEDDED_VOICEOVER_B64\s*=\s*["\'][^"\']*["\'];(?:\s*/\*__EMBED_MP3_HERE__\*/)?'

    if not re.search(b64_re, html):
        raise RuntimeError("EMBEDDED_VOICEOVER_B64 constant not found in HTML.")

    safe_name = display_name.replace("\\", "\\\\").replace('"', '\\"')
    if re.search(name_re, html):
        html = re.sub(name_re, f'const EMBEDDED_VOICEOVER_NAME = "{safe_name}";', html, count=1)
    html = re.sub(b64_re, lambda _: f'const EMBEDDED_VOICEOVER_B64 = "{b64}";', html, count=1)

    html_path.write_text(html, encoding="utf-8")
    print(f"Embedded {display_name} ({audio_path.stat().st_size} bytes -> {len(b64)} b64 chars) into {html_path}")

    if not args.no_verify:
        m = re.search(r"<script>([\s\S]*?)</script>", html)
        if not m:
            raise RuntimeError("No inline <script> block found for verification.")
        with tempfile.NamedTemporaryFile("w", suffix=".js", encoding="utf-8", delete=False) as tf:
            tf.write(m.group(1))
            tmp_path = Path(tf.name)
        try:
            res = subprocess.run(["node", "--check", str(tmp_path)], capture_output=True, text=True)
            if res.returncode != 0:
                raise RuntimeError(f"node --check failed:\n{res.stderr}")
            print("node --check: PASS (exit 0)")
        finally:
            tmp_path.unlink(missing_ok=True)


if __name__ == "__main__":
    main()
