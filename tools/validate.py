"""Validate published HTML, local resources, claim references and links."""
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from pathlib import Path
from urllib.parse import urlsplit, unquote
from xml.etree import ElementTree
import argparse
import csv
import json
import re

from bs4 import BeautifulSoup
import html5lib
from PIL import Image
import pymupdf
import requests

ROOT = Path(__file__).resolve().parents[1]
EDITORIAL_COPY = re.compile(
    r"\b(?:reported (?:contribution|finding|evaluation)|self-reported results|pending verification|"
    r"remains? unverified|could not be independently verified|based on available evidence|"
    r"according to the provided materials|the candidate reports|without claiming sole authorship|"
    r"requires further validation|evidence boundary|no unsupported numerical result)\b",
    re.IGNORECASE,
)


def check_archive(documents, manifest, failures):
    studies = {path.relative_to(ROOT).as_posix() for path in documents if path.parent == ROOT / "case-studies"}
    # The month-long internship retains its historical page outside the project lists.
    internship = "case-studies/gtc-internship.html"
    listed = set()
    for name in ("engineering.html", "research.html"):
        links = documents[ROOT / name].select('main a[href^="case-studies/"]')
        listed.update(urlsplit(link["href"]).path for link in links)
    if internship in listed:
        failures.append("Internship belongs in Experience, outside the project catalogs")
    if not (ROOT / internship).is_file():
        failures.append("Missing historical internship URL")
    project_pages = studies - {internship}
    if len(project_pages) != 19:
        failures.append("Expected 19 project pages")
    home = documents[ROOT / "index.html"]
    featured = [Path(a["href"]).stem for a in home.select("#selected h3 a")]
    if featured != ["sumoflow", "trustrag", "multimodal", "urban-twin", "deepfake"]:
        failures.append("Unexpected featured project order")
    for name, digest in manifest["artifact_hashes"].items():
        source = ROOT / name
        if not source.is_file() or sha256(source.read_bytes()).hexdigest() != digest:
            failures.append(f"Changed benchmark artifact: {name}")
    with (ROOT / "assets/benchmarks/synthetic-retrieval.csv").open(encoding="utf8") as data:
        rows = list(csv.DictReader(data))
    # Reconstruct complete-evidence counts from the answerable subset only.
    counts = {(row["system"], int(row["top_k"])):
              round(float(row["all_required_evidence_retrieved_at_k"]) * 55) for row in rows}
    expected = {(system, k): 45 if k == 1 else 55 if system == "bm25" else 53
                for system in ("bm25", "lsa", "hybrid_lsa") for k in (1, 3, 5)}
    if counts != expected or len(rows) != 9 or any(
            (row["n"], row["evidence_retrieval_evaluable_n"], row["answer_evaluable_n"])
            != ("65", "55", "0") for row in rows):
        failures.append("Unexpected synthetic retrieval counts or scope")
    values = [node.get_text(strip=True) for node in home.select(".work-card:first-child .score-line strong")]
    if values != ["55 / 55", "53 / 55", "53 / 55"]:
        failures.append("Synthetic retrieval card differs from benchmark")
    sitemap = ElementTree.parse(ROOT / "sitemap.xml")
    published = {urlsplit(loc.text).path.lstrip("/") for loc in sitemap.iterfind(".//{*}loc")}
    for name, covered in (("indexes", listed), ("sitemap", published),
                          ("evidence manifest", set(manifest["public_pages"].values()))):
        if missing := (project_pages if name == "indexes" else studies) - covered:
            failures.append(f"Case studies missing from {name}: {sorted(missing)}")

    figures = ROOT / "assets/research-figures/coverage/manifest.json"
    for record in json.loads(figures.read_text(encoding="utf8")):
        asset = ROOT / record["display"]
        if not asset.is_file() or sha256(asset.read_bytes()).hexdigest() != record["sha256"]:
            failures.append(f"Changed evidence figure: {record['display']}")


