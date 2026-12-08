#!/usr/bin/env python3
"""Build the static résumé page from README.md using only Python's standard library."""
from __future__ import annotations

import html
import re
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "README.md"
TEMPLATE = ROOT / "site.template.html"
OUTPUT = ROOT / "index.html"

LINK_RE = re.compile(r"\[([^\]]+)\]\(([^)\s]+)\)")


def inline(text: str) -> str:
    """Render the small, safe Markdown inline subset used in the résumé."""
    links: list[str] = []

    def save_link(match: re.Match[str]) -> str:
        label, url = match.groups()
        if urlsplit(url).scheme not in {"https", "http", "mailto"}:
            return match.group(0)
        token = f"@@LINK{len(links)}@@"
        links.append(f'<a href="{html.escape(url, quote=True)}">{html.escape(label)}</a>')
        return token

    text = LINK_RE.sub(save_link, text)
    text = html.escape(text)
    text = re.sub(r"`([^`]+)`", r"<code>\1</code>", text)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<!\*)\*([^*]+)\*", r"<em>\1</em>", text)
    text = re.sub(r"(?<!_)_([^_]+)_(?!_)", r"<em>\1</em>", text)
    for i, link in enumerate(links):
        text = text.replace(f"@@LINK{i}@@", link)
    return text


def nonempty_after(lines: list[str], index: int) -> tuple[int, str]:
    for pos in range(index + 1, len(lines)):
        value = lines[pos].strip()
        if value:
            return pos, value
    raise ValueError("README.md is missing required résumé content")


def extract_header(markdown: str) -> tuple[str, str, str, str, str, list[str], str, str]:
    lines = markdown.splitlines()
    title_index = next((i for i, line in enumerate(lines) if line.startswith("# ")), None)
    if title_index is None:
        raise ValueError("README.md needs a top-level # name heading")
    name = lines[title_index][2:].strip()
    contact_index, contact = nonempty_after(lines, title_index)
    role_index = next((i for i in range(contact_index + 1, len(lines)) if lines[i].strip().startswith("**")), None)
    if role_index is None:
        raise ValueError("README.md needs a bold role/tagline under the contact line")
    role_line = lines[role_index].strip()
    role = role_line[2:-2] if role_line.startswith("**") and role_line.endswith("**") else role_line
    role = role.split(" · ", 1)[0]
    intro_index = None
    intro = ""
    for i in range(role_index + 1, len(lines)):
        candidate = lines[i].strip()
        if not candidate or candidate.startswith("[Open web résumé") or candidate.startswith("Generate the page with"):
            continue
        if candidate.startswith("## "):
            break
        intro_index, intro = i, candidate
        break
    if intro_index is None:
        raise ValueError("README.md needs an introductory paragraph before Experience")
    content = [line for line in lines[intro_index + 1:] if not line.strip().startswith("[Open web résumé") and not line.strip().startswith("Generate the page with")]
    contact_html = inline(contact)
    location = "New York, NY"
    location_match = re.match(r"([^·]+)", contact)
    if location_match:
        location = location_match.group(1).strip()
    description = re.sub(r"\s+", " ", re.sub(r"[*_`]", "", intro))
    initials = "".join(part[0] for part in name.split() if part)[:2].upper()
    return name, role, intro, contact_html, location, content, description, initials


