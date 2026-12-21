# GitHub Pages

The root of main is the publication source. GitHub Pages builds it with Jekyll. The [exclusion list](_config.yml) keeps the editable LaTeX, review assets, scripts and development documentation out of the generated site. Repository files remain accessible on GitHub.

The [pull request workflow](.github/workflows/portfolio-review.yml) uses read-only permissions. It builds a preview and checks both the required pages and the exclusions. Only an approved merge to main updates the site.

Before a release, record the production SHA. After deployment, compare the live PDF hashes with [the source inventory](review/evidence-manifest.json), check both audience indexes, follow the legacy URLs and test video playback. For a rollback, revert the release merge on a new branch and review that pull request before merging. Preserve the earlier commits and document versions.
