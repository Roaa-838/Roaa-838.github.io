# Portfolio update — deployment instructions

This is a source-code update for **Roaa-838/roaa-838.github.io**, not a new repository. It intentionally reuses the existing `assets/` directory (CVs, reports, photos, images and video). No existing asset is included or replaced.

## Upload

1. Download and extract the ZIP.
2. Open https://github.com/Roaa-838/Roaa-838.github.io.
3. Keep the existing `assets/` folder and other repository files. Back up the previous version using Git history or a branch.
4. Copy `index.html`, `styles.css`, `favicon.svg`, `robots.txt`, `sitemap.xml` and the entire `case-studies/` directory into the root of the repository. Replace the old index and sitemap. Do not nest these files inside another folder.
5. Commit the changes, for example `Redesign research and engineering portfolio with project case studies`.
6. Confirm Settings → Pages uses the expected publishing branch/folder (the current site repository has a `main` branch). Check the Pages deployment workflow and open https://roaa-838.github.io/ in an incognito window after successful deployment.

Expected structure:

```
Roaa-838.github.io/
  index.html
  styles.css
  favicon.svg
  robots.txt
  sitemap.xml
  case-studies/
    sumoflow.html
    trustrag.html
    multimodal.html
    astats.html
  assets/                     # KEEP the existing assets
    profile.png
    Roaa_Raafat_Academic_CV.pdf
    Roaa_Raafat_Industry_CV.pdf
    SUMOFlowAI_Thesis.pdf
    ...                       # all original reports, images and video
```

## Review before publishing

- Check all public statements of individual contribution against your actual work. Collaborative projects must remain attributed to the team.
- Certification names are listed as professional-development curricula, not verified credentials. Update each with an exact completion date and public verification URL only once confirmed.
- The 3.1/4.0 CGPA is included as reported by the portfolio owner. Add the 87/100 equivalence only when you can cite institutional documentation.
- Review all publicly posted PDFs for accessibility, permission to redistribute, student identifiers and unnecessary private data. Existing files have not been edited.
- The research results shown are the existing portfolio/repositories' reported findings, not independently replicated results. No real-world TrustRAG performance, production deployment or external research acceptance has been invented.
- The architecture diagrams and demo are the existing project assets. The site uses a recorded demo, not a claim of a live service.

## Post-deployment checks

- Open each CV, research PDF, image and demo from the live site.
- Check the external project and social links, keyboard navigation, mobile layout, and social previews.
- Run PageSpeed Insights and WAVE on the published URL. The original profile image is about 2.7 MB; consider a properly compressed WebP derivative later and update the HTML and sharing metadata if desired.
- Use GitHub's profile settings to pin the strongest repositories. Improve their READMEs, real benchmarks, CI and reproducibility separately; this website update does not modify project repositories.
- If Google indexes an old version, inspect the page in Search Console and request indexing after confirming the deployed content.

No build tool, package installation, backend or external JavaScript is needed.
