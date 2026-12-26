# Liquid State Theory

A derivation-first development of liquid state theory, from distribution functions and the Ornstein-Zernike equation through the classical closures (HNC, Percus-Yevick, MSA), Baxter's factorization and the hard-sphere solutions, to the Yukawa, ionic and multi-Yukawa mean spherical approximation, with perturbation theory and a part on fundamental measure theory alongside.

The site follows the layout, palette, typography and math conventions of the group's [thermodynamics site](https://github.com/gallegos-group/thermodynamics): Markdown pages, a shared HTML layout, and MathJax for equations.

## Build and preview

Use Python 3.10 or later.

```sh
python -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python _build/build.py
.venv/bin/python -m http.server 8000 --bind 127.0.0.1 --directory _site
```

On Windows PowerShell use `.venv\Scripts\python`. Open <http://127.0.0.1:8000/> while the server runs. The build fails if a page links to a missing page or section, or if a dollar sign is left outside rendered math.

## Author a page

Each page in `docs/` starts with a metadata comment, followed by Markdown:

```markdown
<!-- Page title | One-sentence description of the page. -->
Opening paragraph.

## A section

Inline math with $...$. Display math with $$ on lines of its own, separated from the text by blank lines:

$$
h(r)=c(r)+\rho\int c(|\mathbf r-\mathbf r'|)\,h(r')\,\mathrm d\mathbf r'
$$
```

- Use `##` and `###` for headings; the build adds the title, the table of contents, previous and next links, and the "Builds on / Leads to" links.
- Put a key result in `<div class="result">` and a derivation in `<details><summary>Derivation</summary>`, each with blank lines around the Markdown inside.
- Inside a table, write $|x|$ as `\vert x\vert`, because `|` separates table cells.
- Register every page and its prerequisites in `content/site.json`. The roadmap is generated from that file.
- Shared TeX macros (`\dd`, `\HS`, `\ex`) are defined in `assets/js/math.js`.

## Publishing

`.github/workflows/deploy.yml` builds the site on every push to `main` and pushes `_site/` to the `gh-pages` branch. In **Settings → Pages**, the source should be *Deploy from a branch*, branch `gh-pages`, folder `/`.
