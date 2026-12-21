"""Check rendered pages with Playwright and an explicitly supplied local axe-core bundle."""
import argparse
from contextlib import contextmanager
from functools import partial
from http.server import ThreadingHTTPServer
from pathlib import Path
from threading import Thread
import json

from playwright.sync_api import TimeoutError as PlaywrightTimeoutError, sync_playwright
from RangeHTTPServer import RangeRequestHandler


class QuietHandler(RangeRequestHandler):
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


def decode_images(page):
    """Request lazy assets and wait for decode and a paint before inspecting the page."""
    return page.evaluate("""async () => {
        const failures = [];
        await Promise.all(Array.from(document.images, async img => {
            img.loading = 'eager';
            try {
                await img.decode();
                if (!img.naturalWidth || !img.naturalHeight) throw Error();
            } catch { failures.push(img.getAttribute('src')); }
        }));
        await document.fonts.ready;
        await new Promise(done => requestAnimationFrame(() => requestAnimationFrame(done)));
        return failures;
    }""")


def first_viewport(page):
    return page.evaluate("""() => Object.fromEntries(Object.entries({
        portrait: '.home-portrait', degree: '.degree', firstProject: '.thesis-copy h3',
        dashboard: '.demo-plate img'
    }).map(([key, selector]) => {
        const rect = document.querySelector(selector).getBoundingClientRect();
        return [key, {top: Math.round(rect.top), bottom: Math.round(rect.bottom),
            visible: rect.width > 0 && rect.height > 0 && rect.top < innerHeight && rect.bottom > 0}];
    }))""")


def run(args):
    root = args.root.resolve()
    paths = sorted([*root.glob("*.html"), *root.glob("case-studies/*.html")])
    failures = []
    issues = []
    geometry = {}
    video_metadata = {}
    media_checks = 0
    images_checked = 0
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
                bad_images = decode_images(page)
                images_checked += page.locator("img").count()
                failures.extend([width, rel, "image decode", src] for src in bad_images)
                if rel == "index.html":
                    geometry[str(width)] = first_viewport(page)
                    if width == 390 and not all(item["visible"] for item in geometry[str(width)].values()):
                        failures.append([width, rel, "mobile first viewport"])
                    overlap = page.locator(".work-card .project-plate img").evaluate_all("""images =>
                        images.filter(image => image.getBoundingClientRect().bottom >
                            image.closest("figure").querySelector("figcaption").getBoundingClientRect().top + 1)
                            .map(image => image.getAttribute("src"))""")
                    failures.extend([width, rel, "image overlaps caption", src] for src in overlap)
                    for selector in ("a[href='research.html']", "a[href='engineering.html']"):
                        if not page.locator(".home-hero " + selector).is_visible():
                            failures.append([width, rel, "audience navigation"])
                if rel == "case-studies/sumoflow.html" and width == 390:
                    for selector, attr in [("video source", "src"), ("video track", "src"), ("video", "poster")]:
                        target = page.locator(selector).get_attribute(attr)
                        response = page.request.head(f"{base}/case-studies/{target}")
                        if not response.ok:
                            failures.append([width, rel, "media HTTP", target, response.status])
                        media_checks += 1
                    source = page.locator("video source").get_attribute("src")
                    probe = page.request.get(f"{base}/case-studies/{source}", headers={"Range": "bytes=0-1"})
                    if probe.status != 206 or len(probe.body()) != 2:
                        failures.append([width, rel, "video byte range", probe.status])
                    probe.dispose()
                    video_metadata = page.locator("video").evaluate("""async video => {
                        const supported = video.canPlayType('video/mp4; codecs="avc1.4D0420"');
                        if (!supported) return {supported: false};
                        return await new Promise(resolve => {
                            const timer = setTimeout(() => finish({error: "metadata timeout",
                                readyState: video.readyState, networkState: video.networkState}), 15000);
                            function finish(data) { clearTimeout(timer); resolve({supported: true, ...data}); }
                            video.addEventListener("error", () => finish({error: "media error"}), {once: true});
                            video.addEventListener("loadedmetadata", () => finish({
                                width: video.videoWidth, height: video.videoHeight, seconds: video.duration
                            }), {once: true});
                            video.preload = "metadata";
                            video.load();
                        });
                    }""")
                    if video_metadata["supported"] and not all(
                        video_metadata.get(key, 0) > 0 for key in ("width", "height", "seconds")
                    ):
                        failures.append([width, rel, "video metadata", video_metadata])
                page.keyboard.press("Tab")
                if page.locator("a.skip:focus").count() != 1:
                    failures.append([width, rel, "keyboard skip link"])
                else:
                    target = f"{base}/{rel}#main"
                    page.keyboard.press("Enter")
                    try:
                        # Chromium can deliver the fragment navigation after keyup.
                        page.wait_for_url(target, timeout=3000)
                    except PlaywrightTimeoutError:
                        failures.append([width, rel, "skip link activation"])
                notes = page.locator("details.source-notes")
                if notes.count():
                    notes.locator("summary").focus()
                    page.keyboard.press("Enter")
                    if not notes.evaluate("el => el.open"):
                        failures.append([width, rel, "evidence disclosure"])
                for summary in page.locator(".run-note summary").all():
                    summary.focus()
                    page.keyboard.press("Enter")
                    if not summary.evaluate("el => el.parentElement.open"):
                        failures.append([width, rel, "project disclosure"])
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
                    if decode_images(page):
                        failures.append([width, rel, "image decode before screenshot"])
                    args.screenshots.mkdir(exist_ok=True, parents=True)
                    page.screenshot(path=args.screenshots / f"{args.label}-{captures[rel]}-{width}.png")
                    if rel == "index.html" and width == 1440:
                        page.locator(".work-grid").screenshot(
                            path=args.screenshots / f"{args.label}-featured-grid.png",
                            style=".site-header { position: static; }",
                        )
            page.close()
        browser.close()
    return {"browser":args.engine, "version":version, "widths":args.widths, "pages":len(paths),
            "images_checked":images_checked, "media_checks":media_checks, "video_metadata":video_metadata, "first_viewport":geometry,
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
