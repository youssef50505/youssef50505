"""Compose the two theme-aware hero plates for The Cairo Index.

The hero is a real typeset art board (HTML/CSS rendered by headless Chrome),
not a hand-drawn mock-up. It composites the Blender seal render
(art/renders/seal-transparent.png) with the identity's type and grid.

Usage (from the repository root):

    python art/build_hero.py

Fonts are cached in art/.fonts/ and fetched from the Google Fonts repository
on first run. Headless Chrome (or Edge) is required. If Pillow is installed
the 2x capture is downscaled to 1800x1012 and saved as optimised PNG.
"""

from __future__ import annotations

import argparse
import base64
import io
import os
import shutil
import subprocess
import sys
import tempfile
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FONT_DIR = ROOT / "art" / ".fonts"
RENDER = ROOT / "art" / "renders" / "seal-transparent.png"
OUT_DIR = ROOT / "assets"

BOARD_W, BOARD_H = 1440, 810
FINAL_W, FINAL_H = 1800, 1012

FONTS = {
    "SpaceGrotesk.ttf": "https://raw.githubusercontent.com/google/fonts/main/ofl/spacegrotesk/SpaceGrotesk%5Bwght%5D.ttf",
    "IBMPlexMono-Regular.ttf": "https://raw.githubusercontent.com/google/fonts/main/ofl/ibmplexmono/IBMPlexMono-Regular.ttf",
    "IBMPlexMono-Medium.ttf": "https://raw.githubusercontent.com/google/fonts/main/ofl/ibmplexmono/IBMPlexMono-Medium.ttf",
    "IBMPlexSansArabic-Regular.ttf": "https://raw.githubusercontent.com/google/fonts/main/ofl/ibmplexsansarabic/IBMPlexSansArabic-Regular.ttf",
    "IBMPlexSansArabic-Bold.ttf": "https://raw.githubusercontent.com/google/fonts/main/ofl/ibmplexsansarabic/IBMPlexSansArabic-Bold.ttf",
}


def ensure_fonts() -> None:
    FONT_DIR.mkdir(parents=True, exist_ok=True)
    for name, url in FONTS.items():
        dest = FONT_DIR / name
        if not dest.exists() or dest.stat().st_size < 10_000:
            print(f"fetching {name}")
            req = urllib.request.Request(url, headers={"User-Agent": "cairo-index-build"})
            with urllib.request.urlopen(req, timeout=60) as resp:
                dest.write_bytes(resp.read())


def data_uri(path: Path, mime: str) -> str:
    return f"data:{mime};base64,{base64.b64encode(path.read_bytes()).decode('ascii')}"


def find_browser() -> str:
    env = os.environ.get("CHROME_PATH")
    candidates = [
        env,
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
        "/usr/bin/google-chrome",
        "/usr/bin/google-chrome-stable",
        "/usr/bin/chromium",
        "/usr/bin/chromium-browser",
        shutil.which("chrome"),
        shutil.which("chromium"),
        shutil.which("google-chrome"),
    ]
    for candidate in candidates:
        if candidate and Path(candidate).exists():
            return str(candidate)
    raise SystemExit("No Chrome/Edge binary found. Set CHROME_PATH.")


def font_css() -> str:
    faces = [
        ("Space Grotesk", "SpaceGrotesk.ttf", "300 700"),
        ("IBM Plex Mono", "IBMPlexMono-Regular.ttf", "400"),
        ("IBM Plex Mono", "IBMPlexMono-Medium.ttf", "500"),
        ("IBM Plex Sans Arabic", "IBMPlexSansArabic-Regular.ttf", "400"),
        ("IBM Plex Sans Arabic", "IBMPlexSansArabic-Bold.ttf", "700"),
    ]
    rules = []
    for family, filename, weight in faces:
        uri = data_uri(FONT_DIR / filename, "font/ttf")
        rules.append(
            "@font-face{font-family:'%s';src:url(%s) format('truetype');"
            "font-weight:%s;font-style:normal;font-display:block}"
            % (family, uri, weight)
        )
    return "\n".join(rules)


