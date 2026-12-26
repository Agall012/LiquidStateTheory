# Liquid State Theory

A derivation-first development of liquid state theory, from distribution functions and the Ornstein-Zernike equation through the classical closures (HNC, Percus-Yevick, MSA), Baxter's factorization and the hard-sphere solutions, to the Yukawa, ionic and multi-Yukawa mean spherical approximation.

The notes are written in Markdown with LaTeX math and built into a static website with [MkDocs Material](https://squidfunk.github.io/mkdocs-material/).

## Build locally

```sh
pip install -r requirements.txt
mkdocs serve        # live preview at http://127.0.0.1:8000
mkdocs build        # static site in site/
```

## Layout

- `docs/foundations/`: distribution functions, thermodynamic routes, structure factor
- `docs/oz/`: the Ornstein-Zernike equation and its diagrammatic foundations
- `docs/closures/`: HNC, PY, MSA and thermodynamic consistency
- `docs/hard-spheres/`: Baxter factorization, PY hard spheres, mixtures, sticky spheres
- `docs/yukawa/`: hard-core Yukawa, primitive model and multi-Yukawa MSA

## Publishing

`.github/workflows/deploy.yml` builds the site on every push to `main` and pushes it to the `gh-pages` branch. To serve it, set **Settings → Pages → Source** to *Deploy from a branch*, branch `gh-pages`, folder `/`.
