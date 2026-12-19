# The Cairo Index — art pipeline

Every plate in the profile is generated from files in this repository. Nothing depends on a third-party widget, hosted font, or tracking pixel.

## Identity

**The Cairo Index** treats the profile as an editorial index crossed with an engineering dossier: numbered sections, a strict grid, oversized display type, small technical captions, and a set of original plates.

| Token | Value | Role |
| :--- | :--- | :--- |
| Ink | `#0B0D10` | Ground for the dark theme |
| Paper | `#F3EEE3` | Ground for the light theme |
| Cobalt | `#2447FF` | Structure, name, links, data |
| Vermilion | `#FF5A2E` | Signal: markers, ticks, emphasis |
| Mint | `#9FE8C8` | One spark: the Y monogram in the seal, the mark on a correct answer |

Contrast tints used only for theme display are defined in `art/build_hero.py`, `art/build_play.py` and `scripts/build_contributions.py`: dark uses cobalt `#3E5BFF` / `#738BFF` and vermilion `#FF5A2E`; light uses cobalt `#1F3BE0` / `#1B35D6` and vermilion `#C93410`.

**Type.** Space Grotesk (display), IBM Plex Mono (labels and metadata), IBM Plex Sans Arabic (Arabic). All three families are under the SIL Open Font License.

**Motif.** Three square frames stacked at 0° / 45° / 0° form a khatam (an eight-pointed star), pierced by a mint Y. The same geometry becomes the 53-thread grid of the contribution weave.

## Plates

| File | Size | Source |
| :--- | :--- | :--- |
| `assets/hero-dark.png`, `assets/hero-light.png` | 1800×1012 | `art/build_hero.py` + `art/renders/seal-transparent.png` |
| `assets/contributions-dark.svg`, `assets/contributions-light.svg` | 1440×340 | `scripts/build_contributions.py` |
| `assets/index-seal.stl` | 2,724 triangles | `art/blender/seal.py` (Blender 5.2) |
| `assets/typed-dark.svg`, `assets/typed-light.svg` | 1440×148 | `art/build_play.py` |
| `assets/xo-dark.svg`, `assets/xo-light.svg` | 960×440 | `art/build_play.py` |
| `assets/tafqeet-dark.svg`, `assets/tafqeet-light.svg` | 960×440 | `art/build_play.py` |
| `assets/matn-dark.svg`, `assets/matn-light.svg` | 960×440 | `art/build_play.py` |
| `assets/quiz-dark.svg`, `assets/quiz-light.svg` | 960×440 | `art/build_play.py` |
| `assets/rule-dark.svg`, `assets/rule-light.svg` | 1440×28 | `art/build_play.py` |

## Rebuild

From the repository root:

```bash
# 1. The 3D seal: render with Cycles (transparent PNG) and export the STL.
blender -b -P art/blender/seal.py -- \
  --out art/renders/seal-transparent.png \
  --stl assets/index-seal.stl --res 1800 --samples 96

# 2. The contribution weave: fetch GitHub's public calendar for the last 365 days.
python scripts/build_contributions.py --out-dir assets

# 3. The two hero art boards: typeset in headless Chrome at 2x and downscaled.
python art/build_hero.py

# 4. The six moving plates, dark and light from one set of tokens.
python art/build_play.py
```

Requirements:

- **Blender 5.2** for step 1. The script needs no external textures, HDRIs or add-ons beyond Cycles.
- **Python 3.10+** for steps 2, 3 and 4. Step 2 uses only the standard library. Step 3 fetches the open-source fonts into `art/.fonts/` (git-ignored) on first run and uses Pillow to downscale the 2x capture if Pillow is installed. Step 4 uses the standard library only.
- **Chrome or Edge** for step 3. Set `CHROME_PATH` if the browser is not in a standard location.

To pin the weave to a specific date, pass `--end YYYY-MM-DD` to `scripts/build_contributions.py`. The refresh workflow runs the script weekly (and on manual dispatch) and commits only when the SVG output changes.

## Directions considered

Four directions were developed and compared before any asset was drawn:

1. **Warm editorial atlas** — paper textures, serif display type, sepia photography. Rejected: too close to the previous profile's warm palette and the brown/beige cliché.
2. **Neo-brutalist ledger** — raw lines, stacked tables, monochrome, no imagery. Rejected: strong typography, but no place for the genuine 3D work, the 3D-interactive side, or a personal accent.
3. **Terminal / CRT index** — phosphor green or amber on black, scanlines, all-monospace. Rejected: cyberpunk cliché, weak light-mode translation, and it would flatten the work into one aesthetic.
4. **The Cairo Index (selected)** — ink and paper grounds, cobalt structure, vermilion signal, one mint spark; bilingual Arabic-first editorial typography; a real 3D khatam seal; a data-driven contribution weave. It is specific to Youssef's context (Cairo, Arabic-first software, Islamic geometry), survives both GitHub themes, and lets the 3D work be an actual object rather than a filter.

## Revision — editorial pass (18 December 2026)

The palette, the type, the seal and the weave are unchanged in this pass. What changed is the page built around them:

