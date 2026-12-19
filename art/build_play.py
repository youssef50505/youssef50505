#!/usr/bin/env python3
"""Draw the moving plates for the profile.

Every plate is plain SVG with SMIL animation, so it animates when GitHub serves
it through an <img> tag, and every plate is authored so its *finished* state is
the attribute default: with SMIL unavailable or blocked, the reader sees the
completed plate, never an empty frame.

    python art/build_play.py

Plates
  rule-*      the index rule that carries a playhead under the hero
  typed-*     the hero line that writes itself
  xo-*        a real nine-move drawn game, played back
  tafqeet-*   a pound amount writing itself in Arabic words
  matn-*      four spellings of a word folding into one
  quiz-*      one question from the Spring Boot bank, answered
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
        "dim": "#6E7583",
        "cobalt": "#738BFF",
        "vermilion": "#FF5A2E",
        "mint": "#9FE8C8",
        "frame": "rgba(242,237,226,0.24)",
        "grid": "rgba(242,237,226,0.30)",
        "tick": "rgba(242,237,226,0.34)",
        "panel": "rgba(242,237,226,0.05)",
    },
    "light": {
        "bg": "#F3EEE3",
        "fg": "#111419",
        "muted": "#5C6068",
        "dim": "#8A8F98",
        "cobalt": "#1B35D6",
        "vermilion": "#C93410",
        "mint": "#2E8F6A",
        "frame": "rgba(17,20,25,0.26)",
        "grid": "rgba(17,20,25,0.30)",
        "tick": "rgba(17,20,25,0.34)",
        "panel": "rgba(17,20,25,0.04)",
    },
}

MONO = ("'IBM Plex Mono',ui-monospace,SFMono-Regular,Menlo,Consolas,"
        "'Liberation Mono',monospace")
SANS = ("'Space Grotesk','Segoe UI',Helvetica,Arial,sans-serif")
ARABIC = ("'IBM Plex Sans Arabic','Noto Naskh Arabic','Noto Sans Arabic',"
          "'Segoe UI','Geeza Pro',Tahoma,sans-serif")


def header(p: dict, w: int, fig: str, left: str, right: str) -> list[str]:
    """The small index header every plate carries: a signal square and a label."""
    out = [f'<rect x="44" y="34" width="9" height="9" fill="{p["vermilion"]}"/>',
           f'<text x="62" y="44" font-family="{MONO}" font-size="15" font-weight="500" '
           f'fill="{p["cobalt"]}" letter-spacing="2.4">{fig} / {left}</text>']
    if right:
        out.append(f'<text x="{w-44}" y="44" text-anchor="end" font-family="{MONO}" '
                   f'font-size="13" fill="{p["muted"]}" letter-spacing="1.8">{right}</text>')
    return out


def frame(p: dict, w: int, h: int) -> list[str]:
    return [f'<rect width="{w}" height="{h}" fill="{p["bg"]}"/>',
            f'<rect x="0.75" y="0.75" width="{w-1.5}" height="{h-1.5}" fill="none" '
            f'stroke="{p["frame"]}" stroke-width="1.5"/>']


# ---------------------------------------------------------------------------
# 1. The index rule: a hairline with one playhead travelling it.
# ---------------------------------------------------------------------------

def rule_svg(theme: str) -> str:
    p = PALETTES[theme]
    W, H = 1440, 28
    span = W - 120
    out: list[str] = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" '
                      f'width="{W}" height="{H}" role="img" aria-labelledby="rule-title">',
                      '<title id="rule-title">A hairline index rule with a vermilion playhead '
                      'travelling along it.</title>']
    out += frame(p, W, H)
    out.append(f'<line x1="0" y1="14" x2="{W}" y2="14" stroke="{p["tick"]}" stroke-width="1"/>')
    for i in range(0, W + 1, 48):
        tall = 6 if (i // 48) % 5 == 0 else 3
        out.append(f'<line x1="{i}" y1="14" x2="{i}" y2="{14-tall}" stroke="{p["tick"]}" '
                   f'stroke-width="1"/>')
    # The playhead rests at the middle; the animation walks it slowly out and back.
    out.append(f'<g transform="translate({W//2} 0)">'
               '<animateTransform attributeName="transform" type="translate" '
               f'values="0 0;{span//2} 0;0 0" keyTimes="0;0.5;1" dur="18s" begin="1s" '
               'repeatCount="indefinite" calcMode="spline" '
               'keySplines="0.42 0 0.28 1;0.42 0 0.28 1"/>'
               f'<line x1="0" y1="3" x2="0" y2="25" stroke="{p["vermilion"]}" stroke-width="2"/>'
               f'<rect x="-4" y="10" width="8" height="8" fill="{p["vermilion"]}" '
               'transform="rotate(45 0 14)"/></g>')
    out.append('</svg>')
    return "\n".join(out) + "\n"


# ---------------------------------------------------------------------------
# 2. The typed line: the hero sentence writes itself once, then holds.
# ---------------------------------------------------------------------------

# Character widths of the hero line, measured in headless Chrome at 42 px in
# the fallback face of the stack above (Arial / Helvetica metrics). The clip
# only has to keep pace with the letters, so a few pixels of drift in another
# face costs nothing: its last step is the full content width of the plate.
TYPED_LINE = "Arabic-first software, built in Cairo."
TYPED_CUM = [30.3, 46.7, 70.0, 95.7, 107.4, 130.7, 144.7, 158.7, 170.4, 186.7,
             210.1, 224.0, 235.7, 259.1, 284.7, 298.7, 312.7, 345.4, 368.7, 385.1,
             408.4, 420.1, 431.8, 457.4, 483.1, 494.8, 506.4, 520.4, 532.1, 543.7,
             569.4, 581.1, 611.4, 634.8, 646.4, 662.8, 688.4, 700.1]


def typed_svg(theme: str) -> str:
    p = PALETTES[theme]
    W, H = 1440, 148
    line = TYPED_LINE
    size = 42
    x0 = 44
    full = W - 2 * x0          # the clip's finished width: the whole content box

    # One step per letter, with a beat of extra pause after punctuation and
    # spaces, so the line reads as written rather than printed.
    times, t = [], 0.0
    for ch in line:
        t += 0.105
        if ch in ",.":
            t += 0.24
        elif ch == " ":
            t += 0.05
        times.append(t)
    dur = t + 0.6

    key_times = ["0"] + [f"{v / dur:.4f}" for v in times] + ["1"]
    values = ["0"] + [f"{v:.0f}" for v in TYPED_CUM] + [f"{full:.0f}"]

    out: list[str] = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" '
                      f'width="{W}" height="{H}" role="img" aria-labelledby="typed-title typed-desc">',
                      '<title id="typed-title">A line of the profile that writes itself.</title>',
                      '<desc id="typed-desc">The sentence reads: Arabic-first software, built in '
                      'Cairo. It is written out one letter at a time, once, and then stays. With '
                      'animation unavailable the whole sentence is already there.</desc>']
    out += frame(p, W, H)
    out += header(p, W, "FIG. 02", "LIVE TYPE", "WRITTEN ONCE, THEN STILL")
    out.append(f'<clipPath id="ty"><rect x="{x0}" y="62" width="{full}" height="58">'
               f'<animate attributeName="width" values="{";".join(values)}" '
               f'keyTimes="{";".join(key_times)}" dur="{dur:.2f}s" begin="0s" '
               'fill="freeze" calcMode="discrete"/></rect></clipPath>')
    out.append('<g clip-path="url(#ty)">'
               f'<text x="{x0}" y="106" font-family="{SANS}" font-size="{size}" '
               f'font-weight="700" fill="{p["fg"]}" letter-spacing="-0.5">{line}</text></g>')
    out.append('</svg>')
    return "\n".join(out) + "\n"


# ---------------------------------------------------------------------------
# 3. XO: a real nine-move draw, played back slowly.
# ---------------------------------------------------------------------------

MOVES = [
    ("X", 1, 1),
    ("O", 0, 0),
    ("X", 2, 2),
    ("O", 0, 2),
    ("X", 2, 0),
    ("O", 1, 0),
    ("X", 0, 1),
    ("O", 2, 1),
    ("X", 1, 2),
]

XO_LOOP = 19.0
XO_LEAD = 1.4      # the finished board shows first, then the loop takes over
XO_STEP = 1.25     # seconds between marks
XO_RAMP = 0.55     # a mark fades in over this long
XO_RESULT = 12.4   # DRAW appears here
XO_FADE = 16.6     # the board clears here


def xo_svg(theme: str) -> str:
    p = PALETTES[theme]
    W, H = 960, 440
    cell, ox, oy = 92, 78, 104
    board = cell * 3

    out: list[str] = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" '
                      f'width="{W}" height="{H}" role="img" aria-labelledby="xo-title xo-desc">',
                      '<title id="xo-title">Fig. 03, XO: a tic-tac-toe board playing a nine-move '
                      'drawn game.</title>',
                      '<desc id="xo-desc">Nine moves are placed one after another, alternating a '
                      'cobalt X and a vermilion O, until the board is full and the result reads '
                      'DRAW. With animation unavailable the same finished board is shown still.</desc>']
    out += frame(p, W, H)
    out += header(p, W, "FIG. 03", "XO", "ACCESSIBLE TIC-TAC-TOE")

    out.append(f'<rect x="{ox}" y="{oy}" width="{board}" height="{board}" fill="none" '
               f'stroke="{p["grid"]}" stroke-width="1.5"/>')
    for i in (1, 2):
        xx, yy = ox + cell * i, oy + cell * i
        out.append(f'<line x1="{xx}" y1="{oy}" x2="{xx}" y2="{oy+board}" stroke="{p["grid"]}" '
                   'stroke-width="1.5"/>')
        out.append(f'<line x1="{ox}" y1="{yy}" x2="{ox+board}" y2="{yy}" stroke="{p["grid"]}" '
                   'stroke-width="1.5"/>')

    for i, (mark, row, col) in enumerate(MOVES):
        t = i * XO_STEP
        cx = ox + cell * col + cell / 2
        cy = oy + cell * row + cell / 2
        kt = (f"0;{t/XO_LOOP:.4f};{(t+XO_RAMP)/XO_LOOP:.4f};"
              f"{XO_FADE/XO_LOOP:.4f};{(XO_FADE+0.9)/XO_LOOP:.4f};1")
        anim = (f'<animate attributeName="opacity" values="0;0;1;1;0;0" keyTimes="{kt}" '
                f'dur="{XO_LOOP}s" begin="{XO_LEAD}s" repeatCount="indefinite" '
                'calcMode="linear"/>')
        if mark == "X":
            out.append(f'<g opacity="1">{anim}'
                       f'<path d="M{cx-26} {cy-26} L{cx+26} {cy+26} M{cx-26} {cy+26} '
                       f'L{cx+26} {cy-26}" fill="none" stroke="{p["cobalt"]}" stroke-width="5" '
                       'stroke-linecap="round"/></g>')
        else:
            out.append(f'<g opacity="1">{anim}'
                       f'<circle cx="{cx}" cy="{cy}" r="26" fill="none" stroke="{p["vermilion"]}" '
                       'stroke-width="4.5"/></g>')

    out.append(f'<text x="410" y="136" font-family="{MONO}" font-size="12" fill="{p["muted"]}" '
               'letter-spacing="2">MOVES</text>')
    out.append(f'<text x="410" y="186" font-family="{SANS}" font-size="52" font-weight="700" '
               f'fill="{p["fg"]}">9</text>')
    out.append(f'<text x="410" y="228" font-family="{MONO}" font-size="12" fill="{p["muted"]}" '
               'letter-spacing="2">RESULT</text>')
    kt = (f"0;{XO_RESULT/XO_LOOP:.4f};{(XO_RESULT+0.6)/XO_LOOP:.4f};"
          f"{XO_FADE/XO_LOOP:.4f};{(XO_FADE+0.9)/XO_LOOP:.4f};1")
    out.append(f'<g opacity="1"><animate attributeName="opacity" values="0;0;1;1;0;0" '
               f'keyTimes="{kt}" dur="{XO_LOOP}s" begin="{XO_LEAD}s" repeatCount="indefinite" '
               'calcMode="linear"/>'
               f'<text x="410" y="278" font-family="{SANS}" font-size="52" font-weight="700" '
               f'fill="{p["vermilion"]}">DRAW</text></g>')
    for i, s in enumerate(["The computer never loses.",
                           "A draw is the best result on offer.",
                           "Playable with a keyboard, in English",
                           "and Arabic."]):
        out.append(f'<text x="410" y="{322 + i*22}" font-family="{MONO}" font-size="13" '
                   f'fill="{p["muted"]}">{s}</text>')
    out.append(f'<text x="78" y="412" font-family="{MONO}" font-size="12" fill="{p["muted"]}" '
               'letter-spacing="2">ONE REAL GAME, NINE MOVES, PLAYED BACK</text>')
    out.append('</svg>')
    return "\n".join(out) + "\n"


# ---------------------------------------------------------------------------
# 4. Tafqeet: the amount is written into Arabic words, right to left.
# ---------------------------------------------------------------------------

TAFQEET_LINES = [
    "فقط ألف ومائتان وخمسون جنيهاً مصرياً",
    "وخمسة وسبعون قرشاً لا غير",
]
TAF_LOOP = 22.0
TAF_HOLD_END = 19.4
TAF_FADE = 0.9


def _arabic_width(text: str, size: float) -> float:
    """Rough advance width of an Arabic line; only used to size a wipe."""
    total = 0.0
    for ch in text:
        if ch == " ":
            total += 0.26
        elif ch in "اًأإآ":
            total += 0.36
        elif ch in ".,،":
            total += 0.24
        else:
            total += 0.52
    return total * size


def tafqeet_svg(theme: str) -> str:
    p = PALETTES[theme]
    W, H = 960, 440
    right = 908
    size = 29

    out: list[str] = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" '
                      f'width="{W}" height="{H}" role="img" aria-labelledby="taf-title taf-desc">',
                      '<title id="taf-title">Fig. 04, Tafqeet: a pound amount written out in '
                      'Arabic words.</title>',
                      '<desc id="taf-desc">The amount 1,250.75 is written out in Arabic words, '
                      'right to left, the way a cheque is filled in: one thousand two hundred '
                      'and fifty Egyptian pounds and seventy-five piastres, and nothing else. '
                      'With animation unavailable the finished sentence is shown still.</desc>']
    out += frame(p, W, H)
    out += header(p, W, "FIG. 04", "TAFQEET", "A CHEQUE, IN WORDS")

    # The amount as it is typed on the left.
    out.append(f'<text x="44" y="104" font-family="{MONO}" font-size="12" fill="{p["muted"]}" '
               'letter-spacing="2">AMOUNT</text>')
    out.append(f'<text x="44" y="152" font-family="{MONO}" font-size="40" font-weight="500" '
               f'fill="{p["fg"]}">1,250.75</text>')
    out.append(f'<text x="44" y="178" font-family="{MONO}" font-size="13" fill="{p["muted"]}" '
               'letter-spacing="2">EGP</text>')
    out.append(f'<line x1="44" y1="196" x2="352" y2="196" stroke="{p["tick"]}" stroke-width="1"/>')
    out.append(f'<text x="44" y="222" font-family="{MONO}" font-size="12" fill="{p["muted"]}">'
               'Figures above, words below.</text>')
    out.append(f'<text x="44" y="242" font-family="{MONO}" font-size="12" fill="{p["muted"]}">'
               'A wrong word voids the paper.</text>')

    # The words, written right to left, one line at a time.
    t0 = 1.2
    for i, line in enumerate(TAFQEET_LINES):
        y = 128 + i * 52
        wid = _arabic_width(line, size)
        start = t0 + i * 2.9
        dur = 2.5
        left = right - wid
        kt = (f"0;{start/TAF_LOOP:.4f};{(start+dur)/TAF_LOOP:.4f};"
              f"{TAF_HOLD_END/TAF_LOOP:.4f};{(TAF_HOLD_END+TAF_FADE)/TAF_LOOP:.4f};1")
        out.append(f'<clipPath id="tf{i}"><rect x="{left:.0f}" y="{y-34}" width="{wid:.0f}" '
                   'height="46">'
                   f'<animate attributeName="width" values="0;0;{wid:.0f};{wid:.0f};0;0" '
                   f'keyTimes="{kt}" dur="{TAF_LOOP}s" begin="0s" repeatCount="indefinite" '
                   'calcMode="linear"/>'
                   f'<animate attributeName="x" values="{right};{right};{left:.0f};{left:.0f};'
                   f'{right};{right}" keyTimes="{kt}" dur="{TAF_LOOP}s" begin="0s" '
                   'repeatCount="indefinite" calcMode="linear"/></rect></clipPath>')
        out.append(f'<g clip-path="url(#tf{i})">'
                   f'<text x="{right}" y="{y}" text-anchor="end" font-family="{ARABIC}" '
                   f'font-size="{size}" fill="{p["fg"]}">{line}</text></g>')
        # The nib: a thin vermilion rule that travels with the writing edge.
        ny = y - 26
        out.append(f'<g opacity="0">'
                   f'<animate attributeName="opacity" values="0;0;1;1;0;0" keyTimes="{kt}" '
                   f'dur="{TAF_LOOP}s" begin="0s" repeatCount="indefinite" calcMode="linear"/>'
                   '<animateTransform attributeName="transform" type="translate" '
                   f'values="{right} {ny};{right} {ny};{left:.0f} {ny};{left:.0f} {ny};'
                   f'{right} {ny};{right} {ny}" '
                   f'keyTimes="{kt}" dur="{TAF_LOOP}s" begin="0s" repeatCount="indefinite" '
                   'calcMode="linear"/>'
                   f'<line x1="0" y1="0" x2="0" y2="36" stroke="{p["vermilion"]}" '
                   'stroke-width="2"/></g>')

    out.append(f'<text x="{right}" y="292" text-anchor="end" font-family="{MONO}" font-size="12" '
               f'fill="{p["muted"]}" letter-spacing="2">1,250.75 EGP, IN WORDS</text>')
    out.append(f'<line x1="44" y1="318" x2="{right}" y2="318" stroke="{p["tick"]}" '
               'stroke-width="1"/>')
    out.append(f'<text x="44" y="348" font-family="{MONO}" font-size="12" fill="{p["muted"]}">'
               'Arabic-Indic and Persian digits, the Arabic decimal mark, and every</text>')
    out.append(f'<text x="44" y="368" font-family="{MONO}" font-size="12" fill="{p["muted"]}">'
               'separator a clerk might type all read as the same amount.</text>')
    out.append(f'<text x="44" y="396" font-family="{MONO}" font-size="12" fill="{p["muted"]}">'
               'What it cannot read, it refuses with a coded message.</text>')
    out.append(f'<text x="44" y="416" font-family="{MONO}" font-size="11" fill="{p["dim"]}" '
               'letter-spacing="1.6">OUTPUT FROM THE APP ITSELF, NOT A MOCK-UP</text>')
    out.append('</svg>')
    return "\n".join(out) + "\n"


# ---------------------------------------------------------------------------
# 5. Matn: four spellings of a word fold into one canonical form.
# ---------------------------------------------------------------------------

MATN_ROWS = [
    ("HARAKAT", "مُحَمَّدٌ", "محمد"),
    ("TATWEEL", "محـــمد", "محمد"),
    ("TA MARBUTA", "مدرسة", "مدرسه"),
    ("ALEF SEATS", "أحمد إبراهيم آدم ٱلله", "احمد ابراهيم ادم الله"),
]
MATN_LOOP = 22.0
MATN_STEP = 1.15
MATN_FADE = 19.0


def matn_svg(theme: str) -> str:
    p = PALETTES[theme]
    W, H = 960, 440
    out: list[str] = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" '
                      f'width="{W}" height="{H}" role="img" aria-labelledby="matn-title matn-desc">',
                      '<title id="matn-title">Fig. 05, Matn: four spellings of a word folding '
                      'into one canonical form.</title>',
                      '<desc id="matn-desc">Each row shows a word as it is actually written, the '
                      'rule that rewrites it, and the single canonical form it becomes. With '
                      'animation unavailable all four rows are shown complete.</desc>']
    out += frame(p, W, H)
    out += header(p, W, "FIG. 05", "MATN", "TEN RULES, ONE FORM")

    out.append(f'<text x="44" y="92" font-family="{MONO}" font-size="12" fill="{p["muted"]}" '
               'letter-spacing="2">RULE</text>')
    out.append(f'<text x="470" y="92" text-anchor="end" font-family="{MONO}" font-size="12" '
               f'fill="{p["muted"]}" letter-spacing="2">AS WRITTEN</text>')
    out.append(f'<text x="908" y="92" text-anchor="end" font-family="{MONO}" font-size="12" '
               f'fill="{p["muted"]}" letter-spacing="2">CANONICAL</text>')
    out.append(f'<line x1="44" y1="102" x2="908" y2="102" stroke="{p["tick"]}" stroke-width="1"/>')

    for i, (rule, raw, canon) in enumerate(MATN_ROWS):
        y = 148 + i * 62
        t = 0.6 + i * MATN_STEP
        size = 19 if len(raw) > 14 else 23
        kt = (f"0;{t/MATN_LOOP:.4f};{(t+0.45)/MATN_LOOP:.4f};"
              f"{MATN_FADE/MATN_LOOP:.4f};{(MATN_FADE+0.8)/MATN_LOOP:.4f};1")
        out.append(f'<text x="44" y="{y}" font-family="{MONO}" font-size="11" fill="{p["muted"]}" '
                   f'letter-spacing="1.8">{rule}</text>')
        out.append(f'<text x="470" y="{y}" text-anchor="end" font-family="{ARABIC}" '
                   f'font-size="{size}" fill="{p["muted"]}">{raw}</text>')
        # The arrow draws itself, then the canonical form fades in after it.
        out.append(f'<g opacity="1"><animate attributeName="opacity" values="0.25;0.25;1;1;0.25;0.25" '
                   f'keyTimes="{kt}" dur="{MATN_LOOP}s" begin="0s" repeatCount="indefinite" '
                   'calcMode="linear"/>'
                   f'<line x1="500" y1="{y-8}" x2="556" y2="{y-8}" stroke="{p["vermilion"]}" '
                   'stroke-width="1.5"/>'
                   f'<path d="M550 {y-13} L557 {y-8} L550 {y-3}" fill="none" '
                   f'stroke="{p["vermilion"]}" stroke-width="1.5"/></g>')
        out.append(f'<g opacity="1"><animate attributeName="opacity" values="0;0;1;1;0;0" '
                   f'keyTimes="{kt}" dur="{MATN_LOOP}s" begin="0s" repeatCount="indefinite" '
                   'calcMode="linear"/>'
                   f'<text x="908" y="{y}" text-anchor="end" font-family="{ARABIC}" '
                   f'font-size="{size}" fill="{p["fg"]}">{canon}</text></g>')
        out.append(f'<line x1="44" y1="{y+20}" x2="908" y2="{y+20}" stroke="{p["tick"]}" '
                   'stroke-width="0.5" opacity="0.5"/>')

    out.append(f'<text x="44" y="398" font-family="{MONO}" font-size="12" fill="{p["muted"]}">'
               'Ten independent rules, applied in the order the caller chooses. Display keeps the '
               'spelling;</text>')
    out.append(f'<text x="44" y="418" font-family="{MONO}" font-size="12" fill="{p["muted"]}">'
               'the index folds it. Each rule has a test in the suite.</text>')
    out.append('</svg>')
    return "\n".join(out) + "\n"


# ---------------------------------------------------------------------------
# 6. Quiz: one question from the Spring Boot bank, answered.
# ---------------------------------------------------------------------------

QUIZ_Q = [
    "What is the primary purpose of the",
    "@SpringBootApplication annotation in a",
    "Spring Boot application?",
]
QUIZ_OPTS = [
    ("A", "To enable auto-configuration and component scanning."),
    ("B", "To define the main class of a Spring Boot application."),
    ("C", "To mark a class as a configuration class."),
    ("D", "All of the above."),
]
QUIZ_LOOP = 22.0
QUIZ_ANSWER = 6.2
QUIZ_FADE = 19.4


def quiz_svg(theme: str) -> str:
    p = PALETTES[theme]
    W, H = 960, 440
    out: list[str] = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" '
                      f'width="{W}" height="{H}" role="img" aria-labelledby="quiz-title quiz-desc">',
                      '<title id="quiz-title">Fig. 06, one question from the Spring Boot bank, '
                      'answered.</title>',
                      '<desc id="quiz-desc">A question about the SpringBootApplication annotation '
                      'with four options; the correct option, D, is marked, and the Arabic '
                      'explanation follows. With animation unavailable the answer is already '
                      'marked.</desc>']
    out += frame(p, W, H)
    out += header(p, W, "FIG. 06", "QUIZ", "QUESTION 1 OF 248")

    out.append(f'<text x="44" y="92" font-family="{MONO}" font-size="12" fill="{p["muted"]}" '
               'letter-spacing="2">SPRING BOOT QUESTION BANK</text>')
    for i, line in enumerate(QUIZ_Q):
        out.append(f'<text x="44" y="{124 + i*24}" font-family="{MONO}" font-size="15" '
                   f'fill="{p["fg"]}">{line}</text>')

    # Options: a calm stagger, then D takes the mark.
    for i, (letter, text) in enumerate(QUIZ_OPTS):
        y = 206 + i * 32
        t = 1.0 + i * 0.45
        kt = (f"0;{t/QUIZ_LOOP:.4f};{(t+0.5)/QUIZ_LOOP:.4f};"
              f"{QUIZ_FADE/QUIZ_LOOP:.4f};{(QUIZ_FADE+0.8)/QUIZ_LOOP:.4f};1")
        correct = letter == "D"
        out.append(f'<g opacity="1"><animate attributeName="opacity" values="0;0;1;1;0;0" '
                   f'keyTimes="{kt}" dur="{QUIZ_LOOP}s" begin="0s" repeatCount="indefinite" '
                   'calcMode="linear"/>'
                   f'<text x="44" y="{y}" font-family="{MONO}" font-size="13" '
                   f'fill="{p["mint"] if correct else p["muted"]}">{letter}</text>'
                   f'<text x="72" y="{y}" font-family="{MONO}" font-size="13" '
                   f'fill="{p["fg"] if correct else p["muted"]}">{text}</text></g>')

    # The mark: a mint rule down the left of the correct option, drawn after it.
    kt_a = (f"0;{QUIZ_ANSWER/QUIZ_LOOP:.4f};{(QUIZ_ANSWER+0.6)/QUIZ_LOOP:.4f};"
            f"{QUIZ_FADE/QUIZ_LOOP:.4f};{(QUIZ_FADE+0.8)/QUIZ_LOOP:.4f};1")
    out.append(f'<g opacity="1"><animate attributeName="opacity" values="0;0;1;1;0;0" '
               f'keyTimes="{kt_a}" dur="{QUIZ_LOOP}s" begin="0s" repeatCount="indefinite" '
               'calcMode="linear"/>'
               f'<rect x="30" y="{206 + 3*32 - 15}" width="3" height="20" fill="{p["mint"]}"/></g>')
    out.append(f'<g opacity="1"><animate attributeName="opacity" values="0;0;1;1;0;0" '
               f'keyTimes="{kt_a}" dur="{QUIZ_LOOP}s" begin="0s" repeatCount="indefinite" '
               'calcMode="linear"/>'
               f'<text x="44" y="352" font-family="{MONO}" font-size="11" fill="{p["muted"]}" '
               'letter-spacing="1.8">ANSWER</text>'
               f'<text x="908" y="352" text-anchor="end" font-family="{ARABIC}" font-size="17" '
               f'fill="{p["fg"]}">بتجمع تلات annotations في واحدة:</text>'
               f'<text x="908" y="378" text-anchor="end" font-family="{MONO}" font-size="12" '
               f'fill="{p["muted"]}">@SpringBootConfiguration + @EnableAutoConfiguration + '
               '@ComponentScan</text></g>')

    out.append(f'<line x1="44" y1="404" x2="908" y2="404" stroke="{p["tick"]}" stroke-width="1"/>')
    out.append(f'<text x="44" y="424" font-family="{MONO}" font-size="11" fill="{p["dim"]}" '
               'letter-spacing="1.6">ONE OF 248, REPLAYED · THE REAL ONE CHECKS YOUR ANSWER AS '
               'YOU CLICK</text>')
    out.append('</svg>')
    return "\n".join(out) + "\n"


PLATES = {
    "rule": rule_svg,
    "typed": typed_svg,
    "xo": xo_svg,
    "tafqeet": tafqeet_svg,
    "matn": matn_svg,
    "quiz": quiz_svg,
}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--out-dir", default=os.path.join(os.path.dirname(os.path.dirname(
        os.path.abspath(__file__))), "assets"))
    args = ap.parse_args()
    os.makedirs(args.out_dir, exist_ok=True)
    for theme in ("dark", "light"):
        for name, fn in PLATES.items():
            path = os.path.join(args.out_dir, f"{name}-{theme}.svg")
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(fn(theme))
            print(f"{path}  {os.path.getsize(path)} bytes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
