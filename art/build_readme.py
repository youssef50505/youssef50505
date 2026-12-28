"""Generate the GitHub profile and the studio's progressive HTML from shared content."""
import argparse
import html
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
PROJECTS = json.loads((ROOT / "content/projects.json").read_text(encoding="utf-8"))
CHAPTERS = json.loads((ROOT / "content/chapters.json").read_text(encoding="utf-8"))
BY_SLUG = {p["slug"]: p for p in PROJECTS}
CHAPTER_FOR = {c["project"]: i for i, c in enumerate(CHAPTERS, 1) if "project" in c}
STUDIO = "https://youssef50505.github.io/youssef50505/studio/"
ARCADE = "https://youssef50505.github.io/youssef50505/"
EMAIL = "mailto:yhsn50505@gmail.com"
LINKEDIN = "https://www.linkedin.com/in/youssef-hassan-ymas-8a41a7358"


def repo(p):
    return "https://github.com/youssef50505/" + p["repo"]


def picture(name, alt, prefix="assets/motion/"):
    return (f'<picture class="artwork"><source media="(prefers-color-scheme: dark)" '
            f'srcset="{prefix}{name}-dark.svg"><img loading="lazy" '
            f'src="{prefix}{name}-light.svg" alt="{html.escape(alt, quote=True)}"></picture>')


def project_links(p, markdown=False):
    links = [("Repository", repo(p))]
    if p.get("liveUrl"):
        links.append(("Live demo", p["liveUrl"]))
    if markdown:
        return " · ".join(f"[{label} ↗]({url})" for label, url in links)
    return " · ".join(f'<a href="{url}">{label} ↗</a>' for label, url in links)


def related(c, markdown=False):
    links = []
    for slug in c.get("projects", []):
        p = BY_SLUG[slug]
        target = f"#chapter-{CHAPTER_FOR[slug]:02}" if slug in CHAPTER_FOR else repo(p)
        links.append(f'[{p["title"]}]({target})' if markdown else
                     f'<a href="{target}">{html.escape(p["title"])}</a>')
    return " · ".join(links)


def project_copy(p):
    if "story" in p:
        return " ".join(p["story"][key] for key in ("problem", "solution"))
    return p["summary"]


def readme():
    out = [
        "# Youssef Hassan",
        "**Full-stack developer · Cairo, Egypt**",
        f"[Explore the interactive studio ↗]({STUDIO}) · [Arcade ↗]({ARCADE}) · "
        f"[Email]({EMAIL}) · [LinkedIn]({LINKEDIN})",
        "<details><summary>Navigate all 25 chapters</summary>\n\n" +
        "\n".join(f"- [{i:02} · {c['title']}](#chapter-{i:02})" for i, c in enumerate(CHAPTERS, 1)) +
        "\n\n</details>"
    ]
    for i, c in enumerate(CHAPTERS, 1):
        out.append(f'<a name="chapter-{i:02}"></a>\n\n## {i:02} · {c["title"]}')
        if c["kind"] == "hero":
            out.extend([picture("ribbon", "Folded 3D ribbon sculpture"), c["text"],
                        f"[Enter the 3D studio ↗]({STUDIO})"])
        elif c["kind"] == "project":
            p = BY_SLUG[c["project"]]
            if c.get("art"):
                out.append(picture(c["art"], c["title"] + " sculpture"))
            out.append(project_copy(p))
            if p.get("story"):
                out.append("**Engineering decision** · " + p["story"]["decision"])
            if c.get("detail"):
                out.append(c["detail"])
            if p["stack"]:
                out.append("<sub>" + " · ".join(p["stack"]) + "</sub>")
            out.append(project_links(p, True))
        else:
            out.append(c["text"])
            if c["kind"] == "directory":
                out.append("\n".join(f"- [{p['title']}]({repo(p)}) — {p['summary']}" for p in PROJECTS))
            elif c["kind"] == "arcade":
                out.append('<picture><source media="(prefers-color-scheme: dark)" srcset="assets/xo-dark.svg">'
                           '<img src="assets/xo-light.svg" width="100%" alt="Animated tic-tac-toe board"></picture>')
                out.append(f"[Tic-tac-toe]({ARCADE}#tic-tac-toe) · [Memory]({ARCADE}#memory) · [Reaction]({ARCADE}#reaction)")
            elif c["kind"] == "contact":
                out.append('<picture><source media="(prefers-color-scheme: dark)" srcset="assets/contributions-dark.svg">'
                           '<img src="assets/contributions-light.svg" width="100%" alt="Public contribution calendar"></picture>')
                out.append(f"[Email]({EMAIL}) · [LinkedIn]({LINKEDIN}) · [GitHub](https://github.com/youssef50505)")
            if c.get("projects"):
                out.append(related(c, True))
            for link in c.get("links", []):
                out.append(f"[{link['label']} ↗]({link['url']})")
        out.append(f"[Open chapter in studio ↗]({STUDIO}#chapter-{i:02})")
    return "\n\n".join(out) + "\n"


def scene(model, art, title):
    poster = picture(art, title + " sculpture", "../assets/motion/")
    return (f'<figure class="stage"><div class="scene" data-model="{model}">{poster}'
            '<div class="canvas-host" aria-hidden="true"></div></div>'
            '<figcaption><span>3D study · drag or use arrow keys</span>'
            '<div class="scene-controls"><button type="button" data-action="play" disabled>Static preview</button>'
            '<button type="button" data-action="reset" disabled>Reset view</button></div></figcaption></figure>')


