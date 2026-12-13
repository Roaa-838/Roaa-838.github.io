# Roaa Raafat · AI engineering and applied research

The public site is static HTML. Open `index.html` directly or serve the repository root with `python -m http.server 8000 --bind 127.0.0.1`. The site uses local CSS, system fonts and native HTML controls.

## Editing

- Edit the homepage, `research.html`, `engineering.html` and the files in `case-studies/` directly. Those files are the publication source. Shared typography and components live in `styles.css`.
- Edit factual source records in [the evidence manifest](review/evidence-manifest.json). Run `python tools/sync_evidence.py` to update the source disclosures embedded in the pages. `--check` verifies that the rendered disclosures match the manifest.
- Preserve existing case-study paths and anchor IDs when adding evidence. Update `sitemap.xml` for new public pages. The HTML under `site/` redirects historical URLs to the canonical files. The old package installer and source generator are available in Git history at `e7aec00`.
- For a research-figure crop, update [the figure manifest](assets/research-figures/curated/manifest.json) and run `python tools/render_figures.py`. Each regenerated crop has a PDF filename, physical page, clip rectangle and pixel dimensions. Embedded raster originals retain their native detail.
- Keep heavy source images as full-resolution targets. Load the WebP preview in the page. The thesis video uses native controls, a poster, timed visual descriptions and deferred loading.

## Validation

Install the development dependencies with `python -m pip install -r requirements.txt`. These tools are only used during editing and validation.

```sh
python tools/sync_evidence.py --check
python tools/validate.py
python tools/validate.py --external --output review/links.json
python -m playwright install chromium firefox webkit
python tools/browser_check.py --engine chromium --axe /path/to/axe.min.js --output review/chrome.json
python tools/browser_check.py --engine firefox --output review/firefox.json
python tools/browser_check.py --engine webkit --output review/webkit-final.json
```

Use the [axe-core 4.10.3 distribution](https://cdn.jsdelivr.net/npm/axe-core@4.10.3/axe.min.js) for the recorded accessibility configuration. A system Chrome executable can be passed through `--executable`. The tests serve the checkout on loopback, traverse the pages at four widths, activate skip links and disclosures, check reduced motion and inspect document overflow. The external check returns a nonzero exit for unreachable or unconfirmed links and records the URL and response.

## Review materials

The [implementation report](review/implementation-report.md) includes screenshots, findings, validation results and proposed follow-up experiments. The [source inventory](review/source-inventory.json) covers the starting repository and the physical pages in its PDFs.

The [PR workflow](.github/workflows/portfolio-review.yml) checks static HTML, internal links and evidence before running a three-engine browser matrix. External URLs run separately as an advisory job. The browser logs record image decoding, the first viewport at 390px and native video metadata where the engine supports H.264.

The [final refinement report](review/final-refinement.md) includes the local Lighthouse measurements, screenshot comparisons and [proposed CV corrections](review/cv-discrepancies.md).

The [editable portfolio CVs](cv-source/README.md) are maintained in LaTeX. [The reconstruction review](review/cv-reconstruction.md) maps the previous content to the new editions.