THEME_TOKENS = {
    "dark": {
        "bg": "#0B0D10",
        "fg": "#F2EDE2",
        "muted": "#9BA2AF",
        "grid": "rgba(242,237,226,0.055)",
        "grid_strong": "rgba(242,237,226,0.11)",
        "rule": "rgba(242,237,226,0.22)",
        "cobalt": "#3E5BFF",
        "cobalt_text": "#738BFF",
        "vermilion": "#FF5A2E",
        "shadow": "rgba(0,0,0,0.62)",
        "guide": "rgba(242,237,226,0.16)",
        "seal_back": "rgba(255,255,255,0.035)",
    },
    "light": {
        "bg": "#F3EEE3",
        "fg": "#111419",
        "muted": "#5C6068",
        "grid": "rgba(17,20,25,0.06)",
        "grid_strong": "rgba(17,20,25,0.13)",
        "rule": "rgba(17,20,25,0.24)",
        "cobalt": "#1F3BE0",
        "cobalt_text": "#1B35D6",
        "vermilion": "#C93410",
        "shadow": "rgba(27,22,14,0.28)",
        "guide": "rgba(17,20,25,0.18)",
        "seal_back": "rgba(17,20,25,0.03)",
    },
}


def html_for(theme: str, fonts_css: str, seal_uri: str) -> str:
    t = THEME_TOKENS[theme]
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<style>
{fonts_css}
:root {{
  --bg: {t['bg']};
  --fg: {t['fg']};
  --muted: {t['muted']};
  --grid: {t['grid']};
  --grid-strong: {t['grid_strong']};
  --rule: {t['rule']};
  --cobalt: {t['cobalt']};
  --cobalt-text: {t['cobalt_text']};
  --vermilion: {t['vermilion']};
  --shadow: {t['shadow']};
  --guide: {t['guide']};
  --seal-back: {t['seal_back']};
}}
* {{ box-sizing: border-box; }}
html, body {{ margin: 0; padding: 0; background: var(--bg); }}
.board {{
  position: relative; width: {BOARD_W}px; height: {BOARD_H}px; overflow: hidden;
  background: var(--bg); color: var(--fg);
  font-family: 'Space Grotesk', sans-serif;
}}
.grid {{
  position: absolute; inset: 0;
  background-image:
    linear-gradient(var(--grid) 1px, transparent 1px),
    linear-gradient(90deg, var(--grid) 1px, transparent 1px);
  background-size: 48px 48px; background-position: -1px -1px;
}}
.grid-fade {{
  position: absolute; inset: 0;
  background: linear-gradient(90deg, transparent 0%, transparent 60%, var(--bg) 100%);
  opacity: .35;
}}
.vline {{ position: absolute; top: 74px; bottom: 74px; width: 1px; background: var(--rule); }}
.vline.v-div {{ left: 904px; background: var(--guide); }}
.vline.v-left {{ left: 56px; opacity: .55; }}
.vline.v-right {{ left: 1384px; opacity: .55; }}

.topline {{
  position: absolute; left: 56px; right: 56px; top: 36px;
  display: flex; align-items: center; justify-content: space-between;
  font-family: 'IBM Plex Mono', monospace; text-transform: uppercase;
}}
.brand {{
  display: flex; align-items: center; gap: 12px;
  font-size: 16.5px; font-weight: 500; letter-spacing: .17em;
}}
.brand .mark {{ width: 10px; height: 10px; background: var(--vermilion); display: inline-block; }}
.brand .dim {{ color: var(--muted); }}
.topmeta {{
  font-size: 14.5px; letter-spacing: .13em; color: var(--muted);
  display: flex; align-items: center; gap: 10px;
}}
.topmeta .ar {{
  font-family: 'IBM Plex Sans Arabic', sans-serif; font-weight: 700;
  font-size: 18px; letter-spacing: 0; color: var(--fg);
}}
.toprule {{ position: absolute; left: 56px; right: 56px; top: 74px; height: 1px; background: var(--rule); }}
.botrule {{ position: absolute; left: 56px; right: 56px; top: 736px; height: 1px; background: var(--rule); }}

