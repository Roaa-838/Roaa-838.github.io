"""Check the CVs and research statement for readable text, evidence, fonts and links."""
import argparse
import json
import re
import unicodedata
from pathlib import Path
from urllib.parse import unquote, urlsplit

import pymupdf


ROOT = Path(__file__).resolve().parents[1]
DOCUMENTS = {
    "Academic": "Roaa_Raafat_Academic_CV.pdf",
    "Industry": "Roaa_Raafat_Industry_CV.pdf",
    "Statement": "Roaa_Raafat_Research_Statement.pdf",
}
# Page-ordered landmarks double as a regression check for ATS reading order.
SECTIONS = {
    "Academic": [
        ("Roaa Raafat Nasr", "Research interests", "Education", "Independent research and software",
         "TrustRAG-Bench", "UrbanTwin-AI", "Bachelor’s thesis", "Collaborative undergraduate reports"),
        ("Collaborative undergraduate reports (continued)", "Retrieval and scientific software",
         "Experience and tools", "Professional development", "Languages."),
    ],
    "Industry": [
        ("Roaa Raafat Nasr", "Profile", "Engineering projects", "Professional experience",
         "Technical skills", "Methods."),
        ("Scientific software and applied research", "Education", "Professional development", "Languages."),
    ],
    "Statement": [
        ("Roaa Raafat Nasr", "Research question", "From search to evidence-grounded answers",
         "What counts as generalization?", "Proposed graduate research"),
    ],
}
COMMON = (
    "CGPA 3.1/4.0", "exact in-memory MaxSim", "65 synthetic questions", "eight fictional PDFs",
    "unweighted mean", "−25.2%", "−17.9%", "17.3%", "47.50% balanced accuracy",
    "IBM RAG and Agentic AI 4 November 2026", "IBM Generative AI Engineering 21 October 2026",
    "Additional training.",
)
SPECIFIC = {
    "Academic": ("21.7%", "366.41", "468.13", "0.00383", "0.00874", "PyTerrier",
                 "5–11 updates", "48–63", "24 CIFAR-10", "post-origination settlement flag", "752 complete", "0.233"),
    "Industry": ("Text RAG with FAISS", "Spark 3.5.8", "20.45, 11.21 and 8.83", "YOLOv8n",
                 "Implemented LangChain loaders", "Separate examples call Gemini and Groq directly",
                 "ten-sample comparison used mock mode", "six valid report-generation cases",
                 "1,207 rows", "366.41 vehicles per 20-minute interval"),
    "Statement": ("21.7%", "366.41", "468.13", "65 synthetic questions", "eight fictional PDFs",
                  "exact in-memory MaxSim", "47.50% balanced accuracy"),
}
REQUIRED_LINKS = {
    "mailto:roaaraafatzahran2003@gmail.com", "https://roaa-838.github.io/",
    "https://github.com/Roaa-838", "https://www.linkedin.com/in/Roaa-Raafat",
    "https://github.com/Roaa-838/TrustRAG-Bench", "https://github.com/Roaa-838/Multimodal-RAG",
    "https://github.com/Roaa-838/UrbanTwin-AI", "https://github.com/Roaa-838/SearchEngineWeb",
}
CV_LINKS = {
    "https://www.coursera.org/verify/professional-cert/WJV9WATTKIL1",
    "https://www.coursera.org/verify/professional-cert/KH5KA9B5U7AC",
    "https://roaa-838.github.io/assets/SUMOFlowAI_Thesis.pdf",
}
PROJECT_LINKS = {
    "Academic": {"https://github.com/Roaa-838/GANS_Assignment1_AE_VAE"},
    "Industry": {"https://github.com/Roaa-838/RAG-project-CSAI302",
                 "https://github.com/Roaa-838/BigData-MiniProject2-SparkCaseStudy",
                 "https://github.com/Roaa-838/ComputerVision_BowlingProject"},
    "Statement": {"https://github.com/Roaa-838/RAG-project-CSAI302"},
}


