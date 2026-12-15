#!/usr/bin/env python3
"""Build assets/pdf/tanvi_kulkarni_cv.pdf from _data/cv.yml.

Run this after editing the CV so the download matches the CV page.
Needs PyYAML (pip install pyyaml) and Google Chrome. Set CHROME to use another
Chrome or Chromium binary.
"""

import html
import os
import pathlib
import re
import subprocess
import tempfile

import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "pdf" / "tanvi_kulkarni_cv.pdf"
SITE = "https://tanvikulkarni07.github.io"
CHROME = os.environ.get("CHROME", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")

CSS = """
@page { size: A4; margin: 12.5mm 16mm; }
* { box-sizing: border-box; }
body { margin: 0; color: #1c1c1c; font: 9.5pt/1.38 "Helvetica Neue", Arial, sans-serif; }
a { color: #14607a; text-decoration: none; }
h1 { margin: 0; font-size: 21pt; font-weight: 600; line-height: 1.15; }
.role { margin: 1mm 0 1.5mm; font-size: 11pt; color: #14607a; }
.contact { color: #444; }
h2 { margin: 4.6mm 0 1.8mm; padding-bottom: .8mm; border-bottom: .3mm solid #b9c7cd; font-size: 11.5pt; font-weight: 600; color: #14607a; break-after: avoid; }
p { margin: 0; }
.entry { margin-bottom: 2.6mm; }
.head { display: flex; justify-content: space-between; gap: 6mm; break-after: avoid; }
.head span:last-child { flex: none; color: #555; }
.sub { color: #444; break-after: avoid; }
ul { margin: .8mm 0 0; padding-left: 4.5mm; }
li { margin-bottom: .7mm; break-inside: avoid; }
.keep { break-inside: avoid; }
"""


def inline(text):
    """Escape text, then apply the two bits of Markdown the CV uses."""
    text = html.escape(str(text), quote=False)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    return re.sub(
        r"\[([^\]]+)\]\(([^)]+)\)",
        lambda m: f'<a href="{SITE + m[2] if m[2].startswith("/") else m[2]}">{m[1]}</a>',
        text,
    )


def bullets(items):
    return "<ul>" + "".join(f"<li>{inline(item)}</li>" for item in items) + "</ul>" if items else ""


def head(left, right):
    return f'<div class="head"><span><strong>{left}</strong></span><span>{inline(right)}</span></div>'


def dated(entry, title, place):
    where = ", ".join(str(part) for part in (entry.get(place), entry.get("location")) if part)
    body = head(inline(entry[title]), f"{entry['start_date']} – {entry.get('end_date', 'Present')}")
    body += f'<div class="sub">{inline(where)}</div>'
    for key in ("area", "summary"):
        if entry.get(key):
            body += f"<div><em>{inline(entry[key])}</em></div>"
    return f'<div class="entry">{body}{bullets(entry.get("highlights"))}</div>'


def section(name, entries):
    if name == "Experience":
        body = "".join(dated(entry, "position", "company") for entry in entries)
    elif name == "Education":
        body = "".join(dated(entry, "studyType", "institution") for entry in entries)
    elif name == "Publications":
        body = "".join(
            '<div class="entry keep">'
            + head(f'<a href="{html.escape(entry["url"])}">{inline(entry["title"])}</a>', entry["releaseDate"])
            + f'<div>{inline(entry["summary"])}</div><div class="sub"><em>{inline(entry["publisher"])}</em></div></div>'
            for entry in entries
        )
    elif name == "Skills":
        body = "".join(f"<div><strong>{inline(e['name'])}:</strong> {inline(', '.join(e['keywords']))}</div>" for e in entries)
    elif name == "Languages":
        body = "".join(f"<div><strong>{inline(e['name'])}:</strong> {inline(e['summary'])}</div>" for e in entries)
    else:
        body = bullets([entry["bullet"] for entry in entries])
    keep = ' class="keep"' if name in ("Skills", "Languages") else ""
    return f"<section{keep}><h2>{inline(name)}</h2>{body}</section>"


def main():
    cv = yaml.safe_load((ROOT / "_data" / "cv.yml").read_text(encoding="utf-8"))["cv"]
    users = {item["network"]: item["username"] for item in cv["social_networks"]}
    contact = " &nbsp;|&nbsp; ".join(
        [
            inline(f"{cv['address']['city']}, {cv['address']['region']}"),
            f'<a href="mailto:{cv["email"]}">{cv["email"]}</a>',
            f'<a href="{SITE}">{SITE.removeprefix("https://")}</a>',
            f'<a href="https://www.linkedin.com/in/{users["LinkedIn"]}/">LinkedIn</a>',
            f'<a href="https://github.com/{users["GitHub"]}">GitHub</a>',
        ]
    )
    page = (
        f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>{inline(cv["name"])} - CV</title><style>{CSS}</style></head><body>'
        f'<h1>{inline(cv["name"])}</h1><p class="role">{inline(cv["label"])}</p><p class="contact">{contact}</p>'
        f'<h2>Professional Summary</h2><p>{inline(cv["summary"])}</p>'
        + "".join(section(name, entries) for name, entries in cv["sections"].items())
        + "</body></html>"
    )
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as folder:
        source = pathlib.Path(folder) / "cv.html"
        source.write_text(page, encoding="utf-8")
        command = [CHROME, "--headless", "--disable-gpu", f"--user-data-dir={folder}/profile", "--no-pdf-header-footer"]
        subprocess.run([*command, f"--print-to-pdf={OUT}", source.as_uri()], check=True, capture_output=True, timeout=60)
    print(f"Wrote {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
