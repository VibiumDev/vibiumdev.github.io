#!/usr/bin/env python3
"""Generate public llms.txt assets for the Vibium documentation.

Usage:
    python3 scripts/build_llms_txt.py [--output PATH]

The generated `llms.txt` follows https://llmstxt.org/: a concise Markdown
index with an H1, summary blockquote, optional notes, and H2-delimited lists
of links to Markdown resources.

For agents that still want one large context file, the script also writes
`llms-full.txt`, which concatenates the ordered source docs.
"""

from __future__ import annotations

import argparse
import datetime as _dt
import json
import os
import re
import shutil
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Doc:
    """A Markdown document that should be exposed through llms.txt."""

    path: str
    section: str


REPO_ROOT = Path(__file__).resolve().parent.parent

# The home, pricing and other product pages: finished static files, edited in place.
MARKETING_DIR = REPO_ROOT / "site" / "marketing"


def tree(directory: str, section: str) -> list[Doc]:
    """Every page directly under docs/<directory>, index first."""
    base = REPO_ROOT / "docs" / directory
    pages = sorted(base.glob("*.md"), key=lambda p: (p.name != "index.md", p.name))
    return [
        Doc(p.relative_to(REPO_ROOT).as_posix(), section)
        for p in pages
        if not p.name.startswith("_")
    ]


# Ordered list of doc files, relative to the repo root. Top-level pages are
# listed by hand; surface directories register every page they contain, so a
# new page there gets its llms.txt entry and Markdown mirrors automatically.
DOCS: list[Doc] = [
    Doc("README.md", "Optional"),
    Doc("docs/introduction.md", "Docs"),
    Doc("docs/installation.md", "Docs"),
    Doc("docs/quickstart.md", "Docs"),
    Doc("docs/concepts.md", "Docs"),
    Doc("docs/troubleshooting.md", "Docs"),
    Doc("docs/faq.md", "Docs"),
    Doc("docs/nightly.md", "Docs"),
    Doc("docs/tutorial.md", "Guides"),
    Doc("docs/run-and-check.md", "Guides"),
    Doc("docs/ai-providers.md", "Guides"),
    Doc("docs/using-firefox.md", "Guides"),
    Doc("docs/sessions.md", "Guides"),
    Doc("docs/recording.md", "Guides"),
    Doc("docs/scripting.md", "Guides"),
    *tree("guides", "How-to"),
    *tree("cloud-browsers", "Cloud"),
    *tree("cloud-computers", "Cloud"),
    *tree("explanation", "How it works"),
    *tree("cli", "CLI"),
    *tree("mcp", "MCP"),
    *tree("libraries", "Libraries"),
    *tree("libraries/javascript", "JavaScript"),
    *tree("libraries/python", "Python"),
    *tree("libraries/java", "Java"),
    *tree("reference", "Reference"),
    *tree("commands", "Command Reference"),
    Doc("docs/contributing.md", "Optional"),
]

SECTION_ORDER = (
    "Vibium Station", "Docs", "Guides", "How-to", "Cloud", "How it works", "CLI", "MCP", "Libraries", "JavaScript", "Python",
    "Java", "Reference", "Command Reference", "Skills", "Optional",
)

# Sections every surface bundle carries, and the sections each one adds.
SHARED_SECTIONS = {"Docs", "Guides"}
SURFACE_SECTIONS: dict[str, set[str]] = {
    "cli": {"CLI", "Command Reference"},
    "mcp": {"MCP"},
    "javascript": {"Libraries", "JavaScript"},
    "python": {"Libraries", "Python"},
    "java": {"Libraries", "Java"},
}

# Pages that moved. The old Markdown URLs keep answering with a pointer.
MOVED: dict[str, str] = {
    "docs/client-libraries.md": "docs/libraries/index.md",
    "docs/mcp-integration.md": "docs/mcp/index.md",
    "docs/getting-started.md": "docs/cli/index.md",
}

