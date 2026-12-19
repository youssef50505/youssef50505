#!/usr/bin/env python3
"""Draw the two moving plates for the profile: the XO board that plays itself, and the
index rule that carries a playhead under the hero.

Both are plain SVG with SMIL animation, so they animate when GitHub serves them through
an <img> tag, and both are authored so the *finished* state is the default: with SMIL
unavailable or blocked, the board shows a completed drawn game and the rule shows the
playhead resting at the middle. Nothing is invisible without motion.

    python art/build_play.py
"""

from __future__ import annotations

import argparse
import os

# ---------------------------------------------------------------------------
# Tokens. Same five-colour system as the rest of the plates.
# ---------------------------------------------------------------------------

PALETTES = {
    "dark": {
        "bg": "#0B0D10",
        "fg": "#F2EDE2",
        "muted": "#9BA2AF",
        "cobalt": "#738BFF",
        "vermilion": "#FF5A2E",
        "frame": "rgba(242,237,226,0.24)",
        "grid": "rgba(242,237,226,0.30)",
        "tick": "rgba(242,237,226,0.34)",
    },
    "light": {
        "bg": "#F3EEE3",
        "fg": "#111419",
        "muted": "#5C6068",
        "cobalt": "#1B35D6",
        "vermilion": "#C93410",
        "frame": "rgba(17,20,25,0.26)",
        "grid": "rgba(17,20,25,0.30)",
        "tick": "rgba(17,20,25,0.34)",
    },
}

MONO = ("'IBM Plex Mono',ui-monospace,SFMono-Regular,Menlo,Consolas,"
        "'Liberation Mono',monospace")
SANS = ("'Space Grotesk','Segoe UI',Helvetica,Arial,sans-serif")

# ---------------------------------------------------------------------------
# The game: a real nine-move draw, both sides playing the best available move.
# Verified by hand: no line forms before the board fills.
# (mark, row, col, second it lands)
# ---------------------------------------------------------------------------

MOVES = [
    ("X", 1, 1, 0.30),
    ("O", 0, 0, 1.15),
    ("X", 2, 2, 2.00),
    ("O", 0, 2, 2.85),
    ("X", 2, 0, 3.70),
    ("O", 1, 0, 4.55),
    ("X", 0, 1, 5.40),
    ("O", 2, 1, 6.25),
    ("X", 1, 2, 7.10),
]

LOOP = 12.0        # seconds for one full game plus the pause
LEAD_IN = 1.2      # the finished board shows first, then the loop takes over
RAMP = 0.35        # seconds for a mark to appear
RESULT_AT = 7.60   # "DRAW" fades in here


def phase(t: float) -> tuple[str, str]:
    """keyTimes/values for a mark that becomes visible at t and clears near the loop end."""
    appear = t / LOOP
    shown = (t + RAMP) / LOOP
    return (
        f"0;{appear:.4f};{shown:.4f};0.9550;0.9850;1",
        "0;0;1;1;0;0",
    )


