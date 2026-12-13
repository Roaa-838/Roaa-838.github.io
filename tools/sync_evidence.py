"""Render the evidence disclosures from the reviewed claim manifest."""
import argparse
from html import escape
import json
from pathlib import Path

from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[1]


def disclosure(records, prefix):
    items = []
    for record in records:
        links = []
        for source in record["sources"]:
            artifact = source["artifact"]
            href = artifact if artifact.startswith("https://") else prefix + artifact
            label = source["locator"]
            if pages := source.get("pages"):
                href += f"#page={pages[0]}"
                label += " (PDF " + ", ".join(str(page) for page in pages) + ")"
            links.append(f'<a href="{escape(href, quote=True)}">{escape(label)}</a>')
        items.append(f'<li id="evidence-{escape(record["id"])}"><p>{escape(record["claim"])}</p>'
                     f'<p class="scope">{" · ".join(links)}</p></li>')
    return BeautifulSoup('<details class="source-notes"><summary>Evidence and source notes</summary><ul>'
                         + "".join(items) + "</ul></details>", "html.parser").details


def sync(check=False):
    manifest = json.loads((ROOT / "review/evidence-manifest.json").read_text(encoding="utf8"))
    stale = []
    for project, page in manifest["public_pages"].items():
        path = ROOT / page
        document = BeautifulSoup(path.read_text(encoding="utf8"), "html.parser")
        notes = document.select_one("details.source-notes")
        if not notes:
            raise ValueError(f"Missing evidence disclosure in {page}")
        records = [claim for claim in manifest["claims"] if claim["project"] == project]
        fresh = disclosure(records, "" if project == "profile" else "../")
        if notes == fresh:
            continue
        stale.append(page)
        if not check:
            notes.replace_with(fresh)
            path.write_text(str(document).rstrip() + "\n", encoding="utf8")
    if stale and check:
        raise SystemExit("Refresh evidence disclosures: " + ", ".join(stale))


if __name__ == "__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("--check", action="store_true")
    sync(cli.parse_args().check)