FRONTMATTER_RE = re.compile(r"\A---\n(?P<frontmatter>.*?)\n---\n", re.DOTALL)
TITLE_RE = re.compile(r"^title:\s*(?P<title>.+?)\s*$", re.MULTILINE)
DESCRIPTION_RE = re.compile(r"^description:\s*(?P<description>.+?)\s*$", re.MULTILINE)
LINK_ITEM_RE = re.compile(r"-\s+\[[^\]]+\]\([^)]+\)(?::\s+.+)?$")
MARKDOWN_LINK_RE = re.compile(r"\[([^\]]+)\]\([^)]+\)")
MARKDOWN_EMPHASIS_RE = re.compile(r"[*_]{1,3}([^*_]+)[*_]{1,3}")
FIRST_SENTENCE_RE = re.compile(r"^(.+?[.!?])(?:\s|$)")

PROJECT_TITLE = "Vibium"
PROJECT_SUMMARY = "Browser automation for AI agents and humans, built on WebDriver BiDi."


def normalize_base_path(value: str) -> str:
    trimmed = value.strip()
    if not trimmed or trimmed == "/":
        return ""
    return "/" + trimmed.strip("/")


def site_origin() -> str:
    site = os.environ.get("SITE_URL", "https://vibium.com").strip().rstrip("/")
    base = normalize_base_path(os.environ.get("BASE_PATH", "/"))
    return f"{site}{base}"


def strip_frontmatter(text: str) -> tuple[str | None, str]:
    match = FRONTMATTER_RE.match(text)
    if not match:
        return None, text

    frontmatter = match.group("frontmatter")
    title_match = TITLE_RE.search(frontmatter)
    title = title_match.group("title").strip("\"'") if title_match else None
    return title, text[match.end() :]


def frontmatter_description(text: str) -> str | None:
    match = FRONTMATTER_RE.match(text)
    found = DESCRIPTION_RE.search(match.group("frontmatter")) if match else None
    if not found:
        return None
    value = found.group("description")
    return json.loads(value) if value.startswith('"') else value.strip("'")


def metadata(path: Path) -> tuple[str, str]:
    text = path.read_text(encoding="utf-8")
    title, body = strip_frontmatter(text)
    lines = body.splitlines()
    described = frontmatter_description(text)

    if title is None:
        for i, line in enumerate(lines):
            if line.startswith("# "):
                title = line[2:].strip()
                lines = lines[i + 1 :]
                break

    if title is None:
        title = path.stem.replace("-", " ").title()

    paragraphs: list[str] = []
    current: list[str] = []
    in_fence = False
    for raw_line in lines:
        line = raw_line.strip()
        if line.startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        if not line:
            if current:
                paragraphs.append(" ".join(current))
                current = []
            continue
        if line.startswith(("#", "-", ">", "|", "<")):
            if current:
                paragraphs.append(" ".join(current))
                current = []
            continue
        current.append(line)
    if current:
        paragraphs.append(" ".join(current))

    desc = described or summarize(
        paragraphs[0] if paragraphs else "Vibium documentation."
    )
    return title, desc


def summarize(text: str, max_len: int = 180) -> str:
    text = MARKDOWN_LINK_RE.sub(r"\1", text)
    text = MARKDOWN_EMPHASIS_RE.sub(r"\1", text)
    text = " ".join(text.split())

    sentence = FIRST_SENTENCE_RE.match(text)
    if sentence:
        text = sentence.group(1)

    if len(text) <= max_len:
        return text

    shortened = text[: max_len - 3].rsplit(" ", 1)[0]
    return shortened.rstrip(".,;:") + "..."


def markdown_url(origin: str, rel: str) -> str:
    return f"{origin}/llms/{rel}"