def check_site(external=False):
    pages = [*ROOT.glob("*.html"), *ROOT.glob("case-studies/*.html"), *ROOT.glob("site/**/*.html")]
    documents = {}
    failures = []
    urls = set()
    refs = 0
    for path in pages:
        markup = path.read_text(encoding="utf-8-sig")
        parser = html5lib.HTMLParser()
        parser.parse(markup)
        failures.extend(f"{path.name} {error}" for error in parser.errors)
        doc = BeautifulSoup(markup, "html.parser")
        documents[path] = doc
        public_text = [doc.get_text(" ", strip=True)]
        public_text.extend(value for tag in doc.find_all(True) for attr, value in tag.attrs.items()
                           if attr in {"alt", "aria-label", "title", "content"})
        if match := EDITORIAL_COPY.search(" ".join(" ".join(public_text).split())):
            failures.append(f"{path.name}: internal editorial wording: {match[0]}")
        if not doc.title or not doc.html.get("lang") or len(doc.select("main h1")) != 1:
            failures.append(f"{path.name}: document structure")
        ids = Counter(tag["id"] for tag in doc.select("[id]"))
        if any(count > 1 for count in ids.values()):
            failures.append(f"{path.name}: duplicate fragment ID")

    for path, doc in documents.items():
        for tag in doc.select("[href], [src], [poster]"):
            for attr in ("href", "src", "poster"):
                if attr not in tag.attrs:
                    continue
                href = tag[attr]
                parsed = urlsplit(href)
                if parsed.netloc:
                    if tag.name == "a":
                        urls.add(href)
                    continue
                if parsed.scheme == "mailto":
                    continue
                refs += 1
                target = (path.parent / unquote(parsed.path)).resolve() if parsed.path else path
                if target.is_dir():
                    target = target / "index.html"
                if not target.is_file():
                    failures.append(f"{path.name}: missing {href}")
                    continue
                if parsed.fragment and target in documents and not documents[target].find(id=unquote(parsed.fragment)):
                    failures.append(f"{path.name}: missing fragment {href}")
                if tag.name == "img":
                    with Image.open(target) as img:
                        if not tag.get("alt") or img.size != (int(tag.get("width", 0)), int(tag.get("height", 0))):
                            failures.append(f"{path.name}: image dimensions or alt text {href}")
                if target.suffix == ".pdf" and parsed.fragment.startswith("page="):
                    with pymupdf.open(target) as pdf:
                        if not 1 <= int(parsed.fragment[5:]) <= len(pdf):
                            failures.append(f"{path.name}: PDF locator {href}")

    manifest = json.loads((ROOT / "review/evidence-manifest.json").read_text(encoding="utf8"))
    check_archive(documents, manifest, failures)
    for media in manifest["featured_media"]:
        for key in ("original", "display"):
            source = media[key]
            if source.startswith("https://"):
                urls.add(source)
            elif not (ROOT / source).is_file():
                failures.append(f"Missing featured media: {source}")
    homepage = documents[ROOT / "index.html"]
    social = homepage.find("meta", property="og:image")["content"]
    for tag in homepage.select("img[srcset]"):
        for candidate in tag["srcset"].split(","):
            image_path, width = candidate.strip().split()
            with Image.open(ROOT / image_path) as img:
                if width != f"{img.width}w":
                    failures.append(f"Unexpected srcset width: {image_path}")
    with Image.open(ROOT / urlsplit(social).path.lstrip("/")) as card:
        if card.size != (1200, 630):
            failures.append("Unexpected social preview dimensions")
    known_claims = {record["id"] for record in manifest["claims"]}
    for item in manifest["pdf_inventory"]:
        if "editable_source" not in item:
            continue
        if not (ROOT / item["editable_source"]).is_file():
            failures.append(f"Missing LaTeX source: {item['editable_source']}")
        with pymupdf.open(ROOT / item["path"]) as cv:
            claim_pages = item["page_claims"]
            if len(cv) != len(claim_pages) or any(set(page) - known_claims for page in claim_pages):
                failures.append(f"Invalid PDF page-to-evidence mapping: {item['path']}")
            for page in cv:
                urls.update(link["uri"] for link in page.get_links() if link.get("uri", "").startswith("https://"))
    for snapshot in manifest["table_index"]:
        table = documents[ROOT / snapshot["page"]].select("table")[snapshot["table"] - 1]
        actual = [[cell.get_text(" ", strip=True) for cell in row.select("th, td")]
                  for row in table.select("tbody tr")]
        if actual != snapshot["rows"]:
            failures.append(f"Evidence table changed: {snapshot['page']} table {snapshot['table']}")
    for item in manifest["pdf_inventory"]:
        if sha256((ROOT / item["path"]).read_bytes()).hexdigest() != item["sha256"]:
            failures.append(f"PDF changed: {item['path']}")
    for claim in manifest["claims"]:
        for item in claim["sources"]:
            artifact = item["artifact"]
            if artifact.startswith("https://"):
                urls.add(artifact)
            elif artifact.endswith(".pdf"):
                with pymupdf.open(ROOT / artifact) as pdf:
                    if not all(1 <= p <= len(pdf) for p in item["pages"]):
                        failures.append(f"{claim['id']}: source page")
            elif not (ROOT / artifact).is_file():
                failures.append(f"{claim['id']}: missing source {artifact}")
    thesis = documents[ROOT / "case-studies/sumoflow.html"]
    numeric = lambda text: float(text.strip().replace("−", "-").rstrip("%"))
    traffic = [[numeric(td.get_text(strip=True)) for td in row.select("td")]
               for row in thesis.select("#results tbody tr")]
    headline = [numeric(tag.get_text(strip=True)) for tag in thesis.select("#results .metric strong")]
    if len(traffic) != 4 or headline != [round(sum(col) / len(col), 1) for col in zip(*traffic)]:
        failures.append("Thesis headline does not match the mean of the profile changes")
    with pymupdf.open(ROOT / "assets/SUMOFlowAI_Thesis.pdf") as thesis_pdf:
        table = thesis_pdf[61].get_text().replace("−", "-")
        detectors = " ".join(thesis_pdf[39].get_text().split())
    detector_rows = thesis.select("#contribution-evidence tbody tr")
    for column in zip(*[[cell.get_text(strip=True) for cell in row.select("td")] for row in detector_rows]):
        if " ".join(column) not in detectors:
            failures.append(f"Detector results differ from thesis Table 5.3: {column}")
    for row in traffic:
        for value in row:
            if f"{value:.1f}%" not in table:
                failures.append(f"Unmatched thesis Table 7.1 change: {value}")
    dashboard = thesis.select_one("#results .callout").get_text(" ", strip=True)
    means = [float(x) for x in re.findall(r"(\d+\.\d+) s\b", dashboard)]
    difference = re.search(r"([\d.]+)%", dashboard)
    if len(means) < 2 or not difference or round(100 * (1 - means[1] / means[0]), 1) != float(difference[1]):
        failures.append("Dashboard comparison differs from its displayed means")

    urban = documents[ROOT / "case-studies/urban-twin.html"]
    baseline, selected = [numeric(cell.get_text()) for cell in urban.select("#measured-traffic tbody tr td:first-of-type")[:2]]
    relative_mae = f"{100 * (baseline - selected) / baseline:.1f}%"
    for page in (homepage, documents[ROOT / "research.html"], urban):
        if relative_mae not in page.get_text():
            failures.append(f"UrbanTwin relative MAE should be {relative_mae} on {page.title.get_text()}")

    deepfake = documents[ROOT / "case-studies/deepfake.html"]
    scores = [float(tag.get_text(strip=True).strip("+%").split()[0])
              for tag in deepfake.select(".metrics .metric strong")[:3]]
    if len(scores) != 3 or round(scores[1] - scores[0], 2) != scores[2]:
        failures.append("Deepfake clean accuracy difference")
    for slug, file, source_pages in [
        ("bp-adam", "BP_Adam.pdf", [3]),
        ("glucose-bmi", "Glucose_BMI_Diabetes_Statistical_Inference.pdf", [3, 4]),
        ("interior-point", "Primal_Dual_Interior_Point_Algorithms.pdf", [2]),
        ("deepfake", "Deepfake_Optimization_and_Explainability.pdf", [1, 3, 4])
    ]:
        with pymupdf.open(ROOT / "assets" / file) as pdf:
            page_text = " ".join(pdf[p - 1].get_text() for p in source_pages)
        for cell in documents[ROOT / f"case-studies/{slug}.html"].select("table tbody td"):
            for value in re.findall(r"(?<![\d.])\d+(?:\.\d+)?", cell.get_text()):
                if not re.search(r"(?<![\d.])" + re.escape(value) + r"(?![\d.])", page_text):
                    failures.append(f"{slug}: table value {value} missing from source pages")

    def request(url):
        try:
            with requests.get(url, stream=True, timeout=18) as response:
                status = response.status_code
                fragment = unquote(urlsplit(url).fragment)
                if status == 200 and fragment and "github.com/" in url:
                    html = BeautifulSoup(response.content, "html.parser")
                    if not any(html.find(id=name) for name in (fragment, "user-content-" + fragment)):
                        return url, "fragment unconfirmed"
                return url, status
        except requests.RequestException as error:
            return url, type(error).__name__

    external_results = {}
    if external:
        with ThreadPoolExecutor(max_workers=6) as pool:
            external_results = dict(pool.map(request, sorted(urls)))
    unconfirmed = {url: status for url, status in external_results.items() if status != 200}
    return {"html_files": len(pages), "internal_references": refs, "pdfs": len(manifest["pdf_inventory"]),
            "evidence_records": len(manifest["claims"]), "failures": failures, "external_unconfirmed": unconfirmed, "external": external_results}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--external", action="store_true")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = check_site(args.external)
    out = json.dumps(result, ensure_ascii=False, indent=2)
    if args.output:
        args.output.write_text(out + "\n", encoding="utf8")
    print(out)
    raise SystemExit(bool(result["failures"] or result["external_unconfirmed"]))
