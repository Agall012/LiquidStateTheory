"""Build the liquid state theory notes into _site.

The layout, palette and math handling follow the gallegos-group thermodynamics site:
Markdown pages with a first-line metadata comment, H2/H3 sections, $...$ and $$...$$
math rendered by MathJax, and a shared layout and stylesheet.
"""
import html
import json
import re
import shutil
import sys
from dataclasses import dataclass
from pathlib import Path, PurePosixPath
from string import Template

from markdown_it import MarkdownIt
from mdit_py_plugins.dollarmath import dollarmath_plugin

BUILD = Path(__file__).resolve().parent
ROOT = BUILD.parent
DOCS = ROOT / "docs"
OUTPUT = ROOT / "_site"
SITE = json.loads((ROOT / "content" / "site.json").read_text(encoding="utf-8"))
MATH_SCRIPTS = """
  <script defer src="{root}assets/js/math.js"></script>
  <script defer src="https://cdn.jsdelivr.net/npm/mathjax@4.1.0/tex-chtml.js"></script>
"""


def render_math(tex, options):
    delimiter = "$$" if options["display_mode"] else "$"
    return f"{delimiter}{html.escape(tex)}{delimiter}"


MARKDOWN = MarkdownIt("commonmark", {"html": True}).enable("table").use(
    dollarmath_plugin, allow_labels=False, allow_space=False, renderer=render_math
)


@dataclass(frozen=True)
class Page:
    slug: str            # e.g. "closures/hnc" or "index"
    title: str
    description: str
    body: str

    @property
    def url(self):
        return PurePosixPath(self.slug + ".html")

    @property
    def root(self):
        return "../" * (len(self.url.parts) - 1)


def read_page(path):
    content = path.read_text(encoding="utf-8")
    match = re.match(r"<!--\s*([^|\n]+?)\s*\|\s*([^\n]+?)\s*-->\s*", content)
    if not match:
        raise ValueError(f"{path}: expected <!-- Title | Description --> on the first line")
    slug = path.relative_to(DOCS).with_suffix("").as_posix()
    return Page(slug, match[1].strip(), match[2].strip(), content[match.end():])


def slugify(label):
    return re.sub(r"[^\w]+", "-", label.lower()).strip("-") or "section"


def article(page):
    """Render Markdown with heading anchors and an 'On this page' table of contents."""
    tokens = MARKDOWN.parse(page.body)
    sections = {}
    for index, token in enumerate(tokens):
        if token.type != "heading_open":
            continue
        if token.tag not in ("h2", "h3"):
            raise ValueError(f"{page.slug}: use ## and ### for headings")
        inline = tokens[index + 1]
        label = "".join(child.content for child in inline.children or []
                        if child.type in {"text", "code_inline", "math_inline"}).strip()
        toc_label = "".join(
            child.content if child.type != "math_inline" else f"${child.content}$"
            for child in inline.children or [] if child.type in {"text", "code_inline", "math_inline"}
        ).strip()
        anchor, suffix = slugify(label), 2
        base = anchor
        while anchor in sections or anchor == "main":
            anchor, suffix = f"{base}-{suffix}", suffix + 1
        token.attrSet("id", anchor)
        sections[anchor] = (toc_label, token.tag)
    body = MARKDOWN.renderer.render(tokens, MARKDOWN.options, {})
    toc = "".join(
        f'<li class="{level}"><a href="#{anchor}">{math_spans(html.escape(label))}</a></li>'
        for anchor, (label, level) in sections.items()
    )
    nav = (f'<nav class="toc" aria-label="On this page"><strong>On this page</strong>'
           f'<ul>{toc}</ul></nav>') if toc else ""
    return nav, body, set(sections)


def math_spans(text):
    return re.sub(r"\$([^$]+)\$", r'<span class="math inline">$\1$</span>', text)


def page_link(source, target_slug, text=None, cls=None):
    href = relative(source, target_slug + ".html")
    attr = f' class="{cls}"' if cls else ""
    return f'<a{attr} href="{html.escape(href)}">{math_spans(html.escape(text))}</a>'


def relative(source, target):
    up = "../" * (len(PurePosixPath(source.slug).parts) - 1)
    return up + target


def connections(page, pages):
    builds = SITE["builds_on"].get(page.slug, [])
    leads = [slug for slug, deps in SITE["builds_on"].items() if page.slug in deps]
    if not builds and not leads:
        return ""
    def items(slugs):
        return "".join(f"<li>{page_link(page, s, pages[s].title)}</li>" for s in slugs)
    parts = []
    if builds:
        parts.append(f'<div><h2>Builds on</h2><ul>{items(builds)}</ul></div>')
    if leads:
        parts.append(f'<div><h2>Leads to</h2><ul>{items(leads)}</ul></div>')
    return f'<section class="resource-context connections" aria-label="Connections">{"".join(parts)}</section>'


