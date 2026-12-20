"""
Zero-LLM Audio Speech & Pause Analyzer for MP3/WAV Voiceovers.

Decodes an audio file locally via headless Edge/Chrome Web Audio API
(served over an ephemeral localhost HTTP server to avoid virtual-time race bugs),
measures exact total duration and speech/silence segment windows (startMs, endMs),
and prints JSON ready to paste into SCENES or pass to build_reel.py.

Usage:
  python analyze_audio.py --audio "path/to/voiceover.mp3" --scenes 7
"""

import argparse
import http.server
import json
import subprocess
import tempfile
import threading
from pathlib import Path

EDGE_CANDIDATES = [
    Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"),
    Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe"),
]


def find_browser() -> Path:
    for p in EDGE_CANDIDATES:
        if p.exists():
            return p
    raise FileNotFoundError("Microsoft Edge or Google Chrome not found in default Program Files path.")


def build_analyzer_html(threshold: float, min_silence_ms: int, target_scenes: int) -> str:
    return f"""<!DOCTYPE html><html><body><pre id="out">running</pre><script>
(async () => {{
  let payload;
  try {{
    const resp = await fetch("/audio");
    const ab = await resp.arrayBuffer();
    const ctx = new (window.AudioContext || window.webkitAudioContext)();
    const buf = await ctx.decodeAudioData(ab);
    const ch = buf.getChannelData(0), sr = buf.sampleRate, step = Math.floor(sr * 0.02), rms = [];
    for (let i = 0; i < ch.length; i += step) {{
      let s = 0, end = Math.min(ch.length, i + step);
      for (let j = i; j < end; j++) s += ch[j] * ch[j];
      rms.push(Math.sqrt(s / (end - i)));
    }}
    const segs = []; let inS = false, st = 0, sil = 0;
    for (let k = 0; k < rms.length; k++) {{
      const t = k * 20;
      if (rms[k] > {threshold}) {{ if (!inS) {{ inS = true; st = t; }} sil = 0; }}
      else if (inS) {{
        sil += 20;
        if (sil >= {min_silence_ms}) {{ segs.push({{ startMs: st, endMs: t - sil + 40 }}); inS = false; sil = 0; }}
      }}
    }}
    const totalMs = Math.round(buf.duration * 1000);
    if (inS) segs.push({{ startMs: st, endMs: totalMs }});
    const target = {target_scenes};
    if (target > 0) {{
      while (segs.length > target) {{
        let minGap = Infinity, minIdx = 0;
        for (let i = 0; i < segs.length - 1; i++) {{
          const g = segs[i + 1].startMs - segs[i].endMs;
          if (g < minGap) {{ minGap = g; minIdx = i; }}
        }}
        segs.splice(minIdx, 2, {{ startMs: segs[minIdx].startMs, endMs: segs[minIdx + 1].endMs }});
      }}
    }}
    const timeline = [];
    let prevCut = 0;
    segs.forEach((sg, i) => {{
      const nextCut = i === segs.length - 1 ? totalMs : Math.round((sg.endMs + segs[i + 1].startMs) / 2);
      timeline.push({{
        scene: i + 1,
        durationMs: Math.max(600, nextCut - prevCut),
        speechStartMs: Math.max(0, sg.startMs - prevCut),
        speechEndMs: Math.max(300, sg.endMs - prevCut),
      }});
      prevCut = nextCut;
    }});
    payload = {{ ok: true, durationMs: totalMs, segments: segs, timeline }};
  }} catch (e) {{
    payload = {{ ok: false, error: String(e && e.stack ? e.stack : e) }};
  }}
  document.getElementById("out").textContent = JSON.stringify(payload);
  await fetch("/result", {{
    method: "POST",
    headers: {{ "Content-Type": "application/json" }},
    body: JSON.stringify(payload),
  }});
}})();
</script></body></html>"""


def analyze_audio(audio_path: Path, threshold: float = 0.012, min_silence_ms: int = 240, target_scenes: int = 0) -> dict:
    browser = find_browser()
    audio_bytes = audio_path.read_bytes()
    html_bytes = build_analyzer_html(threshold, min_silence_ms, target_scenes).encode("utf-8")
    mime = "audio/wav" if audio_path.suffix.lower() == ".wav" else "audio/mpeg"

    done_evt = threading.Event()
    result_box: dict = {}

    class Handler(http.server.BaseHTTPRequestHandler):
        def log_message(self, format, *args):
            return

        def do_GET(self):
            if self.path == "/audio":
                self.send_response(200)
                self.send_header("Content-Type", mime)
                self.send_header("Content-Length", str(len(audio_bytes)))
                self.end_headers()
                self.wfile.write(audio_bytes)
            else:
                self.send_response(200)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.send_header("Content-Length", str(len(html_bytes)))
                self.end_headers()
                self.wfile.write(html_bytes)

        def do_POST(self):
            length = int(self.headers.get("Content-Length", "0"))
            raw = self.rfile.read(length)
            result_box["data"] = json.loads(raw.decode("utf-8"))
            self.send_response(200)
            self.end_headers()
            self.wfile.write(b"ok")
            done_evt.set()

    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    port = server.server_address[1]
    srv_thread = threading.Thread(target=server.serve_forever, daemon=True)
    srv_thread.start()

    try:
        with tempfile.TemporaryDirectory() as td:
            prof_dir = Path(td) / "prof"
            proc = subprocess.Popen(
                [
                    str(browser),
                    "--headless=new",
                    "--disable-gpu",
                    "--no-sandbox",
                    "--no-first-run",
                    f"--user-data-dir={prof_dir}",
                    f"http://127.0.0.1:{port}/",
                ],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
            )
            try:
                if not done_evt.wait(timeout=20):
                    raise RuntimeError("Timed out waiting for headless browser audio decode.")
            finally:
                proc.terminate()
                try:
                    proc.wait(timeout=3)
                except subprocess.TimeoutExpired:
                    proc.kill()
    finally:
        server.shutdown()
        server.server_close()

    data = result_box.get("data", {})
    if not data.get("ok"):
        raise RuntimeError(f"Browser audio decode error: {data.get('error')}")
    data.pop("ok", None)
    return data


def main() -> None:
    ap = argparse.ArgumentParser(description="Analyze speech and pause timestamps in MP3/WAV.")
    ap.add_argument("--audio", required=True, help="Path to .mp3 or .wav file.")
    ap.add_argument("--threshold", type=float, default=0.012, help="RMS speech threshold.")
    ap.add_argument("--min-silence", type=int, default=240, help="Min silence duration (ms) to split segments.")
    ap.add_argument("--scenes", type=int, default=0, help="Target scene count (merges smallest gaps if exceeded).")
    args = ap.parse_args()

    result = analyze_audio(Path(args.audio), args.threshold, args.min_silence, args.scenes)
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
