#!/usr/bin/env python3
"""Quarto post-render script: build llms.txt and llms-full.txt.

With `website: llms-txt: true`, Quarto writes a Markdown copy of every page
(`*.llms.md`) and a flat llms.txt index. This script runs after Quarto and
replaces that index with one that follows the site sidebar (its sections, order
and link text), and writes llms-full.txt, all pages joined into one file.

See https://llmstxt.org/ for the format. Standard library only, so CI needs
nothing beyond Python 3.
"""

import os
import re
import sys
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent
OUTPUT_DIR = Path(os.environ.get("QUARTO_PROJECT_OUTPUT_DIR", "_site"))
if not OUTPUT_DIR.is_absolute():
    OUTPUT_DIR = PROJECT_DIR / OUTPUT_DIR

# External links that need a login are useless to an agent.
SKIP_EXTERNAL = ("canvas.duke.edu",)

INTRO = """\
Course website for BME554L (Embedded Medical Devices) at Duke University. \
Students build embedded medical device firmware in C on the Nordic nRF52833DK \
with Zephyr RTOS (devicetree, GPIO and interrupts, timers, threads and kernel \
events, the State Machine Framework, ADC, PWM, serial buses and Bluetooth Low \
Energy) and document their work in technical reports.

Each link is a Markdown copy of a course page. Learning Modules are lecture \
slides, shown as their notes version. Labs are the lab assignments. \
[llms-full.txt]({base}llms-full.txt) has every page in one file.
"""


def read_config():
    """Return (title, description, site_url, sidebar) from _quarto.yml.

    sidebar is a list of (section, [(text, href), ...]). This is a small
    line-based reader for this site's sidebar layout, not a YAML parser.
    """
    lines = (PROJECT_DIR / "_quarto.yml").read_text().splitlines()

    def scalar(key):
        for line in lines:
            m = re.match(rf"^\s+{key}:\s*(.+?)\s*$", line)
            if m:
                return m.group(1).strip("\"'")
        return ""

    sidebar, section, pending_href = [], None, None
    in_sidebar = False
    for line in lines:
        if re.match(r"^\s+sidebar:\s*$", line):
            in_sidebar = True
            continue
        if not in_sidebar:
            continue
        if re.match(r"^\s{0,3}\S", line) or re.match(r"^\s+page-footer:", line):
            break  # left the sidebar block
        if line.lstrip().startswith("#"):
            continue
        m = re.match(r"^\s*-\s*section:\s*(.+?)\s*$", line)
        if m:
            section = (m.group(1).strip("\"'"), [])
            sidebar.append(section)
            continue
        m = re.match(r"^\s*-\s*href:\s*(.+?)\s*$", line)
        if m:
            pending_href = m.group(1).strip("\"'")
            continue
        m = re.match(r"^\s*text:\s*(.+?)\s*$", line)
        if m and pending_href and section:
            section[1].append((m.group(1).strip("\"'"), pending_href))
            pending_href = None

    return scalar("title"), scalar("description"), scalar("site-url"), sidebar


def llms_md_for(href):
    """Path of the .llms.md Quarto wrote for a source file, or None."""
    src = Path(href)
    path = OUTPUT_DIR / src.parent / f"{src.stem}.llms.md"
    return path if path.exists() else None


def first_heading(path):
    for line in path.read_text().splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return path.name.removesuffix(".llms.md")


def main():
    if not OUTPUT_DIR.is_dir():
        sys.exit(f"build-llms-txt: no output directory at {OUTPUT_DIR}")

    title, description, site_url, sidebar = read_config()
    if not sidebar:
        sys.exit("build-llms-txt: found no sidebar sections in _quarto.yml")
    base = site_url if site_url.endswith("/") else site_url + "/"

    def url(path):
        return base + path.relative_to(OUTPUT_DIR).as_posix()

    out = [f"# {title}", "", f"> {description}", "", INTRO.format(base=base)]
    pages, listed = [], set()  # pages: (text, path) in sidebar order

    for name, entries in sidebar:
        items = []
        for text, href in entries:
            if href.startswith(("http://", "https://")):
                if not any(s in href for s in SKIP_EXTERNAL):
                    items.append(f"- [{text}]({href}): external site")
                continue
            path = llms_md_for(href)
            if path is None:
                print(f"build-llms-txt: no Markdown for {href}", file=sys.stderr)
                continue
            items.append(f"- [{text}]({url(path)})")
            pages.append((text, path))
            listed.add(path)
        if items:
            out += [f"## {name}", "", *items, ""]

    # Pages not in the sidebar go under Optional, which agents may skip.
    extras = sorted(p for p in OUTPUT_DIR.rglob("*.llms.md") if p not in listed)
    if extras:
        out += ["## Optional", ""]
        for path in extras:
            text = first_heading(path)
            out.append(f"- [{text}]({url(path)})")
            pages.append((text, path))
        out.append("")

    (OUTPUT_DIR / "llms.txt").write_text("\n".join(out))

    full = [f"# {title}", "", f"> {description}", ""]
    for text, path in pages:
        body = path.read_text().strip()
        full += ["---", "", f"<!-- Source: {url(path)} -->", "", body, ""]
    (OUTPUT_DIR / "llms-full.txt").write_text("\n".join(full))

    print(f"build-llms-txt: wrote llms.txt and llms-full.txt ({len(pages)} pages)")


if __name__ == "__main__":
    main()