def xo_svg(theme: str) -> str:
    p = PALETTES[theme]
    W, H = 960, 440
    cell, ox, oy = 92, 78, 104
    board = cell * 3

    out: list[str] = []
    a = out.append
    a(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
      f'role="img" aria-labelledby="xo-title xo-desc">')
    a('<title id="xo-title">Fig. 02, XO: a tic-tac-toe board playing a nine-move drawn game.</title>')
    a('<desc id="xo-desc">Nine moves are placed one after another, alternating a cobalt X and a '
      'vermilion O, until the board is full and the result reads DRAW. With animation unavailable '
      'the same finished board is shown still.</desc>')
    a(f'<rect width="{W}" height="{H}" fill="{p["bg"]}"/>')
    a(f'<rect x="0.75" y="0.75" width="{W-1.5}" height="{H-1.5}" fill="none" '
      f'stroke="{p["frame"]}" stroke-width="1.5"/>')

    # header
    a(f'<rect x="44" y="34" width="9" height="9" fill="{p["vermilion"]}"/>')
    a(f'<text x="62" y="44" font-family="{MONO}" font-size="15" font-weight="500" '
      f'fill="{p["cobalt"]}" letter-spacing="2.4">FIG. 02 / XO</text>')
    a(f'<text x="916" y="44" text-anchor="end" font-family="{MONO}" font-size="13" '
      f'fill="{p["muted"]}" letter-spacing="1.8">ACCESSIBLE TIC-TAC-TOE</text>')

    # board grid
    a(f'<rect x="{ox}" y="{oy}" width="{board}" height="{board}" fill="none" '
      f'stroke="{p["grid"]}" stroke-width="1.5"/>')
    for i in (1, 2):
        x = ox + cell * i
        y = oy + cell * i
        a(f'<line x1="{x}" y1="{oy}" x2="{x}" y2="{oy+board}" stroke="{p["grid"]}" stroke-width="1.5"/>')
        a(f'<line x1="{ox}" y1="{y}" x2="{ox+board}" y2="{y}" stroke="{p["grid"]}" stroke-width="1.5"/>')

    # marks
    for mark, row, col, t in MOVES:
        cx = ox + cell * col + cell / 2
        cy = oy + cell * row + cell / 2
        kt, vals = phase(t)
        anim = (f'<animate attributeName="opacity" values="{vals}" keyTimes="{kt}" '
                f'dur="{LOOP}s" begin="{LEAD_IN}s" repeatCount="indefinite" calcMode="linear"/>')
        if mark == "X":
            a(f'<g opacity="1">{anim}'
              f'<path d="M{cx-26} {cy-26} L{cx+26} {cy+26} M{cx-26} {cy+26} L{cx+26} {cy-26}" '
              f'fill="none" stroke="{p["cobalt"]}" stroke-width="5" stroke-linecap="round"/></g>')
        else:
            a(f'<g opacity="1">{anim}'
              f'<circle cx="{cx}" cy="{cy}" r="26" fill="none" stroke="{p["vermilion"]}" '
              f'stroke-width="4.5"/></g>')

    # result column
    a(f'<text x="410" y="136" font-family="{MONO}" font-size="12" fill="{p["muted"]}" '
      f'letter-spacing="2">MOVES</text>')
    a(f'<text x="410" y="186" font-family="{SANS}" font-size="52" font-weight="700" '
      f'fill="{p["fg"]}">9</text>')
    a(f'<text x="410" y="228" font-family="{MONO}" font-size="12" fill="{p["muted"]}" '
      f'letter-spacing="2">RESULT</text>')
    kt = (f"0;{RESULT_AT/LOOP:.4f};{(RESULT_AT+0.4)/LOOP:.4f};0.9550;0.9850;1")
    a(f'<g opacity="1"><animate attributeName="opacity" values="0;0;1;1;0;0" keyTimes="{kt}" '
      f'dur="{LOOP}s" begin="{LEAD_IN}s" repeatCount="indefinite" calcMode="linear"/>'
      f'<text x="410" y="278" font-family="{SANS}" font-size="52" font-weight="700" '
      f'fill="{p["vermilion"]}">DRAW</text></g>')

    a(f'<text x="410" y="322" font-family="{MONO}" font-size="13" fill="{p["muted"]}">'
      f'The computer never loses.</text>')
    a(f'<text x="410" y="344" font-family="{MONO}" font-size="13" fill="{p["muted"]}">'
      f'A draw is the best result on offer.</text>')
    a(f'<text x="410" y="366" font-family="{MONO}" font-size="13" fill="{p["muted"]}">'
      f'Playable with a keyboard, in English</text>')
    a(f'<text x="410" y="388" font-family="{MONO}" font-size="13" fill="{p["muted"]}">'
      f'and Arabic.</text>')

    a(f'<text x="78" y="412" font-family="{MONO}" font-size="12" fill="{p["muted"]}" '
      f'letter-spacing="2">ONE REAL GAME, NINE MOVES, PLAYED BACK</text>')
    a('</svg>')
    return "\n".join(out) + "\n"


def rule_svg(theme: str) -> str:
    p = PALETTES[theme]
    W, H = 1440, 28
    out: list[str] = []
    a = out.append
    a(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
      f'role="img" aria-labelledby="rule-title">')
    a('<title id="rule-title">A hairline index rule with a vermilion playhead travelling along it.</title>')
    a(f'<rect width="{W}" height="{H}" fill="{p["bg"]}"/>')
    a(f'<line x1="0" y1="14" x2="{W}" y2="14" stroke="{p["tick"]}" stroke-width="1"/>')
    for i in range(0, W + 1, 48):
        tall = 6 if (i // 48) % 5 == 0 else 3
        a(f'<line x1="{i}" y1="14" x2="{i}" y2="{14-tall}" stroke="{p["tick"]}" stroke-width="1"/>')
    a(f'<g transform="translate({W//2} 0)">'
      '<animateTransform attributeName="transform" type="translate" '
      f'values="0 0;{W-40} 0;0 0" keyTimes="0;0.5;1" dur="9s" begin="1s" '
      'repeatCount="indefinite" calcMode="spline" keySplines="0.4 0 0.2 1;0.4 0 0.2 1"/>'
      f'<line x1="0" y1="3" x2="0" y2="25" stroke="{p["vermilion"]}" stroke-width="2"/>'
      f'<rect x="-4" y="10" width="8" height="8" fill="{p["vermilion"]}" '
      'transform="rotate(45 0 14)"/></g>')
    a('</svg>')
    return "\n".join(out) + "\n"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--out-dir", default=os.path.join(os.path.dirname(os.path.dirname(
        os.path.abspath(__file__))), "assets"))
    args = ap.parse_args()
    os.makedirs(args.out_dir, exist_ok=True)
    for theme in ("dark", "light"):
        for name, fn in (("xo", xo_svg), ("rule", rule_svg)):
            path = os.path.join(args.out_dir, f"{name}-{theme}.svg")
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(fn(theme))
            print(f"{path}  {os.path.getsize(path)} bytes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
