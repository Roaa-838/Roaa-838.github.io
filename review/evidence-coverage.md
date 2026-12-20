# Portfolio evidence review · 20 December 2026

The review starts from [the first production release](https://github.com/Roaa-838/Roaa-838.github.io/commit/57a108ccd8eb6271a88646e3636042273dc93e71). The portfolio now covers 19 projects and one internship. The five homepage features lead into the categorized [engineering archive](../engineering.html) and [research index](../research.html). The research index connects lexical, dense and visual retrieval to abstention testing and lists the five undergraduate reports and thesis with their original bylines.

## Public copy and internal records

The editorial pass covered the homepage, both indexes, 19 project studies, the internship, six historical redirects and two downloadable CVs. It included navigation, page descriptions, figures, chart labels, alternative text, table headers, calls to action, footer copy and expanded references.

- **Ownership.** Each case describes specific engineering decisions or analysis. Team context appears alongside the project date or in the description of shared work.
- **Scientific scope.** Numerical comparisons retain units, evaluation sets, metric definitions, synthetic and mock conditions, and limitations that affect interpretation. Examples include the three-seed deepfake holdout, loan feature leakage and the retrieval evaluator’s denominator.
- **References.** The generator publishes only links with an explicit public label. Internal claim text, source locators, version discrepancies and resolutions stay in the excluded review directory. The [ambiguous report panel](coverage/ae-report-panel.webp) is retained here for review. The public case displays paired notebook outputs.
- **Regression checks.** Static validation scans visible text, metadata, alt text and accessible labels for recurring editorial boilerplate. The PDF checks enforce the implemented KnowledgeLens loader and separate provider examples. The original reports and thesis retain their authors’ wording.

## Evidence decisions

| Artifact | Supported conclusion | Limit |
| --- | --- | --- |
| [CSAI 302](../case-studies/text-rag.html) | Roaa integrated the backend with an existing normalized MiniLM/FAISS index and implemented persistent corrections. Teammates supplied the original builder and the interface. | Feedback changes future retrieval. It leaves the model weights fixed. No independent grounding score is available. The pinned Streamlit entry point is at the repository root despite the README path. |
| [Spark](../case-studies/spark-analytics.html) | Roaa’s ingestion, query, caching, partitioning and metrics work has commit evidence. Rana committed the Q11 script and timings. The log identifies Spark 3.5.8 and records 20.4473, 11.2087 and 8.8256 seconds for 2, 4 and 8 partitions. | The README names 3.3.2. Approximately 7.7 million rows and 46 fields describe the source. The cleaned count is unknown. Each setting ran once, in ascending order. |
| [Lexical search](../case-studies/lexical-search.html) | The implementation includes PyTerrier, TF-IDF, BM25, WordNet expansion and relevance judgments. | The nDCG ideal uses retrieved documents. Empty returns can disappear from aggregates. Comparative scores are withheld. |
| [Autoencoders](../case-studies/autoencoders.html) | The AE notebook gives validation MSE of 0.00383. The final VAE reconstruction term of 35.8038 divided by 4,096 pixels gives 0.00874. Both agree with the report’s overall results. | Table 1 prints zeros for every class. The Figure 1 caption describes two panels, but the image is labeled AE. The paired outputs come from the saved notebook. The sample grid supports a qualitative illustration only. |
| [Bowling](../case-studies/bowling-vision.html) | The committed training, detection, tracking and rendering code documents the video pipeline. | Both videos and trained weights are absent from the public snapshot. The disappearance heuristic can confuse occlusion with a fall. Accuracy and an annotated demonstration remain open. |
| [GTC](../case-studies/gtc-internship.html) | The two public CVs document the role, team size, classes, model comparison and contributions. | This is a CV-based experience account. No employer-issued scores, certificate or deliverables were added. |
| [UrbanTwin-AI](../case-studies/urban-twin.html) | The grouped-validation selection was the forest. On the 1,207-row holdout, 100 × (468.13 − 366.41) / 468.13 rounds to 21.7%. The chart reconstructs the reported site-bootstrap intervals. | A relative difference in MAE point estimates. Intervals overlap. Histogram boosting is a descriptive holdout comparison. Sites and dates shift together. |
| [SUMOFlowAI](../case-studies/sumoflow.html) | Thesis Table 5.3, the profile-specific chronological split, Figure 5.6 and Figure 7.3 document the comparison, forecasting interface and team training. | The RetinaNet checkpoint has a separate protocol. The dashboard displays predictions. A matched forecast-error benchmark is pending. |

The [claim manifest](evidence-manifest.json) links source revisions, authorship commits, PDF pages and checksums. The [figure manifest](../assets/research-figures/coverage/manifest.json) records each new image’s origin and dimensions. Notebook cell and image positions are zero-based. PDF pages are one-based. The research frameworks EdgeAI-Lab and MedTrust-RAG have protocol links and explicit evidence limits.

## Downloadable documents

| Document | Change from the first release | Pages | Link annotations |
| --- | --- | ---: | ---: |
| [Academic CV](../assets/Roaa_Raafat_Academic_CV.pdf) | Adds independent UrbanTwin evaluation, the AE/VAE comparison and PyTerrier. Keeps the thesis, five collaborative studies, research software, education, experience, languages and training. | 2 | 20 |
| [Industry CV](../assets/Roaa_Raafat_Industry_CV.pdf) | Adds text FAISS integration, PySpark, PyTerrier and bowling vision. Keeps the visual MaxSim pipeline, evaluation API, scientific software and foundational skills labels. | 2 | 22 |
| [Research statement](../assets/Roaa_Raafat_Research_Statement.pdf) | Connects site shift, cross-generator transfer and evidence retrieval. The common-corpus comparison is a proposal. | 1 | 12 |

Both CVs retain the rounded 3.1/4.0 CGPA, Honors Roll and two verified IBM certificates. Additional specializations remain training. The [LaTeX sources](../cv-source/) and previous PDF hashes are tracked. The earlier FAISS, KnowledgeLens and credential issues are now historical resolutions in the manifest.

## Local validation

- [Static checks](coverage/static.json) covered 29 HTML files including historical redirects, 614 internal references, 9 local PDFs and 47 evidence records. Evidence synchronization, archive coverage, image integrity and table checks passed.
- [A fresh rebuild](coverage/pdfs.json) matched page text and ordered links for all five pages. Every page was rendered and visually inspected. The smallest text was 9.96 pt in the CVs and 11.96 pt in the statement. All fonts were embedded with Unicode maps.
- [Chromium](coverage/chromium.json), [Firefox](coverage/firefox.json) and [WebKit](coverage/webkit.json) each checked 23 pages at 320, 390, 768 and 1440 px. Keyboard skip links, disclosures, responsive overflow, reduced motion and 128 image decodes per engine passed. The 390 px homepage showed the full dashboard preview. At 320 px the first project title was visible and the dashboard started below the viewport.
- Chromium axe-core scans at 390 and 1440 px reported zero violations for the configured WCAG 2.0/2.1 A and AA tags. This is an automated result. Manual screen-reader testing remains open.
- [Chromium media checks](coverage/media-checks.json) exercised all five document download controls at 390 and 1440 px. Each download matched its local PDF hash. Muted video playback advanced at both widths. All three engines loaded the video metadata.
- [External checks](coverage/external.json) confirmed 100 of 101 URLs. LinkedIn returned HTTP 999. Project run commands were inspected against their entry points. No research experiment was rerun.

Local screenshots cover the [mobile homepage](coverage/after-home-390.png), [desktop homepage](coverage/after-home-1440.png), [research navigation](coverage/after-research-390.png), [engineering categories](coverage/engineering-1440.png), [holdout chart](coverage/urban-twin-390.png) and [reconstructions](coverage/autoencoders-390.png).

## Experiment and artifact roadmap

1. Recompute lexical ranking metrics from full judgments with a fixed query denominator. Freeze an independently annotated, licensed document set for TrustRAG. Compare lexical, dense, visual and hybrid methods on evidence recall, citation support, answer quality, abstention and latency. Capture a real application walkthrough.
2. Refit credit models using only information available at origination. Package the matching deepfake notebook, data split and seed-level outputs. Recover the optimizer, inference and BP-Adam environments and supply reproducible numerical checks.
3. Run repeated, order-balanced Spark tests with measured cleaned counts. Publish a permitted bowling recording with tracking annotations, plus a version-matched SUMO run and persistence forecast comparison. Test EdgeAI on named hardware with accuracy and latency measurements.
4. Expand AStats scenarios, review code-comment quality with human raters, complete KnowledgeLens integration tests and measure movement-loader memory use. Real-model CXR and MedTrust work requires authorized data, suitable compute and a clinical evaluation protocol.
