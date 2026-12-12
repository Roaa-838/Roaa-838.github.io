# Final portfolio refinement

Review baseline `5f46432fb781a38f11786aada304f5e4858e286e` · 12 December 2026 · Draft PR #1

## What changed after independent review

| Review finding | Change and evidence |
| --- | --- |
| The mobile hero used too much space and the supplied screenshot omitted the portrait | The degree, institution, graduation year and three contact links now sit with the name. At 390 × 860 the original portrait asset decoded at 600 × 700 and started at y=522. The revised portrait starts at y=93, the first project title at y=542 (previously 789), and the dashboard spans y=653–809 in Chrome. The old screenshot alone cannot establish why the portrait was absent. New captures wait for image decoding, fonts and two animation frames. |
| Five featured projects lacked visual evidence | SUMOFlowAI uses a frame at 00:30 linked to the native recording. UrbanTwin uses the original controlled-simulation time-loss plot. Multimodal retrieval links its index-construction detail to the full architecture. Deepfake detection shows the original Grad-CAM comparison. TrustRAG has a labeled conceptual workflow limited to the documented offline fixture. [Media provenance](evidence-manifest.json) |
| The two audiences needed distinct entry points | The research index groups studies into trustworthy AI and evaluation, mathematical and statistical foundations, and applied intelligent systems. It includes two caption-bearing figures with original source pages and full-size links. Both indexes offer their respective CV, concise contributions, scoped findings and direct sources where available. Duplicate homepage project lists were removed while preserving both historical fragment targets. |
| Professional evidence needed clearer limits | Four competency groups link to project artifacts. The homepage labels the BigGAN transfer result as 47.50% balanced accuracy. The discrepancy matrix compares the two CVs with repository snapshots, including the multimodal ranking implementation, KnowledgeLens loaders, mock evaluation and credential evidence. The eight source PDF hashes still match the original manifest. [CV discrepancy matrix](cv-discrepancies.md) |
| Browser, media and publication checks needed coverage | The PR workflow checks static evidence and links, exercises three browser engines and builds a Pages preview to check QA exclusions. It treats external reachability as advisory. A dedicated 1200 × 630 card uses the original portrait. On the homepage, the mobile portrait candidate is 7,688 bytes, compared with 63,780 bytes for the original WebP. [Workflow](../.github/workflows/portfolio-review.yml) · [Social preview](../assets/roaa-portfolio-social.jpg) |

## Visual comparison

| Viewport | Previous draft | Refined draft |
| --- | --- | --- |
| Homepage, 390 × 860 | [Before](screenshots/after-home-390.png) | [After](screenshots/final-home-390.png) |
| Homepage, 1440 × 860 | [Before](screenshots/after-home-1440.png) | [After](screenshots/final-home-1440.png) |
| Research, 390 / 1440 | [Mobile](screenshots/after-research-390.png) · [Desktop](screenshots/after-research-1440.png) | [Mobile](screenshots/final-research-390.png) · [Desktop](screenshots/final-research-1440.png) |
| Thesis, 390 / 1440 | [Mobile](screenshots/after-thesis-390.png) · [Desktop](screenshots/after-thesis-1440.png) | [Mobile](screenshots/final-thesis-390.png) · [Desktop](screenshots/final-thesis-1440.png) |

![Revised mobile homepage with portrait, degree, audience links and SUMOFlowAI dashboard](screenshots/final-home-390.png)

[Featured project grid at desktop resolution](screenshots/final-featured-grid.png). This element capture uses a static header during capture to keep the sticky navigation out of the illustration. All viewport screenshots use the normal page styling.

## Validation

| Check | Measured result |
| --- | --- |
| Static HTML, fragments, PDFs and numerical evidence | 23 HTML documents including six legacy redirects, 484 internal references, eight PDF hashes and 36 evidence records checked. Zero deterministic failures. [Log](static-final.json) |
| Browser behavior | Chrome 159, Firefox 162 and Playwright WebKit 27.2 each checked 17 canonical pages at 320, 390, 768 and 1440 CSS pixels, with an 860px viewport height. All 204 page/width/engine combinations passed the functional checks. Each engine checked 104 image instances, tested three video resources and read 1680 × 720 native metadata with duration approximately 60.7 s. Checks include skip-link keyboard activation, expandable evidence, reduced motion, overflow, image decoding and project-figure containment. [Chrome](chrome-final.json) · [Firefox](firefox-final.json) · [WebKit](webkit-final.json) |
| Automated accessibility | axe-core 4.10.3 found zero violations under its WCAG 2.0/2.1 A and AA rule tags on 17 pages at 390 and 1440 px in Chrome. Screen-reader sessions, physical iOS/Android devices and a full manual WCAG assessment were outside this run. |
| External links | 56 of 57 distinct targets returned 200 and passed applicable fragment checks. LinkedIn returned 999. Its automated reachability remains unconfirmed. [External results](external-final.json) |
| Lighthouse | Mobile scored 93/100 for performance, with LCP 1.6 s and CLS 0. Desktop scored 100/100 for performance, with LCP 0.4 s and CLS 0.007. Both profiles scored 100 for accessibility, best practices and SEO in this automated homepage audit. [Measured configuration, timings and warnings](lighthouse-final.json) |
| GitHub Pages boundary | The configured publication source is the root of `main`. The review workflow has read-only permissions and no deployment job. The proposed Jekyll config excludes `review/`, `tools/` and development documentation from the generated site. Repository reviewers retain access. [Configuration](../_config.yml) · [Hosted check status](https://github.com/Roaa-838/Roaa-838.github.io/pull/1/checks) |

Lighthouse 12.8.2 ran against a loopback HTTP server in headless Chrome. For reproduction, serve the repository root, run `npx lighthouse@12.8.2 http://127.0.0.1:8000/ --only-categories=performance,accessibility,best-practices,seo --output=json --chrome-flags="--headless --disable-gpu --no-first-run"`, and repeat with `--preset=desktop`. Scores describe one simulated cold navigation per form factor. Actual hosting, network conditions and physical devices can yield different results.

Hosted Chromium and Firefox passed on the first PR run. The initial Linux WebKit job timed out reading the MP4 metadata. The recording stores its metadata near the end of the file. The test server now advertises and serves byte ranges, and the suite explicitly verifies a two-byte HTTP 206 response before requesting native video metadata. The hosted run for the latest revision is linked from the PR checks tab.

## Remaining evidence and publication limits

- Editable CV sources and issuer-verifiable credential records were unavailable in the reviewed materials. The matrix proposes text for owner review, and the original download files are preserved.
- The TrustRAG fixture supports offline retrieval testing. Real-model execution, human grounding review and real-document benchmarking remain future work. The CXR mock comparison does not establish real-weight or clinical performance.
- The WebKit test used the Playwright port on Windows. Recorded media checks cover decoding dimensions, duration and HTTP availability. They do not constitute manual end-to-end playback or screen-reader testing.
- The original before-and-after implementation, limitations and proposed experiments remain in the [initial report](implementation-report.md). See the [refinement file list](refinement-changed-files.txt), [complete PR file list](changed-files.txt) and [claim-to-source manifest](evidence-manifest.json).
