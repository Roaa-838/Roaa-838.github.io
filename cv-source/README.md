# Portfolio documents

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
