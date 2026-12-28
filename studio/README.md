# Software in Motion

An interactive portfolio for the GitHub profile. The studio uses Three.js node materials and TSL through `WebGPURenderer`. It prefers WebGPU, falls back to WebGL 2, and retains the SVG illustration and readable project content if neither is available.

## Local development

Use Node.js 22.12 or newer and Python 3.12 or newer.

```sh
cd studio
npm ci
npm run dev
```

Open the URL printed by Vite. Drag a sculpture to rotate it, or focus it and use the arrow keys. The controls pause motion and reset the view. The system’s reduced-motion preference starts scenes paused.

## Update content and publish

Edit `content/projects.json` for project names, links, descriptions, stacks and featured stories. Edit `content/chapters.json` for the 25 chapters and `studio/index.template.html` for the page shell. Run these commands from the repository root.

```sh
python art/build_motion.py
python art/build_readme.py
python scripts/sync_contributions.py
cd studio
npm run build
```

The build writes only `docs/studio/`. Commit the generated README, artwork and studio output with the source changes. GitHub Pages currently serves `main:/docs`; the existing arcade remains at `/` and the studio is at `/studio/` beneath the repository’s Pages URL.

## Checks

```sh
python art/build_readme.py --check
cd studio
npm test
npm run build
npx playwright install chromium
npm run test:e2e
```

Browser tests cover all 25 chapter links, each 3D study, keyboard controls, search, responsive widths, reduced motion, the SVG fallback, no-JavaScript content and all three arcade games. The GitHub Actions check also verifies that committed generated files are current.
