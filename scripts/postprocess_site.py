#!/usr/bin/env python3
"""Apply generated-site polish that Astro/Starlight do not emit directly."""

from __future__ import annotations

import datetime as _dt
import hashlib
import html
import json
import re
import shutil
import xml.etree.ElementTree as ET
from pathlib import Path

from build_llms_txt import DOCS, MARKETING_DIR, MOVED, metadata, moved_stub, site_origin, strip_frontmatter


PRE_RE = re.compile(r"<pre(?P<attrs>[^>]*)data-language=\"(?P<lang>[^\"]+)\"(?P<after>[^>]*)>")
URL_RE = re.compile(r"<url>(?P<body>.*?)</url>")
SITEMAP_NS = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}
# JSON endpoints for agents. Astro's sitemap only lists HTML pages.
MACHINE_ENDPOINTS = ("commands.json", "api.json", "mcp-tools.json")


def yaml_scalar(value: str) -> str:
    return '"' + value.replace("\\", "\\\\").replace('"', '\\"') + '"'


def today() -> str:
    return _dt.datetime.now(_dt.timezone.utc).strftime("%Y-%m-%d")


def repo_root() -> Path:
    return Path(__file__).resolve().parent.parent


def doc_version(root: Path) -> str:
    import json

    manifest = root / "site" / "public" / "commands.json"
    if manifest.is_file():
        version = json.loads(manifest.read_text()).get("stableVersion")
        if version:
            return f"vibium {version}"
    return "vibium-docs"


DOC_VERSION = doc_version(Path(__file__).resolve().parent.parent)


def mirror_markdown_page(src: Path, target: Path, last_updated: str) -> None:
    title, description = metadata(src)
    _, body = strip_frontmatter(src.read_text(encoding="utf-8"))
    frontmatter = "\n".join(
        [
            "---",
            f"title: {yaml_scalar(title)}",
            f"description: {yaml_scalar(description)}",
            f"doc_version: {yaml_scalar(DOC_VERSION)}",
            f"last_updated: {last_updated}",
            "---",
            "",
        ]
    )
    target.parent.mkdir(parents=True, exist_ok=True)
    sitemap = "\n\n## Sitemap\n\n- [LLM docs index](/llms.txt)\n"
    target.write_text(frontmatter + body.lstrip().rstrip() + sitemap, encoding="utf-8")


def write_markdown_mirrors(root: Path, dist: Path, last_updated: str) -> int:
    count = 0
    mirror_markdown_page(root / "README.md", dist / "index.md", last_updated)
    count += 1
    mirror_markdown_page(root / "docs" / "index.mdx", dist / "docs.md", last_updated)
    mirror_markdown_page(root / "docs" / "index.mdx", dist / "docs" / "index.md", last_updated)
    count += 2

    for doc in DOCS:
        if doc.path == "README.md":
            continue
        src = root / doc.path
        targets = [dist / doc.path]
        if doc.path.endswith("/index.md"):
            targets.append(dist / (doc.path[: -len("/index.md")] + ".md"))
        for target in targets:
            mirror_markdown_page(src, target, last_updated)
            count += 1

    for old, new in MOVED.items():
        target = dist / old
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(moved_stub(old, new), encoding="utf-8")
        count += 1

    return count


def publish_marketing(dist: Path) -> int:
    """Copy the home, pricing and other product pages over the built site.

    They are a finished static export (see site/marketing-README.md), so Astro
    does not build them. This runs after the docs mirrors are written: the
    export's index.md replaces the README mirror as the home page's Markdown.
    """
    shutil.copytree(MARKETING_DIR, dist, dirs_exist_ok=True)

    # The reference generator owns the skills index; add the phone skill to it.
    skill = MARKETING_DIR / ".well-known" / "agent-skills" / "vibium" / "SKILL.md"
    text = skill.read_text(encoding="utf-8")
    description = re.search(r"^description:\s*(.+)$", text, re.M)
    index_path = dist / ".well-known" / "agent-skills" / "index.json"
    index = json.loads(index_path.read_text(encoding="utf-8"))
    index["skills"] = [s for s in index["skills"] if s["name"] != "vibium"] + [
        {
            "name": "vibium",
            "description": description.group(1).strip() if description else "",
            "url": "/.well-known/agent-skills/vibium/SKILL.md",
            "license": "Apache-2.0",
            "sha256": hashlib.sha256(text.encode()).hexdigest(),
        }
    ]
    index_path.write_text(json.dumps(index, indent=2) + "\n", encoding="utf-8")
    return len(list(MARKETING_DIR.glob("*.html")))


