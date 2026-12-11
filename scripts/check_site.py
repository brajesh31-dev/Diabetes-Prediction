"""Local or exact-SHA live browser verification with strict request allowlist."""
import argparse
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from tempfile import TemporaryDirectory
from threading import Thread
from urllib.parse import urlsplit

from playwright.sync_api import sync_playwright, expect
from scripts.build_site import build, ALLOWLIST, verify_aggregate

LIVE = "https://brajesh31-dev.github.io/Diabetes-Prediction/"


def verify(browser, url, sha, width, height):
    context = browser.new_context(viewport={"width": width, "height": height},
                                  has_touch=width < 500, reduced_motion="reduce",
                                  service_workers="block")
    page = context.new_page()
    origin = urlsplit(url)
    unexpected, errors, failures, requests = [], [], [], []
    def allowed(value):
        dest = urlsplit(value)
        return ((dest.scheme, dest.netloc) == (origin.scheme, origin.netloc)
                and dest.path.startswith(origin.path)
                and dest.path.removeprefix(origin.path) in ALLOWLIST | {""}
                and not dest.query)
    def route_request(route):
        if allowed(route.request.url):
            route.continue_()
        else:
            unexpected.append(route.request.url)
            route.abort()
    page.route("**/*", route_request)
    page.on("request", lambda req: requests.append(req.url))
    page.on("pageerror", lambda err: errors.append(str(err)))
    page.on("response", lambda res: failures.append(res.url) if res.status >= 400 else None)
    page.add_init_script("""window.deviceCalls=0;
    Object.defineProperty(navigator,'mediaDevices',{value:{getUserMedia:async()=>{
       window.deviceCalls++;throw Error('Device access forbidden');}}});""")
    response = page.goto(url, wait_until="networkidle")
    assert response and response.ok
    expect(page.locator("#build-status")).to_have_text("Synthetic aggregate results loaded.")
    expect(page.locator("#commit")).to_have_text("Source commit: " + sha)
    expect(page.locator("#samples")).to_have_text("600")
    expect(page.locator("#train")).to_have_text("480")
    expect(page.locator("#test")).to_have_text("120")
    assert page.locator("form,input,textarea,select,iframe,video").count() == 0
    assert page.locator("#results tr").count() == 4
    assert page.locator("#missing meter").count() == 6
    res = context.request.get(url + "metrics.json", max_redirects=0)
    assert res.ok
    metrics = res.json()
    verify_aggregate(metrics)
    page.keyboard.press("Tab")
    expect(page.locator(".skip")).to_be_focused()
    page.keyboard.press("Enter")
    expect(page.locator("#main")).to_be_focused()
    for model in metrics["models"]:
        button = page.locator(f'button[data-id="{model["id"]}"]')
        button.focus()
        assert button.evaluate("(e)=>getComputedStyle(e).outlineStyle==='solid'")
        page.keyboard.press("Enter")
        expect(button).to_have_attribute("aria-pressed", "true")
        assert page.locator("#models button[aria-pressed=true]").count() == 1
        expect(page.locator("#matrix-caption")).to_have_text(model["name"] + " — synthetic confusion matrix")
        for r in range(2):
            for c in range(2):
                expect(page.locator(f"#m{r}{c}")).to_have_text(str(model["confusion"][r][c]))
        expect(page.locator("#model-status")).to_contain_text(model["name"])
    if width < 500:
        page.locator('button[data-id="baseline"]').tap()
        expect(page.locator('button[data-id="baseline"]')).to_have_attribute("aria-pressed", "true")
    assert page.evaluate("matchMedia('(prefers-reduced-motion: reduce)').matches")
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
    assert page.evaluate("window.deviceCalls") == 0
    assert not unexpected and all(allowed(req) for req in requests), unexpected
    assert not errors and not failures, (errors, failures)
    context.close()
    print(f"PASS showcase {width}x{height}: exact SHA, aggregate metrics, keyboard/focus, selection, no input/device access/external requests")


def checks(url, sha):
    with sync_playwright() as p:
        browser = p.chromium.launch()
        for width, height in [(1440, 900), (390, 844)]:
            verify(browser, url, sha, width, height)
        browser.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--live", action="store_true")
    parser.add_argument("--expected-sha")
    args = parser.parse_args()
    if args.live:
        if not args.expected_sha:
            parser.error("--live requires --expected-sha")
        checks(LIVE, args.expected_sha)
    else:
        with TemporaryDirectory() as temp:
            sha = build(Path(temp) / "Diabetes-Prediction")
            server = ThreadingHTTPServer(("127.0.0.1", 0), partial(SimpleHTTPRequestHandler, directory=temp))
            Thread(target=server.serve_forever, daemon=True).start()
            try:
                checks(f"http://127.0.0.1:{server.server_port}/Diabetes-Prediction/", sha)
            finally:
                server.shutdown()
