# Roaa Raafat Nasr · AI engineering and applied research

[Portfolio](https://roaa-838.github.io/) · [Engineering](https://roaa-838.github.io/engineering.html) · [Research](https://roaa-838.github.io/research.html)

I built this static site to explain how I design retrieval systems, test model generalization and interpret results from individual and collaborative projects. The two indexes cover 19 projects. The historical GTC internship URL remains accessible.

## Run locally

Use Python 3.12 from the repository root.

```sh
python -m pip install -r requirements.txt
python -m http.server 8000 --bind 127.0.0.1
```

Open [the local homepage](http://127.0.0.1:8000/). The site uses native HTML controls, shared CSS and system fonts. The Python tools support validation and source management.

## Source files

- Edit the root HTML pages, `case-studies/` and `styles.css` directly. Preserve anchor IDs and keep the old routes in `site/` and canonical pages in `sitemap.xml`.
- [The manifest](review/evidence-manifest.json) maps results to artifacts and stores PDF hashes. Update its public source labels and run `python tools/sync_evidence.py` to regenerate the reference lists.
- [The LaTeX instructions](cv-source/README.md) cover the documents. [The curated figure index](assets/research-figures/curated/manifest.json) records figure sources and dimensions for `tools/render_figures.py`.
- The synthetic retrieval export in `assets/benchmarks/` covers retrieval depth on fictional PDFs. The traffic study separates measured counts from simulations. Each case describes its evaluation protocol and limits.

## Validation

```sh
python tools/sync_evidence.py --check
python tools/validate.py
python tools/validate_cvs.py
python -m playwright install chromium firefox webkit
python tools/browser_check.py --engine chromium
python tools/browser_check.py --engine firefox
python tools/browser_check.py --engine webkit
python tools/validate.py --external
```

The [workflow](.github/workflows/portfolio-review.yml) adds checksum-pinned axe-core, a LaTeX rebuild and a Pages preview. External checks run separately because third-party hosts may restrict automated clients. See the [deployment guide](DEPLOYMENT.md).

## Attribution

Project pages credit collaborators and link to original reports, software and figures. The licenses in the linked projects govern their code and datasets. This repository grants no additional rights to third-party materials.