.left {{
  position: absolute; left: 56px; top: 108px; width: 804px; height: 612px;
}}
.kicker {{
  display: flex; align-items: baseline; gap: 16px;
  font-family: 'IBM Plex Sans Arabic', 'IBM Plex Mono', sans-serif;
  color: var(--vermilion); font-weight: 700; font-size: 27px; line-height: 1;
}}
.kicker .lat {{
  font-family: 'IBM Plex Mono', monospace; font-weight: 500; font-size: 15.5px;
  letter-spacing: .18em; color: var(--cobalt-text); direction: ltr;
}}
h1 {{
  margin: 30px 0 0 -8px; padding: 0;
  font-family: 'Space Grotesk', sans-serif; font-weight: 700;
  font-size: 172px; line-height: .79; letter-spacing: -.066em;
  text-transform: uppercase;
}}
h1 span {{ display: block; }}
h1 .last {{ color: var(--cobalt); }}
.midrule {{
  margin-top: 40px; width: 100%; height: 1px; background: var(--rule);
  position: relative;
}}
.midrule::before {{
  content: ''; position: absolute; left: 0; top: -2px; width: 96px; height: 5px;
  background: var(--vermilion);
}}
.lede {{
  margin: 24px 0 0; max-width: 720px;
  font-weight: 500; font-size: 30px; line-height: 1.22; letter-spacing: -.012em;
  color: var(--fg);
}}
.lede .hl {{
  color: var(--cobalt-text);
}}
.facts {{
  position: absolute; left: 0; right: 0; bottom: 0;
  display: flex; gap: 0;
  border-top: 1px solid var(--rule);
  padding-top: 16px;
}}
.fact {{ padding-right: 40px; margin-right: 40px; border-right: 1px solid var(--rule); }}
.fact:last-child {{ border-right: 0; margin-right: 0; padding-right: 0; }}
.fact .k {{
  display: block; font-family: 'IBM Plex Mono', monospace; font-size: 13.5px;
  letter-spacing: .18em; color: var(--muted); margin-bottom: 5px;
}}
.fact .v {{ display: block; font-size: 22.5px; font-weight: 500; letter-spacing: -.01em; white-space: nowrap; }}

.right {{
  position: absolute; left: 904px; top: 74px; width: 480px; height: 662px;
}}
.guides {{ position: absolute; left: 0; top: 0; width: 480px; height: 600px; overflow: visible; }}
.seal-wrap {{
  position: absolute; left: 50%; top: 16px; width: 520px; height: 520px;
  margin-left: -260px;
}}
.seal-shadow {{
  position: absolute; left: 105px; right: 105px; bottom: 94px; height: 52px;
  background: radial-gradient(ellipse at center, var(--shadow) 0%, transparent 70%);
  filter: blur(10px);
}}
.seal {{ position: relative; width: 520px; height: 520px; display: block; }}
.caption {{
  position: absolute; left: 24px; right: 4px; bottom: 4px;
  display: flex; gap: 14px; align-items: flex-start;
  font-family: 'IBM Plex Mono', monospace; font-size: 13.5px; line-height: 1.5;
  letter-spacing: .09em; color: var(--muted); text-transform: uppercase;
}}
.caption .fig {{
  color: var(--vermilion); font-weight: 500; white-space: nowrap;
}}
.caption .cbar {{ width: 1px; align-self: stretch; background: var(--rule); flex: none; }}
.caption .ctext {{ max-width: 360px; }}

