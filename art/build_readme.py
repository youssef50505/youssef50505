"""Build the profile README from the same project data as the studio."""
from pathlib import Path
import argparse
import json
import sys

ROOT = Path(__file__).resolve().parents[1]
PROJECTS = json.loads((ROOT / "content/projects.json").read_text(encoding="utf-8"))
STUDIO = "https://youssef50505.github.io/youssef50505/studio/"
ARCADE = "https://youssef50505.github.io/youssef50505/"

def image(name, alt):
    return f'''<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/motion/{name}-dark.svg">
  <img src="assets/motion/{name}-light.svg" width="100%" alt="{alt}">
</picture>'''

def repo(p):
    return f"https://github.com/youssef50505/{p['repo']}"

def story(p):
    s = p["story"]
    return f'''### [{p["title"]}]({repo(p)})

{s["problem"]} {s["solution"]}

**Engineering decision** · {s["decision"]}<br>
<sub>{" · ".join(p["stack"])}</sub>'''

def build():
    featured = [p for p in PROJECTS if p.get("featured")]
    by_slug = {p["slug"]: p for p in PROJECTS}
    parts = [
        "# Youssef Hassan",
        "**Full-stack developer building Arabic-first software.**<br>\nCairo, Egypt · Web, Mobile & 3D",
        image("ribbon", "An animated, folded 3D ribbon sculpture"),
        f"**[Explore the 3D studio ↗]({STUDIO})** · [Play the arcade ↗]({ARCADE}) · [Email](mailto:yhsn50505@gmail.com) · [LinkedIn](https://www.linkedin.com/in/youssef-hassan-ymas-8a41a7358)",
        "## Selected work",
    ]
    for p in featured[:2]:
        parts.extend([image(p["slug"], p["title"] + " sculpture"), story(p)])
    parts.append(image("learning-fibre", "Two sculptures representing learning and optical fibre"))
    parts.extend(story(p) for p in featured[2:])
    parts.extend([
        "## Arabic and applied AI",
        image("arabic-ai", "Sculptures for Matn, AI Sign Translator and Tafqeet Desk"),
        "\n".join(f"- [{by_slug[s]['title']}]({repo(by_slug[s])}) — {by_slug[s]['summary']}"
                   for s in ("matn", "sign", "tafqeet")),
        "## Project directory",
        "The directory includes applications, learning resources, experiments and forks.",
    ])
    for category in ("Platforms", "3D & AI", "Tools & learning"):
        entries = [p for p in PROJECTS if p["category"] == category and not p.get("featured")]
        lines = []
        for p in entries:
            status = f" · {p['status']}" if p.get("status") else ""
            lines.append(f"- [{p['title']}]({repo(p)}) — {p['summary']}{status}")
        parts.append(f"<details>\n<summary>{category} · {len(entries)}</summary>\n\n" +
                     "\n".join(lines) + "\n\n</details>")
    parts.extend([
        "## Contribution activity",
        '''<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/contributions-dark.svg">
  <img src="assets/contributions-light.svg" width="100%" alt="Public GitHub contribution calendar over the last year">
</picture>''',
        "The calendar reflects public GitHub activity and is refreshed weekly.",
        f"---\n\n[3D studio]({STUDIO}) · [Arcade]({ARCADE}) · [Get in touch](mailto:yhsn50505@gmail.com)",
        "<sub>Studio built with TypeScript, Three.js, WebGPU / WebGL 2 and TSL. "
        "<a href=\"art/build_motion.py\">Artwork source</a></sub>",
    ])
    return "\n\n".join(parts) + "\n"

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    output = build()
    target = ROOT / "README.md"
    if args.check:
        if target.read_text(encoding="utf-8") != output:
            sys.exit("README.md is out of date. Run python art/build_readme.py.")
        print("README matches project data.")
    else:
        target.write_text(output, encoding="utf-8", newline="\n")
