# Editable CVs and research statement

The one-page research statement uses the shared LaTeX layout. All three PDFs are built from this directory. The previous reconstructed CVs are preserved in [the first release](https://github.com/Roaa-838/Roaa-838.github.io/tree/57a108ccd8eb6271a88646e3636042273dc93e71/assets).

The academic and industry documents were reconstructed from the published two-page PDFs at commit `0a37a2815a4828d7fbedacda65c68106f033aa06`. The previous PDFs are available in [Git history](https://github.com/Roaa-838/Roaa-838.github.io/tree/0a37a2815a4828d7fbedacda65c68106f033aa06/assets). Each edition has its own LaTeX source. Both use `cv-layout.sty` for typography, contact links and verified credentials. The Pages build excludes this directory.

## Build and verify

From the repository root, use pdfLaTeX with Latin Modern. The following commands build outside the publication directory.

```sh
build_dir="$(mktemp -d)"
(
  cd cv-source
  for source in Roaa_Raafat_*.tex; do
    for pass in 1 2; do
      pdflatex -no-shell-escape -halt-on-error -interaction=nonstopmode \
        -output-directory="$build_dir" "$source" || exit 1
    done
  done
)
python tools/validate_cvs.py --pdf-dir "$build_dir"
```

Render each page of all three candidates with `pdftoppm -png`. Review them alongside the extracted text and check the destination of each new hyperlink. After a deliberate content change, replace the corresponding PDF in `assets/`, update its SHA-256 and source-page mappings in [the manifest](../review/evidence-manifest.json), and run the static checks. For a rebuild of the same source, use `python tools/validate_cvs.py --pdf-dir "$build_dir" --compare assets`. CI compares page text and hyperlink destinations because TeX toolchains can write different PDF metadata.

[Before-and-after content comparison](../review/cv-reconstruction.md) · [Discrepancy decisions](../review/cv-discrepancies.md)
