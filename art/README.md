# The Cairo Index — art pipeline

Every plate in the profile is generated from files in this repository. Nothing depends on a third-party widget, hosted font, or tracking pixel.

## Identity

**The Cairo Index** treats the profile as an editorial index crossed with an engineering dossier: numbered sections, a strict grid, oversized display type, small technical captions, and two original plates.

| Token | Value | Role |
| :--- | :--- | :--- |
| Ink | `#0B0D10` | Ground for the dark theme |
| Paper | `#F3EEE3` | Ground for the light theme |
| Cobalt | `#2447FF` | Structure, name, links, data |
| Vermilion | `#FF5A2E` | Signal: markers, ticks, emphasis |
| Mint | `#9FE8C8` | One spark: the Y monogram in the seal |

Contrast tints used only for theme display are defined in `art/build_hero.py` and `scripts/build_contributions.py`: dark uses cobalt `#3E5BFF` (text `#738BFF`) and vermilion `#FF5A2E`; light uses cobalt `#1F3BE0` (text `#1B35D6`) and vermilion `#C93410`.

**Type.** Space Grotesk (display), IBM Plex Mono (labels and metadata), IBM Plex Sans Arabic (Arabic). All three families are under the SIL Open Font License.

**Motif.** Three square frames stacked at 0° / 45° / 0° form a khatam (an eight-pointed star), pierced by a mint Y. The same geometry becomes the 53-thread grid of the contribution weave.

## Plates

| File | Size | Source |
| :--- | :--- | :--- |
| `assets/hero-dark.png`, `assets/hero-light.png` | 1800×1012 | `art/build_hero.py` + `art/renders/seal-transparent.png` |
| `assets/contributions-dark.svg`, `assets/contributions-light.svg` | 1440×340 | `scripts/build_contributions.py` |
| `assets/index-seal.stl` | 2,724 triangles | `art/blender/seal.py` (Blender 5.2) |
| `assets/xo-dark.svg`, `assets/xo-light.svg` | 960×440 | `art/build_play.py` |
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

# 4. The two moving plates: the XO game and the index rule.
python art/build_play.py
```

Requirements:

- **Blender 5.2** for step 1. The script needs no external textures, HDRIs or add-ons beyond Cycles.
- **Python 3.10+** for steps 2 and 3. Step 2 uses only the standard library. Step 3 fetches the open-source fonts into `art/.fonts/` (git-ignored) on first run and uses Pillow to downscale the 2x capture if Pillow is installed.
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

## Motion

Three things on the profile move, and all three are SMIL inside an SVG file. GitHub runs no JavaScript in a README and strips most inline CSS, but an SVG served through an `<img>` tag still animates, so this is the only way to add motion that survives GitHub's rendering.

| Plate | What moves | Timing |
| :--- | :--- | :--- |
| `assets/xo-*.svg` | Nine marks land one after another, a drawn game, then clear and replay | 12 s loop, marks at 0.3 s intervals from 0.30 s to 7.10 s, `DRAW` at 7.60 s, clear at 11.5 s |
| `assets/rule-*.svg` | A vermilion playhead travels the hairline and returns | 9 s loop, eased both ways |
| `assets/contributions-*.svg` | The weave reveals left to right once, then holds | 2.4 s one-shot, emitted by `scripts/build_contributions.py` |

**Degradation.** Every plate is authored so its finished state is the attribute default: the XO board's marks are `opacity="1"` with the fade animation layered on top, the rule's playhead is translated to the centre, and the reveal rect is authored at full width. A renderer that ignores SMIL, or an image that fails to load, therefore leaves the finished plate on the page instead of an empty frame. The README text also states the result of the game, so nothing important lives only in the motion.

**The XO game is a real game.** The nine moves were chosen by hand and checked for a legal draw: no line forms before the board fills. It is the same game as [`xo-game`](https://github.com/youssef50505/xo-game), which is keyboard-playable, in English and Arabic, and whose opponent never loses.