def directory():
    rows = []
    for p in PROJECTS:
        rows.append(f'<article class="directory-item" data-project="{p["slug"]}">'
                    f'<p class="eyebrow">{html.escape(p["category"])}</p>'
                    f'<h3><a href="{repo(p)}">{html.escape(p["title"])} ↗</a></h3>'
                    f'<p>{html.escape(p["summary"])}</p>{project_links(p)}</article>')
    return ('<div class="directory-filters"><label for="search">Search projects</label>'
            '<input id="search" type="search" placeholder="Name or technology" disabled>'
            '<label for="category">Category</label><select id="category" disabled>'
            '<option value="">All categories</option><option>Platforms</option><option>3D &amp; AI</option>'
            '<option>Tools &amp; learning</option></select></div>'
            f'<p id="result-count" aria-live="polite">{len(PROJECTS)} projects</p>'
            '<div class="directory-list">' + "".join(rows) + '</div>'
            '<p id="no-results" hidden>No projects match. Try another search or category.</p>')


def chapter_html(i, c):
    title = html.escape(c["title"])
    heading = f'<p class="eyebrow">{i:02} / 25</p><h2 id="title-{i:02}">{title}</h2>'
    if c["kind"] == "hero":
        body = ('<div class="hero-copy"><p class="eyebrow">01 / 25 · Youssef Hassan</p>'
                '<h1>Software in <em>motion.</em></h1>'
                f'<p class="intro">{html.escape(c["text"])}</p><p>Cairo, Egypt · NTG trainee</p>'
                '<a class="primary" href="#chapter-02">Explore the chapters ↓</a></div>' +
                scene("ribbon", "ribbon", "Ribbon"))
        return f'<section id="chapter-01" class="hero" aria-label="01 · Software in motion">{body}</section>'
    body = ""
    if c["kind"] == "project":
        p = BY_SLUG[c["project"]]
        body = f'<p class="intro">{html.escape(p["summary"])}</p>'
        if p.get("story"):
            body += '<dl class="notes">' + "".join(
                f'<div><dt>{label}</dt><dd>{html.escape(p["story"][key])}</dd></div>'
                for key, label in (("problem", "The problem"), ("solution", "The solution"),
                                   ("decision", "Engineering decision"))) + '</dl>'
        if c.get("detail"):
            body += f'<p>{html.escape(c["detail"])}</p>'
        body += f'<p class="stack">{html.escape(" · ".join(p["stack"]))}</p><p class="links">{project_links(p)}</p>'
        if c.get("model"):
            art = scene(c["model"], c["art"], c["title"])
        elif c.get("art"):
            art = picture(c["art"], c["title"] + " sculpture", "../assets/motion/")
        else:
            art = ""
        body = f'<div class="chapter-layout"><div>{heading}{body}</div>{art}</div>'
    else:
        body = heading + f'<p class="intro">{html.escape(c["text"])}</p>'
        if c.get("projects"):
            body += f'<p class="links">{related(c)}</p>'
        for link in c.get("links", []):
            body += f'<p class="links"><a href="{link["url"]}">{html.escape(link["label"])} ↗</a></p>'
        if c["kind"] == "arcade":
            body += '<p class="links">' + " · ".join(
                f'<a href="../#{slug}">{label} ↗</a>'
                for slug, label in (("tic-tac-toe", "Tic-tac-toe"), ("memory", "Memory"), ("reaction", "Reaction"))) + '</p>'
        if c["kind"] == "directory":
            body += directory()
        if c["kind"] == "contact":
            body += ('<picture class="artwork"><source media="(prefers-color-scheme: dark)" '
                     'srcset="/contributions-dark.svg"><img loading="lazy" '
                     'src="/contributions-light.svg" alt="Public contribution calendar"></picture>')
            body += f'<p class="links"><a href="{EMAIL}">Email ↗</a> · <a href="{LINKEDIN}">LinkedIn ↗</a> · <a href="https://github.com/youssef50505">GitHub ↗</a></p>'
    next_link = f'<a class="next" href="#chapter-{i + 1:02}">Next chapter ↓</a>' if i < 25 else ""
    legacy = f'<span id="project/{c["project"]}" class="legacy-anchor"></span>' if c.get("model") else ""
    aliases = {3: ("work", "selected-work"), 24: ("directory", "project-directory")}
    legacy += "".join(f'<span id="{alias}" class="legacy-anchor"></span>' for alias in aliases.get(i, ()))
    return (f'<section id="chapter-{i:02}" aria-labelledby="title-{i:02}" class="chapter {c["kind"]}">{legacy}{body}'
            f'<div class="chapter-end">{next_link}<a href="#chapter-01">Beginning ↑</a></div></section>')


def studio():
    template = (ROOT / "studio/index.template.html").read_text(encoding="utf-8")
    nav = "".join(f'<a href="#chapter-{i:02}"><span>{i:02}</span> {html.escape(c["title"])}</a>'
                  for i, c in enumerate(CHAPTERS, 1))
    return template.replace("{{NAV}}", nav).replace("{{CHAPTERS}}",
        "\n".join(chapter_html(i, c) for i, c in enumerate(CHAPTERS, 1)))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    assert len(CHAPTERS) == 25 and len({c["id"] for c in CHAPTERS}) == 25
    outputs = {"README.md": readme(), "studio/index.html": studio()}
    for name, output in outputs.items():
        target = ROOT / name
        if args.check:
            if target.read_text(encoding="utf-8") != output:
                sys.exit(name + " is out of date. Run python art/build_readme.py.")
        else:
            target.write_text(output, encoding="utf-8", newline="\n")
    print("25 chapters verified." if args.check else "Generated 25 chapters for README and studio.")