def normalized(text):
    return " ".join(unicodedata.normalize("NFKC", text).split())


def inspect_cv(path, edition):
    def require(ok, message):
        if not ok:
            raise ValueError(f"{path.name}: {message}")

    pages = []
    destinations = []
    fonts = set()
    body_sizes = []
    with pymupdf.open(path) as doc:
        require(len(doc) == len(SECTIONS[edition]), "unexpected page count")
        for page, headings in zip(doc, SECTIONS[edition]):
            text = normalized(page.get_text())
            pages.append(text)
            positions = [text.find(heading) for heading in headings]
            require(all(p >= 0 for p in positions) and positions == sorted(positions),
                    f"missing or out-of-order headings on page {page.number + 1}")
            require(text.endswith(str(page.number + 1)), "page footer or reading order changed")
            require(not page.get_images(), "unexpected raster content")
            for block in page.get_text("dict")["blocks"]:
                for line in block.get("lines", []):
                    for span in line["spans"]:
                        if span["text"].strip():
                            rect = pymupdf.Rect(span["bbox"])
                            require(page.rect.contains(rect), "text outside the page")
                            require(span["color"] == 0, "non-black text")
                            body_sizes.append(span["size"])
            for font in page.get_fonts():
                xref = font[0]
                if xref not in fonts:
                    require(bool(doc.extract_font(xref)[3]), "unembedded font")
                    require(doc.xref_get_key(xref, "ToUnicode")[0] == "xref", "missing Unicode map")
                    fonts.add(xref)
            links = []
            for link in page.get_links():
                uri = link.get("uri", "")
                require(uri.startswith(("https://", "mailto:")), "invalid link action")
                rect = link["from"]
                require(page.rect.contains(rect) and not rect.is_empty, "invalid link bounds")
                dest = urlsplit(uri)
                if dest.hostname == "roaa-838.github.io" and dest.path.startswith("/assets/"):
                    require((ROOT / unquote(dest.path).lstrip("/")).is_file(), f"missing target {uri}")
                links.append(uri)
            destinations.append(links)

    text = " ".join(pages)
    require("82.72%" not in text and "Foundational." not in text, "outdated credit score or skills list")
    required_claims = SPECIFIC[edition]
    required_links = REQUIRED_LINKS | PROJECT_LINKS[edition]
    if edition != "Statement":
        required_claims += COMMON
        required_links |= CV_LINKS
    for claim in required_claims:
        require(claim in text, f"missing evidence or scope: {claim}")
    require(not re.search(r"87\s*/\s*100|\bChromaDB\b|\ufffd", text),
            "unsupported claim or broken Unicode")
    # FAISS belongs to the text backend. The visual project uses MaxSim.
    if "FAISS" in text:
        require(edition == "Industry" and text.count("FAISS") == text.count("Text RAG with FAISS") == 1,
                "FAISS attribution must be scoped to the text project")
    require(required_links <= set(sum(destinations, [])), "missing required destination")
    require(min(body_sizes) >= 9.5, "text smaller than the approved date-label size")
    report = {"pages": len(pages), "links_by_page": [len(v) for v in destinations],
              "embedded_unicode_fonts": len(fonts), "minimum_text_pt": round(min(body_sizes), 2)}
    return pages, destinations, report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pdf-dir", type=Path, default=ROOT / "assets")
    parser.add_argument("--compare", type=Path, help="Compare selectable page text and link order to another build")
    args = parser.parse_args()
    results = {}
    for edition, name in DOCUMENTS.items():
        pages, links, results[edition] = inspect_cv(args.pdf_dir / name, edition)
        if args.compare:
            other_pages, other_links, _ = inspect_cv(args.compare / name, edition)
            if pages != other_pages or links != other_links:
                raise ValueError(f"{name}: rebuild differs in page text or hyperlinks")
    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()
