# Portfolio implementation review

**Review branch** `codex/evidence-first-review` · **Baseline** `e7aec00` · **Review date** 12 December 2026

The homepage now gives hiring teams and research supervisors distinct entry points. Both paths reach the same project evidence. The most consequential changes concern ownership and experimental scope. The thesis credits Roaa with specific detector, forecasting, interface and simulation work. The deepfake notebook and final report describe different experimental outcomes. Both cases now link directly to the sources where the distinction can be checked.

[Open the candidate homepage](../index.html) · [Research index](../research.html) · [Engineering index](../engineering.html) · [Evidence manifest](evidence-manifest.json)

## Before and after

The screenshots use the same viewport and browser for each comparison. The before images come from the clean baseline checkout. The after images come from the local review branch.

| Homepage at 1440 px, before | Homepage at 1440 px, after |
|---|---|
| ![Baseline desktop homepage](screenshots/before-home-1440.png) | ![Review desktop homepage with research and engineering routes](screenshots/after-home-1440.png) |

| Thesis at 390 px, before | Thesis at 390 px, after |
|---|---|
| ![Baseline mobile thesis case study](screenshots/before-thesis-390.png) | ![Review mobile thesis case study with section links](screenshots/after-thesis-390.png) |

Additional captures include the [before mobile homepage](screenshots/before-home-390.png), [after mobile homepage](screenshots/after-home-390.png), [before desktop thesis](screenshots/before-thesis-1440.png), [after desktop thesis](screenshots/after-thesis-1440.png), [desktop research index](screenshots/after-research-1440.png) and [mobile research index](screenshots/after-research-390.png).

## What changed and why

| Recruiter or supervisor question | Change |
|---|---|
| Where do I start? | Five featured projects now lead into two curated indexes. A reviewer can reach a case study or either CV from the first screen. |
| Which work was Roaa’s? | Project pages link to named author statements, individual commits or CV evidence. Team outcomes and independent projects have explicit collaboration context. |
| What exactly was measured? | The thesis gives the baseline, four profiles and method of aggregation. The deepfake study labels cross-generator balanced accuracy. BP-Adam compares held-out scores across architectures. The LP table reports update counts against analytically certified optima. |
| Can I inspect the evidence? | Each case has expandable source notes. Original figures link to PDF pages or full-resolution source artifacts. Reproducibility sections identify the available setup, data requirements or missing run bundle. |
| What about the smaller engineering projects? | KnowledgeLens, CXR Intelligence and the movement loader now have individual case studies. They describe available implementations, validation scope and source files. |
| Can I use the site on a phone or with a keyboard? | Responsive grids, accessible table regions, visible focus, keyboard-operable native disclosures and reduced motion share a single stylesheet. The recorded demonstration includes an adjacent text summary and timed visual descriptions. |

Education, internship experience, technical competencies, research interests and contact details have distinct entry points on the homepage. CV-listed training has a dedicated section. No issuer-verifiable certificate artifact was available in the repository.

## Source audit

The baseline contained 68 tracked files. The eight PDFs comprise 112 physical pages across five reports, the thesis and two CVs. The audit indexed all PDF pages, inspected report tables, original graphics, the recorded demo, public project documentation, available commit diffs and the prior generation scripts. The media inventory records dimensions and video metadata. Scientific outcomes are source-reported. This review did not retrain the models, obtain restricted traffic records or reproduce the original numerical experiments.

- [Evidence manifest](evidence-manifest.json) lists 36 grouped records with scope and source locators, PDF hashes, a transcription index for the public result tables and open discrepancies. Generated disclosures use the same records.
- [Source inventory](source-inventory.json) lists the baseline files and PDF page index. Physical page numbers match the `#page=` links even where a thesis contents page lists a different chapter offset.
- [Curated figure manifest](../assets/research-figures/curated/manifest.json) records original PDF pages and crop coordinates. Five report crops were rendered at higher resolution. Embedded raster figures retain the detail present in the originals.
- The original dashboard, demo, thesis plot and engineering diagrams remain accessible. Compressed architecture previews limit display downloads. The movement study uses the original repository centroid overlay.

## Evidence decisions