def build_llms_txt(repo_root: Path, docs: list[Doc]) -> str:
    origin = site_origin()
    lines = [
        f"# {PROJECT_TITLE}",
        "",
        f"> {PROJECT_SUMMARY}",
        "",
        "This file is a curated index of the Vibium documentation for LLMs. "
        "The linked files are clean Markdown copies generated from the "
        "canonical repository docs. Vibium Station, dedicated real phones for "
        "AI agents, has its own section.",
        "",
        "Use `llms-full.txt` when a single expanded context file is more useful "
        "than following individual links. Per-surface bundles hold the shared "
        "docs plus one surface: `llms-cli.txt`, `llms-mcp.txt`, "
        "`llms-javascript.txt`, `llms-python.txt`, `llms-java.txt`.",
        "",
    ]

    sections: dict[str, list[str]] = {}
    missing: list[str] = []
    for doc in docs:
        path = repo_root / doc.path
        if not path.is_file():
            missing.append(doc.path)
            continue
        title, desc = metadata(path)
        sections.setdefault(doc.section, []).append(
            f"- [{title}]({markdown_url(origin, doc.path)}): {desc}"
        )

    if missing:
        raise SystemExit(
            "build_llms_txt: missing files referenced in DOCS:\n  - "
            + "\n  - ".join(missing)
        )

    # Product pages publish their Markdown at the site root: /pricing.md.
    station = sorted(
        MARKETING_DIR.glob("*.md"), key=lambda p: (p.name != "index.md", p.name)
    )
    for path in station:
        title, desc = metadata(path)
        sections.setdefault("Vibium Station", []).append(
            f"- [{title}]({origin}/{path.name}): {desc}"
        )

    sections["Skills"] = [
        f"- [Agent guide]({origin}/AGENTS.md): Install, configure, and "
        "drive Vibium; machine-readable endpoints, including "
        f"{origin}/commands.json, {origin}/api.json, and {origin}/mcp-tools.json.",
        f"- [Browser skill]({origin}/skills/browser.md): The full Vibium "
        "browser-automation skill, as installed by vibium add-skill.",
        f"- [Check skill]({origin}/skills/check.md): The independent "
        "acceptance-check skill for PASS/FAIL/REVIEW verdicts.",
    ]
    for section in SECTION_ORDER:
        items = sections.get(section)
        if not items:
            continue
        lines.append(f"## {section}")
        lines.append("")
        lines.extend(items)
        lines.append("")

    text = "\n".join(lines).rstrip() + "\n"
    validate_llms_txt(text)
    return text


def surface_docs(surface: str) -> list[Doc]:
    wanted = SHARED_SECTIONS | SURFACE_SECTIONS[surface]
    return [doc for doc in DOCS if doc.section in wanted]


def moved_stub(old: str, new: str) -> str:
    """Markdown left at a moved page's old path."""
    title, _ = metadata(REPO_ROOT / new)
    link = os.path.relpath(new, start=os.path.dirname(old))
    return f"---\ntitle: {title} (moved)\n---\n\nThis page moved to [{title}]({link}).\n"


def build_llms_full(repo_root: Path, docs: list[Doc], surface: str | None = None) -> str:
    parts: list[str] = []
    generated_at = _dt.datetime.now(_dt.timezone.utc).strftime(
        "%Y-%m-%d %H:%M:%S UTC"
    )
    if surface:
        scope = (
            f"This file holds the core Vibium docs plus the {surface} surface, "
            "for agents that use only that surface. How-to guides, cloud "
            "guides, and explanations are listed in `/llms.txt`; the complete "
            "set is `/llms-full.txt`."
        )
    else:
        scope = (
            "This file is a single-document concatenation of the Vibium "
            "documentation for agent consumption. Per-surface bundles are at "
            "`/llms-<surface>.txt` (cli, mcp, javascript, python, java)."
        )
    parts.append(
        "\n".join(
            [
                "# Vibium Documentation Context",
                "",
                PROJECT_SUMMARY,
                "",
                scope,
                "It is generated from the Markdown sources by "
                "`scripts/build_llms_txt.py`. Edit the sources, not this file.",
                "",
                "The spec-compliant llms.txt index is available at `/llms.txt`.",
                "",
                f"Generated: {generated_at}",
                "",
            ]
        )
    )

    missing: list[str] = []
    for doc in docs:
        path = repo_root / doc.path
        if not path.is_file():
            missing.append(doc.path)
            continue
        body = path.read_text(encoding="utf-8").rstrip() + "\n"
        parts.append(f"\n\n--- file: {doc.path} ---\n\n")
        parts.append(body)

    if missing:
        raise SystemExit(
            "build_llms_txt: missing files referenced in DOCS:\n  - "
            + "\n  - ".join(missing)
        )

    return "".join(parts)


