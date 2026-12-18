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