def neighbours(page, order, pages):
    if page.slug not in order:
        return ""
    index = order.index(page.slug)
    links = []
    if index:
        links.append(f'<a rel="prev" href="{relative(page, order[index - 1] + ".html")}">'
                     f'Previous · {math_spans(html.escape(pages[order[index - 1]].title))}</a>')
    if index + 1 < len(order):
        links.append(f'<a rel="next" href="{relative(page, order[index + 1] + ".html")}">'
                     f'Next · {math_spans(html.escape(pages[order[index + 1]].title))}</a>')
    return f'<nav class="lecture-nav" aria-label="Reading order">{"".join(links)}</nav>'


def part_of(slug):
    for part in SITE["parts"]:
        if slug == part["id"] + "/index" or slug in part["pages"]:
            return part
    return None


def navigation(page):
    items = [("index", "Home"), ("roadmap", "Roadmap")]
    items += [(part["id"] + "/index", part["title"]) for part in SITE["parts"]]
    items += [("references", "References")]
    current = part_of(page.slug)
    out = []
    for slug, label in items:
        active = (slug == page.slug) or (current and slug == current["id"] + "/index")
        mark = ' aria-current="page"' if active else ""
        out.append(f'<li><a href="{relative(page, slug + ".html")}"{mark}>{html.escape(label)}</a></li>')
    return "".join(out)


def roadmap_svg(page, pages):
    """A layered map: one column per part, one box per page, arrows for 'builds on'."""
    col_w, box_w, box_h, gap, top = 200, 176, 46, 18, 40
    positions = {}
    for c, part in enumerate(SITE["parts"]):
        for r, slug in enumerate(part["pages"]):
            positions[slug] = (20 + c * col_w, top + r * (box_h + gap))
    width = 20 + len(SITE["parts"]) * col_w
    height = top + max(len(p["pages"]) for p in SITE["parts"]) * (box_h + gap) + 10
    edges = []
    for slug, deps in SITE["builds_on"].items():
        x2, y2 = positions[slug]
        for dep in deps:
            x1, y1 = positions[dep]
            if x1 == x2:
                sx, sy, ex, ey = x1 + box_w, y1 + box_h / 2, x2 + box_w, y2 + box_h / 2
                bend = 26 + 6 * abs(y2 - y1) / (box_h + gap)
                d = f"M{sx},{sy} C{sx + bend},{sy} {ex + bend},{ey} {ex + 4},{ey}"
            else:
                sx, sy, ex, ey = x1 + box_w, y1 + box_h / 2, x2 - 4, y2 + box_h / 2
                mid = (sx + ex) / 2
                d = f"M{sx},{sy} C{mid},{sy} {mid},{ey} {ex},{ey}"
            edges.append(f'<path d="{d}" data-from="{dep}" data-to="{slug}"/>')
    heads = "".join(
        f'<text class="map-part" x="{20 + c * col_w}" y="22">{html.escape(part["title"])}</text>'
        for c, part in enumerate(SITE["parts"]))
    boxes = []
    for slug, (x, y) in positions.items():
        title = pages[slug].title
        words, lines, line = title.split(), [], ""
        for w in words:
            if len(line) + len(w) + 1 > 24 and line:
                lines.append(line)
                line = w
            else:
                line = (line + " " + w).strip()
        lines.append(line)
        text = "".join(
            f'<tspan x="{x + box_w / 2}" dy="{0 if i == 0 else 15}">{html.escape(t)}</tspan>'
            for i, t in enumerate(lines[:2]))
        ty = y + box_h / 2 + (4 if len(lines) == 1 else -3)
        boxes.append(
            f'<a href="{relative(page, slug + ".html")}" data-node="{slug}"><title>{html.escape(pages[slug].description)}</title>'
            f'<rect x="{x}" y="{y}" width="{box_w}" height="{box_h}" rx="8"/>'
            f'<text x="{x + box_w / 2}" y="{ty}" text-anchor="middle">{text}</text></a>')
    return (f'<figure class="concept-map"><svg viewBox="0 0 {width} {height}" role="img" '
            f'aria-labelledby="map-title"><title id="map-title">Map of the notes</title>'
            f'<defs><marker id="arrow" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto">'
            f'<path d="M0,0 L8,4 L0,8 z"/></marker></defs>{heads}<g class="map-edges">{"".join(edges)}</g>'
            f'<g class="map-nodes">{"".join(boxes)}</g></svg>'
            f'<figcaption>Each box is a page; an arrow means "is used to derive". Hover or focus a box to see '
            f'its connections, and click to open it.</figcaption></figure>')