.bottombar {{
  position: absolute; left: 56px; right: 56px; top: 753px;
  display: flex; justify-content: space-between; align-items: center;
  font-family: 'IBM Plex Mono', monospace; font-size: 14px; letter-spacing: .14em;
  text-transform: uppercase;
}}
.bottombar .stack {{ color: var(--muted); }}
.bottombar .url {{ color: var(--cobalt-text); font-weight: 500; }}
.bottombar .sep {{ color: var(--vermilion); padding: 0 6px; }}
</style>
</head>
<body>
<div class="board">
  <div class="grid"></div>
  <div class="grid-fade"></div>
  <div class="vline v-left"></div>
  <div class="vline v-div"></div>
  <div class="vline v-right"></div>

  <div class="topline">
    <div class="brand"><span class="mark"></span>The Cairo Index <span class="dim">/ 001</span></div>
    <div class="topmeta"><span>Youssef Hassan</span><span>·</span><span>Cairo, Egypt</span><span>·</span><span class="ar" lang="ar">القاهرة</span></div>
  </div>
  <div class="toprule"></div>

  <div class="left">
    <div class="kicker"><span lang="ar">عربي أولاً</span><span class="lat">/ Arabic-first software</span></div>
    <h1><span class="first">Youssef</span><span class="last">Hassan</span></h1>
    <div class="midrule"></div>
    <p class="lede">Full-stack developer building <span class="hl">Arabic-first software</span> for real Egyptian contexts.</p>
    <div class="facts">
      <div class="fact"><span class="k">Role</span><span class="v">Trainee @ NTG</span></div>
      <div class="fact"><span class="k">Base</span><span class="v">Cairo, Egypt</span></div>
      <div class="fact"><span class="k">Focus</span><span class="v">Arabic-first software</span></div>
    </div>
  </div>

  <div class="right">
    <svg class="guides" viewBox="0 0 480 600" aria-hidden="true">
      <g fill="none" stroke="var(--guide)" stroke-width="1">
        <rect x="72" y="88" width="336" height="336"></rect>
        <rect x="132" y="41" width="336" height="336" transform="rotate(45 300 209)"></rect>
      </g>
      <g stroke="var(--rule)" stroke-width="1">
        <line x1="64" y1="209" x2="112" y2="209"></line>
        <line x1="240" y1="20" x2="240" y2="58"></line>
        <line x1="368" y1="209" x2="416" y2="209"></line>
      </g>
      <g fill="var(--vermilion)">
        <rect x="237" y="15" width="6" height="6"></rect>
        <rect x="365" y="206" width="6" height="6"></rect>
      </g>
    </svg>
    <div class="seal-wrap">
      <div class="seal-shadow"></div>
      <img class="seal" src="{seal_uri}" alt="">
    </div>
    <div class="caption">
      <span class="fig">Fig. 01</span>
      <span class="cbar"></span>
      <span class="ctext">Index Seal — three stacked frames forming a khatam, one mint Y. Scripted in Blender, rendered with Cycles.</span>
    </div>
  </div>

  <div class="botrule"></div>
  <div class="bottombar">
    <div class="stack">Python<span class="sep">/</span>FastAPI<span class="sep">/</span>React<span class="sep">/</span>Spring Boot<span class="sep">/</span>Electron<span class="sep">/</span>Three.js</div>
    <div class="url">github.com/youssef50505</div>
  </div>
</div>
</body>
</html>"""


def render(theme: str, fonts_css: str, seal_uri: str, browser: str, out_png: Path, keep_raw: bool = False) -> None:
    html = html_for(theme, fonts_css, seal_uri)
    with tempfile.TemporaryDirectory(prefix="cairo-index-") as tmp:
        tmp_path = Path(tmp)
        html_path = tmp_path / f"hero-{theme}.html"
        html_path.write_text(html, encoding="utf-8")
        raw_png = tmp_path / f"hero-{theme}-raw.png"
        profile = tmp_path / "profile"
        cmd = [
            browser,
            "--headless=new",
            "--disable-gpu",
            "--hide-scrollbars",
            "--no-first-run",
            "--no-default-browser-check",
            f"--user-data-dir={profile}",
            "--force-device-scale-factor=2",
            f"--window-size={BOARD_W},{BOARD_H}",
            f"--screenshot={raw_png}",
            html_path.as_uri(),
        ]
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
        if not raw_png.exists():
            sys.stderr.write(proc.stdout + "\n" + proc.stderr + "\n")
            raise SystemExit(f"Chrome did not write {raw_png}")
        if keep_raw:
            shutil.copyfile(raw_png, out_png)
            return
        try:
            from PIL import Image
        except ImportError:
            shutil.copyfile(raw_png, out_png)
            print("Pillow not installed: wrote the 2x capture without downscaling")
            return
        img = Image.open(raw_png).convert("RGB")
        img = img.resize((FINAL_W, FINAL_H), Image.LANCZOS)
        img.save(out_png, "PNG", optimize=True)
        print(f"wrote {out_png.relative_to(ROOT)} {img.size}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--theme", choices=["dark", "light", "both"], default="both")
    parser.add_argument("--out-dir", default=str(OUT_DIR))
    args = parser.parse_args()

    if not RENDER.exists():
        raise SystemExit(
            "Missing art/renders/seal-transparent.png. Run:\n"
            "  blender -b -P art/blender/seal.py -- --out art/renders/seal-transparent.png --stl assets/index-seal.stl --res 1600 --samples 96"
        )
    ensure_fonts()
    browser = find_browser()
    fonts_css = font_css()
    seal_uri = data_uri(RENDER, "image/png")
    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    themes = ["dark", "light"] if args.theme == "both" else [args.theme]
    for theme in themes:
        render(theme, fonts_css, seal_uri, browser, out_dir / f"hero-{theme}.png")


if __name__ == "__main__":
    main()
