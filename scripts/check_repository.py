"""Reject data and model artifacts; check internal links and public metadata."""
from pathlib import Path
import re
import subprocess
from urllib.parse import unquote, urlsplit
from html.parser import HTMLParser
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
URL = "https://brajesh31-dev.github.io/Diabetes-Prediction/"
ALLOWED_SUFFIXES = {".py", ".md", ".txt", ".yml", ".yaml", ".html", ".css", ".js", ".svg", ".xml"}
ROOT_FILES = {".gitignore", "README.md", "ROADMAP.md", "requirements.txt", "SECURITY.md", "CONTRIBUTING.md", "CHANGELOG.md", "LICENSE", "THIRD_PARTY_NOTICES.md", "CODE_OF_CONDUCT.md", "SUPPORT.md", "CITATION.cff", "GOVERNANCE.md", "MAINTAINERS.md"}
ROOT_DIRS = {"diabetes_lab", "tests", "scripts", "site", "assets", "docs", ".github"}


class Metadata(HTMLParser):
    def __init__(self):
        super().__init__()
        self.meta, self.links, self.tags = {}, {}, set()

    def handle_starttag(self, tag, attrs):
        self.tags.add(tag)
        attrs = dict(attrs)
        if tag == "meta":
            key = attrs.get("name") or attrs.get("property")
            if key:
                self.meta[key] = attrs.get("content")
        if tag == "link":
            self.links[attrs.get("rel")] = attrs.get("href")


def main():
    tracked = subprocess.check_output(["git", "ls-files", "-z"], cwd=ROOT).decode().split("\0")
    paths = [Path(s) for s in tracked if s]
    for path in paths:
        if str(path) in ROOT_FILES:
            continue
        if path.parts[0] not in ROOT_DIRS or path.suffix.lower() not in ALLOWED_SUFFIXES:
            raise SystemExit(f"Unexpected tracked path: {path}")
        if (ROOT / path).is_symlink():
            raise SystemExit(f"Tracked symlink: {path}")
    links = 0
    for path in paths:
        if path.suffix != ".md":
            continue
        fenced = False
        for line in (ROOT / path).read_text().splitlines():
            if re.match(r"^\s*(```|~~~)", line):
                fenced = not fenced
                continue
            if fenced:
                continue
            for link in re.findall(r"!?\[[^\]\n]*\]\(([^\s)]+)\)", line):
                parts = urlsplit(link)
                if parts.scheme or parts.netloc or not parts.path:
                    continue
                target = (ROOT / path.parent / unquote(parts.path)).resolve()
                if not target.is_relative_to(ROOT) or not target.exists():
                    raise SystemExit(f"Broken local link: {path}: {link}")
                links += 1
    p = Metadata()
    p.feed((ROOT / "site/index.html").read_text())
    if not (p.links.get("canonical") == p.meta.get("og:url") == URL and
            p.meta.get("author") == "Brajesh Kumar" and
            p.links.get("stylesheet") == "style.css" and p.links.get("icon") == "assets/logo.svg" and
            not p.tags.intersection({"form", "input", "textarea", "select", "video", "iframe"})):
        raise SystemExit("Invalid public metadata or unexpected input elements")
    sitemap = ET.parse(ROOT / "site/sitemap.xml")
    if [e.text for e in sitemap.findall("{*}url/{*}loc")] != [URL]:
        raise SystemExit("Invalid canonical sitemap")
    print(f"PASS {len(paths)} tracked paths, {links} local Markdown paths, SEO and no input forms")


if __name__ == "__main__":
    main()