def validate_llms_txt(text: str) -> None:
    lines = text.splitlines()
    if not lines or not lines[0].startswith("# ") or lines[0].startswith("## "):
        raise SystemExit("build_llms_txt: llms.txt must start with a single H1")

    in_file_list = False
    h2_count = 0
    for lineno, line in enumerate(lines[1:], start=2):
        if line.startswith("# "):
            raise SystemExit(f"build_llms_txt: unexpected H1 on line {lineno}")
        if line.startswith("###"):
            raise SystemExit(
                f"build_llms_txt: only H1 and H2 headings are allowed; line {lineno}"
            )
        if line.startswith("## "):
            in_file_list = True
            h2_count += 1
            continue
        if not line.strip():
            continue
        if in_file_list and not LINK_ITEM_RE.fullmatch(line):
            raise SystemExit(
                "build_llms_txt: H2 sections must contain only markdown link "
                f"list items; line {lineno}: {line}"
            )

    if h2_count == 0:
        raise SystemExit("build_llms_txt: expected at least one H2 file-list section")


def mirror_markdown(repo_root: Path, docs: list[Doc], public_dir: Path) -> int:
    mirror_dir = public_dir / "llms"
    if mirror_dir.exists():
        shutil.rmtree(mirror_dir)

    count = 0
    for doc in docs:
        src = repo_root / doc.path
        target = mirror_dir / doc.path
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(src, target)
        count += 1

    for old, new in MOVED.items():
        target = mirror_dir / old
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(moved_stub(old, new), encoding="utf-8")
        count += 1

    return count


def write_outputs(repo_root: Path, output: Path, llms_text: str, full_text: str) -> None:
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(llms_text, encoding="utf-8")

    full_output = output.with_name("llms-full.txt")
    full_output.write_text(full_text, encoding="utf-8")
    for surface in SURFACE_SECTIONS:
        bundle = build_llms_full(repo_root, surface_docs(surface), surface)
        output.with_name(f"llms-{surface}.txt").write_text(bundle, encoding="utf-8")
    mirror_count = mirror_markdown(repo_root, DOCS, output.parent)

    size_kb = len(llms_text.encode("utf-8")) / 1024
    full_size_kb = len(full_text.encode("utf-8")) / 1024
    display_output = (
        output.relative_to(repo_root) if output.is_relative_to(repo_root) else output
    )
    display_full_output = (
        full_output.relative_to(repo_root)
        if full_output.is_relative_to(repo_root)
        else full_output
    )
    print(
        f"wrote {display_output} ({len(DOCS)} links, {size_kb:.1f} KB) "
        f"and {display_full_output} ({full_size_kb:.1f} KB)"
    )
    mirror_dir = output.parent / "llms"
    display_mirror_dir = (
        mirror_dir.relative_to(repo_root)
        if mirror_dir.is_relative_to(repo_root)
        else mirror_dir
    )
    print(f"mirrored {mirror_count} markdown files -> {display_mirror_dir}/")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "--output",
        "-o",
        default=None,
        help="Output path (default: <repo_root>/site/public/llms.txt).",
    )
    args = parser.parse_args()

    # Repo root is the parent of the `scripts/` directory containing this file.
    repo_root = Path(__file__).resolve().parent.parent
    output = (
        Path(args.output).resolve()
        if args.output
        else repo_root / "site" / "public" / "llms.txt"
    )

    llms_text = build_llms_txt(repo_root, DOCS)
    full_text = build_llms_full(repo_root, DOCS)
    write_outputs(repo_root, output, llms_text, full_text)


if __name__ == "__main__":
    main()