- **Section order** is now `00 Now` → `01 Selected work` → `02 The shelf` → `03 Contribution weave` → `04 Toolkit` → `05 How I work` → `06 Off the clock` → `07 Colophon`. `00 Now` is new: what is being built, which of it is team work, and what is still open inside it.
- **Selected work** uses one micro-format for all four projects: the problem, what the app does, the engineering worth looking at, the stack, the links. The same shape four times is easier to scan than four paragraphs of different shapes.
- **The shelf** and **Toolkit** replaced the two wide tables. A five-column table scrolls sideways on a phone and repeated every project's stack a second time; one-line entries and six grouped rows read at any width.
- **Claims were re-read at the source.** Every link was checked with an HTTP request, and every stack line and test count came from the project's own README, not from memory. Nothing is in the profile that a repository does not show.
- **No plate was regenerated**, so `assets/` is untouched here. The README was rendered in both themes at 1280 px and 390 px before it was committed.

## Revision — second pass (19 December 2026)

Same palette, same type, same seal. This pass adds the moving plates and the sections that carry them, and slows everything down.

- **New sections.** `06 Arabic, handled` (four concrete problems and the file in each repository that solves them), `07 The ledger` (counts read from the repositories, with the date they were read), `08 Play` (four plates), `09 Try it now` (seven live apps, each link requested before it was written down). The tail renumbered: `10 Off the clock`, `11 Colophon`.
- **An index at the top.** Twelve anchor links, so the page can be navigated instead of scrolled.
- **Six plates, twelve files.** `typed` is new, `xo` and `rule` are rebuilt slower, and `tafqeet`, `matn` and `quiz` are new. Each one is drawn by `art/build_play.py` from the shared tokens, in both themes.
- **Every plate's content is taken from a repository.** The Tafqeet amount is the output of running `src/tafqeet.js` on `1,250.75`; the Matn rows are strings from `ArabicNormalizerTest.java`; the quiz question is question 1 of the 248 in `Spring_bank_questions.html`, with its options, its answer and its explanation. Nothing on a plate is invented for the plate.
- **Motion slowed.** The XO loop went from 12 s to 19 s with marks 1.25 s apart and a long hold on the result; the rule's playhead from 9 s to 18 s over a shorter span. Nothing flashes, and no loop is fast enough to pull the eye off the text.

## Motion

Seven plates move, and every one of them is SMIL inside an SVG file. GitHub runs no JavaScript in a README and strips most inline CSS, but an SVG served through an `<img>` tag still animates, so this is the only way to add motion that survives GitHub's rendering.

| Plate | What moves | Timing |
| :--- | :--- | :--- |
| `assets/typed-*.svg` | The hero line is written a letter at a time by a clip that opens across it | One shot, ~5.3 s, then frozen |
| `assets/rule-*.svg` | A vermilion playhead travels the hairline and returns | 18 s loop, eased both ways, over a span shorter than the plate |
| `assets/xo-*.svg` | Nine marks land one after another, a drawn game, then clear and replay | 19 s loop, marks 1.25 s apart from 1.4 s to 11.4 s, `DRAW` at 12.4 s, hold to 16.6 s, clear |
| `assets/tafqeet-*.svg` | The Arabic words are written right to left, a vermilion nib at the leading edge | One shot, 8.6 s: line one 1.2–3.7 s, line two 4.1–6.6 s, then it holds |
| `assets/matn-*.svg` | Row by row: the arrow lights and the rule's name turns vermilion | One shot, 6.4 s, rows 1.15 s apart from 0.5 s, then it holds |
| `assets/quiz-*.svg` | The four options appear, the correct one takes a mint rule, then the answer and the Arabic explanation | One shot, 7.4 s: options from 1 s, answer at 5.4 s, then it holds |
| `assets/contributions-*.svg` | The weave reveals left to right once, then holds | 2.4 s one-shot, emitted by `scripts/build_contributions.py` |

Only two plates loop: the index rule (a hairline, no text) and the XO game (a replay is the point). Everything that carries a sentence plays once and then holds still.

**Degradation.** Every plate is authored so its finished state is the attribute default: the XO board's marks are `opacity="1"` with the fade animation layered on top, the rule's playhead is translated to the centre, the typed line's clip is authored at its full width, and the text on every plate is in the markup rather than drawn by the animation. A renderer that ignores SMIL, or an image that fails to load, therefore leaves the finished plate on the page instead of an empty frame. The README text also states the result of the game and the content of each plate, so nothing important lives only in the motion.

**Why the slow timings.** The page is meant to be read. Nothing loops faster than 18 seconds, no mark is held for less than a second, and no plate that carries a sentence ever hides it again: the Tafqeet words, the Matn rows and the quiz answer are written once and stay written. The two plates that do loop sit at the top of the page and in the Play section, where a slow return is part of the plate rather than a distraction from a paragraph.

**The XO game is a real game.** The nine moves were chosen by hand and checked for a legal draw: no line forms before the board fills. It is the same game as [`xo-game`](https://github.com/youssef50505/xo-game), which is keyboard-playable, in English and Arabic, and whose opponent never loses.
