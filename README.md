# Roaa Raafat — Evidence-first portfolio upgrade

This package is a source-level redesign, prepared after inspecting the existing homepage, CSS, four case studies, and GitHub assets. GitHub denied creation of the review branch with HTTP 403; nothing was written to the live repository.

## Apply locally (recommended)

1. Extract this ZIP outside your existing portfolio repository. Open a terminal in the extracted folder.
2. Install PyMuPDF: `python -m pip install -r requirements.txt`
3. Run `python apply_portfolio.py "C:\path\to\Roaa-838.github.io" --dry-run` (change the path to your actual clone).
4. Run `python apply_portfolio.py "C:\path\to\Roaa-838.github.io"` to install. It makes a timestamped backup of files it replaces outside the repository. It preserves original PDFs, CVs, profile image, video, and the four original case studies.
5. From the repository folder, preview with `python -m http.server 8000` and open `http://localhost:8000/`. Review on a phone-sized viewport too. Open each new report page and compare the generated visuals to its original PDF.
6. Review `git status` and `git diff`. Create a branch, commit, push and open a PR; only merge when satisfied. The script never changes Git history or deploys anything.

## What's included

- `site/index.html` — replacement homepage, with recruiter and research entry paths, stronger first-screen positioning, selected project hierarchy, original existing diagrams, clear contributions, quantified results, and CV/contact links.
- `site/styles.css` — responsive CSS; compatible with the existing four case studies. No JavaScript or remote fonts needed.
- Five new research case studies: deepfake detection, interior-point optimization, BP-Adam, loan default, glucose/BMI.
- `apply_portfolio.py` — generates PNGs from the actual PDFs already in your `assets/` directory; records source PDF pages and paths in `assets/research-figures/manifest.json`. For vector plots, uses captioned report pages rather than guessing a crop. For loan default, prioritizes the inspected SHAP and surrogate-tree images if their original object numbers match. Other images are automatically selected and generically captioned; check them manually for relevance and correctness before publishing. No suitable visuals means a PDF link rather than a broken image.
- `site/report_manifest.json` — evidence summaries and metadata used by the installer.
- `build_source.py` — source generator for the new static pages, provided for maintainability.

## Evidence and limitations

The reported metrics and individual contribution statements are preserved from the existing GitHub website source, not independently recalculated. The source PDF files were confirmed accessible as binary blobs through GitHub, and the four original loan-default images were decoded and visually inspected. Full PDF page rendering and complete PDF text verification could not be performed in the working environment. The extraction script must be run against the actual repository on your machine; automatically generated visual galleries require manual review before publishing. No metrics, credentials, employment or publication claims have been added without supporting source. The local test uses synthetic fixtures, not your real PDFs. Live site rendering and external links could not be verified because direct site access failed.

If you prefer manual installation, copy only `site/index.html`, `site/styles.css` and the five new `site/case-studies/*.html` into the corresponding repository paths. Do not overwrite `assets/` or the existing four case-study pages. Without running the installer, new pages retain source PDF links but will not include the extracted report figures.
