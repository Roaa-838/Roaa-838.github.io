"""Check rendered pages with Playwright and an explicitly supplied local axe-core bundle."""
import argparse
from contextlib import contextmanager
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread
import json

from playwright.sync_api import sync_playwright


class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


@contextmanager
def serve(root):
    server = ThreadingHTTPServer(("127.0.0.1", 0), partial(QuietHandler, directory=str(root)))
    thread = Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        yield f"http://127.0.0.1:{server.server_port}"
    finally:
        server.shutdown()
        server.server_close()


def run(args):
    root = args.root.resolve()
    paths = sorted([*root.glob("*.html"), *root.glob("case-studies/*.html")])
    failures = []
    issues = []
    captures = {"index.html": "home", "case-studies/sumoflow.html": "thesis", "research.html": "research"}
    with serve(root) as base, sync_playwright() as pw:
        engine = getattr(pw, args.engine)
        launch = {"headless": True}
        if args.executable:
            launch["executable_path"] = str(args.executable)
        browser = engine.launch(**launch)
        version = browser.version
        for width in args.widths:
            page = browser.new_page(viewport={"width": width, "height": 860}, reduced_motion="reduce")
            for path in paths:
                rel = path.relative_to(root).as_posix()
                response = page.goto(f"{base}/{rel}")
                if not response or response.status != 200:
                    failures.append([width, rel, "HTTP"])
                if page.evaluate("document.documentElement.scrollWidth > innerWidth"):
                    failures.append([width, rel, "horizontal overflow"])
                page.keyboard.press("Tab")
                if page.locator("a.skip:focus").count() != 1:
                    failures.append([width, rel, "keyboard skip link"])
                else:
                    page.keyboard.press("Enter")
                    if not page.url.endswith("#main"):
                        failures.append([width, rel, "skip link activation"])
                notes = page.locator("details.source-notes")
                if notes.count():
                    notes.locator("summary").focus()
                    page.keyboard.press("Enter")
                    if not notes.evaluate("el => el.open"):
                        failures.append([width, rel, "evidence disclosure"])
                if page.evaluate("document.documentElement.scrollWidth > innerWidth"):
                    failures.append([width, rel, "expanded evidence overflow"])
                if page.evaluate("getComputedStyle(document.documentElement).scrollBehavior") != "auto":
                    failures.append([width, rel, "reduced-motion preference"])
                if args.axe and width in (390, 1440):
                    page.add_script_tag(path=str(args.axe))
                    findings = page.evaluate("""async () => (await axe.run(document, {runOnly: {
                        type: 'tag', values: ['wcag2a','wcag2aa','wcag21a','wcag21aa']}})).violations
                        .map(v => ({id:v.id, targets:v.nodes.map(n=>n.target)}))""")
                    if findings:
                        issues.append([width, rel, findings])
                if rel == "case-studies/multimodal.html" and page.locator("summary").count():
                    summary = page.locator("summary").first
                    summary.focus()
                    page.keyboard.press("Enter")
                    if not summary.evaluate("el => el.parentElement.open"):
                        failures.append([width, rel, "diagram disclosure"])
                if args.screenshots and rel in captures and width in (1440, 390):
                    page.goto(f"{base}/{rel}")
                    args.screenshots.mkdir(exist_ok=True, parents=True)
                    page.screenshot(path=args.screenshots / f"{args.label}-{captures[rel]}-{width}.png")
            page.close()
        browser.close()
    return {"browser":args.engine, "version":version, "widths":args.widths, "pages":len(paths),
            "axe":bool(args.axe), "functional_failures":failures, "axe_violations":issues}


if __name__ == "__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    cli.add_argument("--engine", choices=["chromium","firefox","webkit"], default="chromium")
    cli.add_argument("--executable", type=Path)
    cli.add_argument("--widths", nargs="+", type=int, default=[320,390,768,1440])
    cli.add_argument("--axe", type=Path)
    cli.add_argument("--screenshots", type=Path)
    cli.add_argument("--label", default="after")
    cli.add_argument("--output", type=Path)
    config = cli.parse_args()
    result = run(config)
    out = json.dumps(result, indent=2)
    if config.output:
        config.output.write_text(out + "\n", encoding="utf8")
    print(out)
    raise SystemExit(bool(result["functional_failures"] or result["axe_violations"]))
