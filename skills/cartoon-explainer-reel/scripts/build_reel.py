"""
Zero-LLM Cartoon Explainer Reel HTML Builder.

Generates a complete, self-contained 1080x1920 9:16 cartoon explainer HTML studio
by cloning the verified template and injecting a compact JSON config (plus optional
base64-encoded creator avatar and pre-computed pause-synced scene timings).

Usage:
  python build_reel.py --config sample-config.json --out ../../marketing/index.html
  python build_reel.py --config sample-config.json --avatar avatar.jpg --out out.html --verify
"""

import argparse
import base64
import io
import json
import re
import subprocess
import tempfile
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parent.parent
DEFAULT_TEMPLATE = SKILL_DIR / "examples" / "notifier-cartoon-reel.html"


def encode_avatar_data_url(image_path: Path, size: int = 160) -> str:
    """Resize/crop an avatar image to square JPEG base64 data URL (uses Pillow if installed, else raw bytes)."""
    try:
        from PIL import Image
        with Image.open(image_path) as im:
            im = im.convert("RGB")
            w, h = im.size
            side = min(w, h)
            im = im.crop(((w - side) // 2, (h - side) // 2, (w + side) // 2, (h + side) // 2))
            im = im.resize((size, size), Image.Resampling.LANCZOS)
            buf = io.BytesIO()
            im.save(buf, format="JPEG", quality=88)
            raw = buf.getvalue()
            mime = "image/jpeg"
    except Exception:
        raw = image_path.read_bytes()
        ext = image_path.suffix.lower()
        mime = "image/png" if ext == ".png" else "image/jpeg"
    return f"data:{mime};base64,{base64.b64encode(raw).decode('ascii')}"


def replace_js_object_block(html: str, prefix: str, new_json_obj: object, terminator: str = ";") -> str:
    """Replace a top-level JS const object/value assignment cleanly without regex backtracking bugs."""
    start = html.find(prefix)
    if start == -1:
        raise ValueError(f"Marker not found in template: {prefix}")
    brace_start = html.find("{", start)
    if brace_start == -1:
        raise ValueError(f"Opening brace not found after: {prefix}")
    depth = 0
    in_str = None
    escape = False
    end_idx = -1
    for i in range(brace_start, len(html)):
        ch = html[i]
        if in_str:
            if escape:
                escape = False
            elif ch == "\\":
                escape = True
            elif ch == in_str:
                in_str = None
        else:
            if ch in ('"', "'", "`"):
                in_str = ch
            elif ch == "{":
                depth += 1
            elif ch == "}":
                depth -= 1
                if depth == 0:
                    end_idx = i + 1
                    break
    if end_idx == -1:
        raise ValueError(f"Unclosed block for: {prefix}")
    after = html[end_idx:]
    if after.startswith(terminator):
        end_idx += len(terminator)
    formatted = json.dumps(new_json_obj, ensure_ascii=False, indent=2)
    return html[:brace_start] + formatted + terminator + html[end_idx:]


def verify_js_syntax(html: str) -> None:
    """Run `node --check` on the inline <script> block."""
    m = re.search(r"<script>(.*)</script>", html, flags=re.DOTALL)
    if not m:
        raise RuntimeError("No <script> block found in generated HTML.")
    with tempfile.NamedTemporaryFile("w", suffix=".js", encoding="utf-8", delete=False) as tf:
        tf.write(m.group(1))
        tmp_path = Path(tf.name)
    try:
        res = subprocess.run(["node", "--check", str(tmp_path)], capture_output=True, text=True)
        if res.returncode != 0:
            raise RuntimeError(f"node --check failed:\n{res.stderr}")
    finally:
        tmp_path.unlink(missing_ok=True)


def main() -> None:
    parser = argparse.ArgumentParser(description="Build 9:16 cartoon explainer HTML from JSON config.")
    parser.add_argument("--config", required=True, help="Path to JSON config with CONFIG, optional THEMES, optional TITLE.")
    parser.add_argument("--template", default=str(DEFAULT_TEMPLATE), help="Path to base HTML template.")
    parser.add_argument("--avatar", help="Optional creator headshot image to embed as base64.")
    parser.add_argument("--audio", help="Optional audio (.mp3/.wav) file to pre-attach as base64.")
    parser.add_argument("--audio-biz", default="tailor", help="Business segment ID for --audio (default: tailor).")
    parser.add_argument("--audio-duration", type=float, default=0.0, help="Optional audio duration in seconds.")
    parser.add_argument("--out", required=True, help="Output HTML file path.")
    parser.add_argument("--verify", action="store_true", help="Run node --check after building.")
    args = parser.parse_args()

    cfg_data = json.loads(Path(args.config).read_text(encoding="utf-8-sig"))
    html = Path(args.template).read_text(encoding="utf-8")

    if "TITLE" in cfg_data:
        html = re.sub(r"<title>.*?</title>", f"<title>{cfg_data['TITLE']}</title>", html, count=1, flags=re.DOTALL)

    if args.avatar:
        data_url = encode_avatar_data_url(Path(args.avatar))
        html = re.sub(
            r'const CREATOR_AVATAR_DATA_URL\s*=\s*"[^"]*";',
            f'const CREATOR_AVATAR_DATA_URL = "{data_url}";',
            html,
            count=1,
        )

    if "CONFIG" in cfg_data:
        html = replace_js_object_block(html, "const CONFIG =", cfg_data["CONFIG"])
    if "THEMES" in cfg_data:
        html = replace_js_object_block(html, "const THEMES =", cfg_data["THEMES"])
    if args.audio:
        ap = Path(args.audio)
        mime = "audio/wav" if ap.suffix.lower() == ".wav" else "audio/mpeg"
        b64_audio = base64.b64encode(ap.read_bytes()).decode("ascii")
        audio_map = {
            args.audio_biz: {
                "url": f"data:{mime};base64,{b64_audio}",
                "name": ap.name,
                "duration": args.audio_duration,
            }
        }
        html = replace_js_object_block(html, "const DEFAULT_AUDIO_BY_BIZ =", audio_map)

    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(html, encoding="utf-8")

    if args.verify:
        verify_js_syntax(html)
        print(f"Verified JS syntax OK -> {out_path}")
    else:
        print(f"Built -> {out_path}")


if __name__ == "__main__":
    main()