def marketing_paths() -> list[str]:
    """Sitemap paths of the product pages, home page first."""
    names = sorted(p.name for p in MARKETING_DIR.glob("*.html"))
    return ["" if n == "index.html" else n for n in sorted(names, key=lambda n: n != "index.html")]


def language_class(lang: str) -> str:
    cleaned = re.sub(r"[^a-zA-Z0-9-]+", "-", lang.strip().lower()).strip("-")
    return f"language-{cleaned or 'text'}"


def add_pre_language_classes(html_text: str) -> str:
    def replace(match: re.Match[str]) -> str:
        attrs = match.group("attrs")
        after = match.group("after")
        cls = language_class(match.group("lang"))
        combined_attrs = attrs + after
        class_match = re.search(r'class="([^"]*)"', combined_attrs)
        if class_match:
            classes = class_match.group(1).split()
            if cls not in classes:
                classes.append(cls)
            combined_attrs = (
                combined_attrs[: class_match.start(1)]
                + html.escape(" ".join(classes), quote=True)
                + combined_attrs[class_match.end(1) :]
            )
            return f"<pre{combined_attrs} data-language=\"{match.group('lang')}\">"
        return f"<pre class=\"{cls}\"{attrs} data-language=\"{match.group('lang')}\"{after}>"

    return PRE_RE.sub(replace, html_text)


def postprocess_html(dist: Path) -> int:
    count = 0
    for path in dist.rglob("*.html"):
        text = path.read_text(encoding="utf-8")
        updated = add_pre_language_classes(text)
        if updated != text:
            path.write_text(updated, encoding="utf-8")
            count += 1
    return count


def add_sitemap_lastmod(dist: Path, last_updated: str) -> int:
    count = 0
    endpoints = "".join(
        f"<url><loc>{site_origin()}/{name}</loc></url>"
        for name in (*marketing_paths(), *MACHINE_ENDPOINTS)
        if (dist / (name or "index.html")).is_file()
    )
    for path in dist.glob("sitemap-*.xml"):
        if path.name == "sitemap-index.xml":
            continue
        text = path.read_text(encoding="utf-8")
        if endpoints and endpoints not in text:
            text = text.replace("</urlset>", endpoints + "</urlset>")

        def replace(match: re.Match[str]) -> str:
            body = match.group("body")
            if "<lastmod>" in body:
                return match.group(0)
            return f"<url>{body}<lastmod>{last_updated}</lastmod></url>"

        path.write_text(URL_RE.sub(replace, text), encoding="utf-8")
        count += 1
    return count


def write_sitemap_markdown(dist: Path) -> int:
    pages: list[str] = []
    for path in sorted(dist.glob("sitemap-*.xml")):
        if path.name == "sitemap-index.xml":
            continue
        sitemap = ET.parse(path)
        for loc in sitemap.findall(".//sm:loc", SITEMAP_NS):
            if loc.text:
                pages.append(loc.text.strip())

    if not pages:
        return 0

    lines = ["# Sitemap", "", "HTML pages published by the Vibium documentation site.", ""]
    lines.extend(f"- [{page}]({page})" for page in pages)
    (dist / "sitemap.md").write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")
    return 1


def main() -> None:
    root = repo_root()
    dist = root / "site" / "dist"
    if not dist.is_dir():
        raise SystemExit("postprocess_site: site/dist does not exist; run Astro build first")

    last_updated = today()
    mirror_count = write_markdown_mirrors(root, dist, last_updated)
    page_count = publish_marketing(dist)
    html_count = postprocess_html(dist)
    sitemap_count = add_sitemap_lastmod(dist, last_updated)
    sitemap_md_count = write_sitemap_markdown(dist)
    print(
        "postprocessed site/dist "
        f"({page_count} product pages, {mirror_count} markdown mirrors, {html_count} html files, "
        f"{sitemap_count} sitemap files, {sitemap_md_count} sitemap.md)"
    )


if __name__ == "__main__":
    main()