| Project | Review finding and resulting treatment |
|---|---|
| SUMOFlowAI | The arithmetic means of the four reported profile changes are −25.2% for wait and −17.9% for CO₂. Comparing the two displayed wait averages directly gives approximately −28.5%. The detector comparison reports 41.7% mAP@0.5 and 13.4 FPS for RetinaNet. A separate checkpoint commit reports 0.4130 mAP and 9.4 FPS. Its evaluation and hardware equivalence remain unresolved. The team-role figure identifies Roaa’s four responsibilities. [Case and sources](../case-studies/sumoflow.html) |
| UrbanTwin-AI | Grouped development selected the random forest. A descriptive boosting result on the same holdout cannot retroactively select a model. Persistence uses a prior measurement and fewer usable rows. Historic land-cover labels and synthetic traffic simulations have separate evidence scopes. [Case and sources](../case-studies/urban-twin.html) |
| Deepfake detection | The course README selects tabu search and records 89.67% accuracy. The final PDF reports a three-seed simulated-annealing clean accuracy of 88.13%. The notebook is linked with its version caveat. The report’s BigGAN and Midjourney transfer measurements use balanced accuracy. [Case and sources](../case-studies/deepfake.html) |
| BP-Adam and numerical optimization | The controlled CIFAR-10 comparison separates held-out test scores from the 50-epoch training trajectory. The numerical optimization case distinguishes Newton updates, objective agreement and failure-state diagnosis. [BP-Adam](../case-studies/bp-adam.html) · [Interior-point solvers](../case-studies/interior-point.html) |
| Loan default and glucose–BMI | The loan model’s pre-ablation result uses post-origination information. Precision and recall averaging conventions vary across rows. The diabetes study uses 768 records and 752 observed pairs for the pooled correlation, with different subgroup denominators. The intervals are pointwise. [Loan report](../case-studies/loan-default.html) · [Statistical inference report](../case-studies/glucose-bmi.html) |
| Multimodal Document Intelligence and TrustRAG | GitHub identifies Roaa as author of the initial course commit and later implementation updates. The inspected retrieval path uses in-memory MaxSim. The query fixture supplies questions and categories. TrustRAG’s 65-item fictional corpus tests the offline workflow. Real-corpus retrieval effectiveness and human grounding scores remain open. [Multimodal project](../case-studies/multimodal.html) · [TrustRAG](../case-studies/trustrag.html) |
| KnowledgeLens and CXR Intelligence | KnowledgeLens implements loaders, with placeholder loader tests and separate provider examples. Chroma is listed as a dependency. The pinned CXR comparison says mock mode and the separate evaluation summary has empty model-metric objects. Clinical performance and projected fine-tuning gains have no verified result here. [KnowledgeLens](../case-studies/knowledgelens.html) · [CXR](../case-studies/cxr-intelligence.html) |
| Code commenter, AStats and movement loader | The commenter’s 100-sample historical report had seven empty or failed generations. AStats’ 8/8 result concerns synthetic routing scenarios. The loader’s 842-frame example is a single validation track. The case studies link to the corresponding artifacts. [Commenter](../case-studies/code-commenter.html) · [AStats](../case-studies/astats.html) · [Movement loader](../case-studies/movement-loader.html) |

## Validation

| Check | Result |
|---|---|
| HTML and internal resources | The HTML5 parser and internal checks passed on 17 current pages and six historical redirects. The checks cover local paths, anchor IDs, PDF page bounds, image dimensions and alternative text. |
| Source integrity and arithmetic | Eight original PDF hashes matched. The source disclosures matched the manifest. The checker compares published table numbers to the cited PDF pages for four reports, recomputes the traffic means from the page rows, and checks the dashboard and deepfake differences. |
| Responsive and keyboard behavior | Chrome 159 and Firefox 162 passed on 17 pages at 320, 390, 768 and 1440 px. Checks covered skip-link focus and activation, expanded source notes, diagram disclosure, reduced motion and page overflow. |
| Automated accessibility | axe-core 4.10.3 reported zero violations for the tested WCAG 2.0/2.1 A and AA rules in Chrome at 390 and 1440 px. A screen-reader user study and Safari/iOS device run remain unverified. |
| External links | 55 of 56 destinations returned HTTP 200. LinkedIn returned HTTP 999. Its existing profile link remains available for manual review. |
| Video | The original 1680 × 720 H.264 recording is approximately 61 seconds long. Native controls, deferred loading, a poster, timed visual descriptions and a text alternative are available on the thesis page. |

[Static and external results](links.json) · [Chrome and axe results](chrome.json) · [Firefox results](firefox.json) · [Repeat the checks](../README.md)

## Files and maintenance

The [changed-file list](changed-files.txt) gives the complete branch diff against the baseline. The public sources are root HTML, `case-studies/`, the shared stylesheet, the sitemap and project assets. The historical duplicate pages point to the current URLs. The old installer and stale generator were retired from the working tree. Their baseline versions remain available in Git history.

The tools under `tools/` validate the finished site, sync evidence disclosures and regenerate documented PDF crops. The site requires no client-side JavaScript framework, remote fonts or build step. The development packages in `requirements.txt` support only these maintenance tasks.

## Proposed experiments

1. **SUMOFlowAI.** Repeat each demand profile across independent seeds, pair the baseline and controller runs, and report waiting time, emissions and completed trips together. Publish both aggregation definitions and the raw output rows.
2. **UrbanTwin-AI.** Collect repeated observations of the same sites on additional dates to estimate temporal transfer separately from site transfer. Freeze site and date partitions before model selection.
3. **Deepfake detection.** Archive a version-matched environment, split hashes, one row per seed and frozen explanation settings. Repeat the comparison on additional held-out generators with uncertainty intervals.
4. **Multimodal retrieval and TrustRAG.** Independently annotate gold evidence pages and unanswerable questions in licensed PDFs. Compare lexical, text-dense and visual retrieval on the same queries, report recall and latency, and review claim grounding with two raters.
5. **Smaller engineering projects.** Replace KnowledgeLens placeholder tests with fixture assertions and add a local end-to-end retrieval example. Expand AStats routing and movement-loader validation across additional study designs and datasets.

**Review status.** The changes are isolated on the review branch. Owner review is pending before merge or deployment.
