# Publication layout

The canonical homepage is `/index.html`. The two project indexes, case-study HTML, `styles.css`, `favicon.svg`, `robots.txt`, `sitemap.xml` and referenced assets are served directly from the repository root. The `site/` HTML files forward visitors from the historical package layout.

The review branch is `codex/evidence-first-review`, based on `e7aec00`. Publication is awaiting the owner's review of [the implementation and validation report](review/implementation-report.md).

For local preview, source regeneration and checks, see [the repository guide](README.md).

GitHub Pages is configured for a branch-based Jekyll build from the root of `main`. [The exclusion list](_config.yml) keeps review screenshots, validation logs, scripts and development documentation in GitHub. The evidence disclosures in the public HTML and the linked original research assets are independent of these directories. The PR workflow has read-only repository permissions and contains no publication job.
