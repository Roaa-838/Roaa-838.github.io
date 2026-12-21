# Publication layout

The canonical homepage is `/index.html`. The two project indexes, case-study HTML, `styles.css`, `favicon.svg`, `robots.txt`, `sitemap.xml` and referenced assets are served directly from the repository root. The `site/` HTML files forward visitors from the historical package layout.

The first review shipped at `57a108c`. The [evidence coverage update](review/evidence-coverage.md) builds on that release in `codex/portfolio-evidence-coverage`.

For local preview, source regeneration and checks, see [the repository guide](README.md).

GitHub Pages is configured for a branch-based Jekyll build from the root of `main`. [The exclusion list](_config.yml) keeps review screenshots, validation logs, scripts and development documentation in GitHub. The evidence disclosures in the public HTML and the linked original research assets are independent of these directories. The PR workflow has read-only repository permissions and contains no publication job.