def part_cards(page, pages, part):
    return '<div class="grid">' + "".join(
        f'<article class="card"><h3>{page_link(page, slug, pages[slug].title)}</h3>'
        f'<p>{math_spans(html.escape(pages[slug].description))}</p></article>'
        for slug in part["pages"]) + "</div>"


def home_parts(page, pages):
    cards = []
    for n, part in enumerate(SITE["parts"], 1):
        index = pages[part["id"] + "/index"]
        cards.append(
            f'<article class="card"><div class="tag">Part {n}</div>'
            f'<h3>{page_link(page, part["id"] + "/index", part["title"])}</h3>'
            f'<p>{math_spans(html.escape(index.description))}</p></article>')
    return '<div class="grid three">' + "".join(cards) + "</div>"


def render(page, pages, layout, order):
    nav, body, anchors = article(page)
    for key, make in (("roadmap", roadmap_svg), ("parts", home_parts)):
        if "{{" + key + "}}" in body:
            block = make(page, pages)
            body = body.replace("<p>{{" + key + "}}</p>", block).replace("{{" + key + "}}", block)
    part = part_of(page.slug)
    if part and page.slug == part["id"] + "/index":
        body += "<h2 id=\"pages-in-this-part\">Pages in this part</h2>" + part_cards(page, pages, part)
    content = (f'<div class="docs">{nav}<article class="prose">{body}'
               f'{neighbours(page, order, pages)}</article></div>{connections(page, pages)}')
    if not nav:
        content = (f'<article class="prose wide">{body}{neighbours(page, order, pages)}</article>'
                   f'{connections(page, pages)}')
    scripts = MATH_SCRIPTS.format(root=page.root)
    if "concept-map" in content:
        scripts += f'  <script defer src="{page.root}assets/js/map.js"></script>\n'
    is_home = page.slug == "index"
    section = part["title"] if part else ("Liquid State Theory" if is_home else "Notes")
    return Template(layout).substitute(
        title=html.escape(page.title), description=html.escape(page.description),
        description_html=math_spans(html.escape(page.description)),
        root=page.root, scripts=scripts, navigation=navigation(page),
        header_class="hero" if is_home else "pagehead", section=html.escape(section), body=content,
    ), anchors


def check_site(anchors):
    """Fail on broken internal links and on dollar signs left outside rendered math."""
    problems = []
    for path in OUTPUT.rglob("*.html"):
        text = path.read_text(encoding="utf-8")
        rel = path.relative_to(OUTPUT).as_posix()
        for href in re.findall(r'href="([^"#:]+\.html)(#[^"]*)?"', text):
            target = (path.parent / href[0]).resolve()
            try:
                key = target.relative_to(OUTPUT.resolve()).as_posix()
            except ValueError:
                problems.append(f"{rel}: link leaves the site: {href[0]}")
                continue
            if not target.exists():
                problems.append(f"{rel}: missing page {href[0]}")
            elif href[1] and href[1][1:] not in anchors.get(key, set()) | {"main"}:
                problems.append(f"{rel}: missing anchor {href[0]}{href[1]}")
        stripped = re.sub(r'<(span|div) class="math (inline|block)">.*?</\1>', "", text, flags=re.S)
        stripped = re.sub(r"<(script|style|title)[^>]*>.*?</\1>", "", stripped, flags=re.S)
        stripped = re.sub(r"<[^>]+>", "", stripped)
        for match in re.finditer(r"\$", stripped):
            problems.append(f"{rel}: stray $ near '{stripped[max(0, match.start() - 30):match.start() + 30]}'")
    return problems


def build():
    layout = (BUILD / "layout.html").read_text(encoding="utf-8")
    pages = {page.slug: page for page in map(read_page, sorted(DOCS.rglob("*.md")))}
    order = [s for part in SITE["parts"] for s in [part["id"] + "/index"] + part["pages"]]
    missing = [s for s in order + SITE["extra"] if s not in pages]
    if missing:
        raise ValueError(f"pages listed in content/site.json are missing: {missing}")
    if OUTPUT.exists():
        shutil.rmtree(OUTPUT)
    shutil.copytree(ROOT / "assets", OUTPUT / "assets")
    anchors = {}
    for page in pages.values():
        target = OUTPUT / page.url
        target.parent.mkdir(parents=True, exist_ok=True)
        text, page_anchors = render(page, pages, layout, order)
        anchors[page.url.as_posix()] = page_anchors
        target.write_text(text, encoding="utf-8")
    (OUTPUT / ".nojekyll").write_text("", encoding="utf-8")
    problems = check_site(anchors)
    for problem in problems:
        print(problem, file=sys.stderr)
    print(f"Built {len(pages)} pages into {OUTPUT.relative_to(ROOT)}; {len(problems)} problems.")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(build())