def section_html(title: str, body_lines: list[str]) -> str:
    notes = {
        "Experience": "Selected cross-team work and impact",
        "Education": "Degrees and academic work",
        "Technical Toolkit": "Languages, platforms, and practice",
        "Patents & Publications": "Research and intellectual property",
    }
    is_open = " open" if title.lower() == "experience" else ""
    out = [f'<details class="section"{is_open}>',
           f'<summary><span class="summary-label"><span class="section-title">{inline(title)}</span><span class="section-note">{html.escape(notes.get(title, "Résumé details"))}</span></span><span class="chevron" aria-hidden="true">⌄</span></summary>',
           '  <div class="section-body">']
    paragraph: list[str] = []
    in_list = False
    in_company = False
    expect_role = False

    def close_paragraph() -> None:
        nonlocal expect_role
        if paragraph:
            content = inline(" ".join(paragraph))
            cls = ' class="roleline"' if expect_role else ""
            out.append(f"<p{cls}>{content}</p>")
            paragraph.clear()
            expect_role = False

    def close_list() -> None:
        nonlocal in_list
        if in_list:
            out.append("</ul>")
            in_list = False

    def close_company() -> None:
        nonlocal in_company
        close_paragraph()
        close_list()
        if in_company:
            out.append("</section>")
            in_company = False

    for raw in body_lines:
        line = raw.strip()
        if line.startswith("### "):
            close_company()
            company = line[4:].split(" · ", 1)
            company_name = inline(company[0])
            location = f'<span class="meta">{inline(company[1])}</span>' if len(company) == 2 else ""
            out.append(f'<section class="company"><div class="company-head"><h3>{company_name}</h3>{location}</div>')
            in_company = True
            expect_role = True
        elif line.startswith("- "):
            close_paragraph()
            if not in_list:
                out.append("<ul>")
                in_list = True
            out.append(f"<li>{inline(line[2:])}</li>")
        elif not line:
            close_paragraph()
            close_list()
        elif line.startswith("## "):
            continue
        else:
            close_list()
            paragraph.append(line)
    close_company()
    close_paragraph()
    close_list()
    out.append("  </div>")
    out.append("</details>")
    return "\n".join(out)


def render_sections(lines: list[str]) -> str:
    sections: list[tuple[str, list[str]]] = []
    current_title: str | None = None
    current_lines: list[str] = []
    for line in lines:
        if line.startswith("## "):
            if current_title is not None:
                sections.append((current_title, current_lines))
            current_title = line[3:].strip()
            current_lines = []
        elif current_title is not None:
            current_lines.append(line)
    if current_title is not None:
        sections.append((current_title, current_lines))
    if not sections or sections[0][0].lower() != "experience":
        raise ValueError("README.md must include an ## Experience section")
    return "\n".join(section_html(title, body) for title, body in sections)


def highlight_cards(markdown: str) -> str:
    cards = [
        ("tens of millions of dollars in annual revenue", "Tens of millions", "Annual revenue protected through customer-focused authentication work"),
        ("billions of incoming requests per second", "Billions / second", "Incoming requests handled at the intake edge"),
        ("millions of audit events per 30-minute window", "Millions / 30 min", "Audit events aggregated for customer governance"),
    ]
    found = [f'<div class="highlight"><b>{label}</b><span>{caption}</span></div>' for phrase, label, caption in cards if phrase in markdown]
    if not found:
        return ""
    return '<div class="highlights" aria-label="Selected impact">' + "".join(found) + "</div>"


def main() -> None:
    markdown = SOURCE.read_text(encoding="utf-8")
    name, role, intro, contact, location, body, description, initials = extract_header(markdown)
    template = TEMPLATE.read_text(encoding="utf-8")
    hero = f'''    <header class="hero">
      <div class="hero-head">
        <h1>{inline(name)}<span style="color:var(--accent)">.</span></h1>
        <div class="hero-meta"><p class="role">{inline(role)}</p><div class="contact">{contact}</div></div>
      </div>
      <p class="intro">{inline(intro)}</p>
      {highlight_cards(markdown)}
    </header>'''
    values = {
        "{{DESCRIPTION}}": html.escape(description, quote=True),
        "{{TITLE}}": html.escape(name),
        "{{INITIALS}}": html.escape(initials),
        "{{NAME}}": html.escape(name),
        "{{LOCATION}}": html.escape(location),
        "{{HERO}}": hero,
        "{{SECTIONS}}": render_sections(body),
    }
    for marker, value in values.items():
        template = template.replace(marker, value)
    if re.search(r"\{\{[A-Z]+\}\}", template):
        raise ValueError("Unfilled template marker")
    OUTPUT.write_text(template, encoding="utf-8")
    print(f"Generated {OUTPUT.name} from {SOURCE.name}")


if __name__ == "__main__":
    main()
