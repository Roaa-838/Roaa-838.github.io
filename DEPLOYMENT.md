# Portfolio refresh — deployment notes

This is an overlay for the existing GitHub Pages repository, not a replacement for your assets folder. Back up or branch the repository first. Replace `index.html`, add `robots.txt`, `sitemap.xml`, and add `assets/Roaa_Raafat_CV.pdf`. Keep all existing media assets. The missing poster reference is removed.

Review the public CV and research summaries before publishing. The original Passau application PDFs, transcripts, applicant details, private recruitment challenge and course-credit mapping are intentionally excluded. The five research summaries are adapted from the supplementary research portfolio, with team findings distinguished from individual work. Original co-authored reports should be posted only after permissions and data review.

No Tailwind CDN or external JS is used. All content is static HTML, with native details elements and full-size media links. Existing profile and video files are reused; they have not been compressed. The website supports OS dark mode and reduced-motion settings.

Static checks: internal anchor destinations, local asset references against existing repository filenames, JSON-LD and sitemap syntax. Chromium DOM/layout checks passed at 1440×900, 768×1024 and 390×844 using injected HTML: all cards present, no horizontal overflow, research details expand. Existing media files were not loaded during these tests; live media playback, Lighthouse and external URL checks remain required after upload. The public CV is newly created for this website, not a copy of the Passau-specific CV. Verify professional certificate completion and add credential URLs when available.
