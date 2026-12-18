#!/usr/bin/env python3
"""
kong2md.py — Kong Gateway documentation, for InterSystems API Manager (IAM).

IAM is Kong Gateway Enterprise.  InterSystems documents only installing and
upgrading it (the CIAM guides, in the Components set); everything about using
it is Kong's documentation at developer.konghq.com.  Kong publishes a Markdown
copy of every page for tools like this one, listed in llms.txt, so nothing
needs rendering: this module downloads the pages that apply to a self-managed
gateway, keeps them in <set>/source/pages.zip, and converts each page into one
corpus document, with the front matter and anchors build_index.py expects.

The site describes only the newest Gateway release and marks what changed
inline ("v3.14+").  The set is named after that release, read from llms.txt.

Standard library only.
"""

from __future__ import annotations

import hashlib
import json
import re
import sys
import time
import urllib.error
import urllib.request
import zipfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common  # noqa: E402

TOOL_VERSION = "1.0.0"
SITE = "https://developer.konghq.com"
LLMS = SITE + "/llms.txt"
SOURCE = Path("source") / "pages.zip"
USER_AGENT = "isc-docs-fetch"
MAX_ID = 100

PAGE_RE = re.compile(r"^- \[(.*?)\]\((https://developer\.konghq\.com/(.+?)\.md)\)")
RELEASE_RE = re.compile(r"/api/gateway/admin-ee/(\d+\.\d+)\.md")
HEADING_RE = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$")
SITE_LINK_RE = re.compile(r"(\]\()(/[^)\s]*)(\))")


# ---------------------------------------------------------------------------
# which pages
# ---------------------------------------------------------------------------
def list_pages(llms: str, spec: dict) -> list[tuple[str, str, str]]:
    """[(section, path, title)] from llms.txt, filtered by the product spec.

    `kong_sections` names the llms.txt sections to take; `kong_exclude` drops
    paths under any of those prefixes (Konnect, Kubernetes, Mesh…);
    `kong_api` keeps only those API references.
    """
    sections = set(spec.get("kong_sections", []))
    exclude = tuple(p.rstrip("/") + "/" for p in spec.get("kong_exclude", []))
    apis = tuple(spec.get("kong_api", []))
    out, seen, section = [], set(), ""
    for line in llms.splitlines():
        if line.startswith("## "):
            section = line[3:].strip()
            continue
        hit = PAGE_RE.match(line)
        if not hit or section not in sections:
            continue
        title, path = hit.group(1), hit.group(3)
        if (path + "/").startswith(exclude):
            continue
        if path.startswith("api/") and not path.startswith(apis):
            continue
        if path not in seen:
            seen.add(path)
            out.append((section, path, title))
    return out


def gateway_release(llms: str) -> str | None:
    """The Gateway release the site describes: its Admin API spec's version."""
    found = sorted(set(RELEASE_RE.findall(llms)), key=common.version_key)
    return found[-1] if found else None


def doc_id(path: str) -> str:
    """'gateway/entities/route' -> 'gateway.entities.route' (short enough for
    Windows paths: long ones are cut and keep a hash for uniqueness)."""
    ident = path.strip("/").replace("/", ".")
    if len(ident) > MAX_ID:
        digest = hashlib.sha1(ident.encode()).hexdigest()[:8]
        ident = ident[:MAX_ID - 9].rstrip(".-") + "-" + digest
    return ident


# ---------------------------------------------------------------------------
# download
# ---------------------------------------------------------------------------
def get(url: str, tries: int = 3) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    for attempt in range(tries):
        try:
            with urllib.request.urlopen(req, timeout=60) as resp:
                return resp.read()
        except urllib.error.HTTPError as exc:
            if exc.code < 500 or attempt == tries - 1:
                raise
        except (urllib.error.URLError, OSError):
            if attempt == tries - 1:
                raise
        time.sleep(1 + attempt * 2)
    raise RuntimeError("unreachable")


def download(pages: list[tuple[str, str, str]], llms: str, target: Path,
             jobs: int = 8) -> list[str]:
    """Fetch every page into one zip; returns the paths that failed."""
    def one(page):
        try:
            return page, get(f"{SITE}/{page[1]}.md"), None
        except Exception as exc:  # noqa: BLE001 — report, carry on
            return page, None, str(exc)

    target.parent.mkdir(parents=True, exist_ok=True)
    tmp = target.with_suffix(".tmp")
    failed, done = [], 0
    tty = sys.stderr.isatty()
    with zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as zf, \
            ThreadPoolExecutor(max_workers=max(1, jobs)) as pool:
        zf.writestr("llms.txt", llms)
        index = []
        for (section, path, title), data, error in pool.map(one, pages):
            done += 1
            if tty:
                print(f"\r  {done}/{len(pages)} pages", end="", file=sys.stderr)
            if data is None:
                failed.append(f"{path}: {error}")
                continue
            zf.writestr(f"pages/{path}.md", data)
            index.append({"section": section, "path": path, "title": title})
        zf.writestr("pages.json", json.dumps(index, indent=1))
    if tty:
        print(file=sys.stderr)
    tmp.replace(target)
    return failed


# ---------------------------------------------------------------------------
# conversion
# ---------------------------------------------------------------------------
def front_matter(text: str) -> tuple[dict, str]:
    """Kong's YAML front matter, read without a YAML library.

    Only what the corpus needs: scalars, simple lists and the nested
    min_version mapping.  Returns (fields, body).
    """
    if not text.startswith("---\n"):
        return {}, text
    end = text.find("\n---", 3)
    if end < 0:
        return {}, text
    head, body = text[4:end], text[end + 4:].lstrip("-")
    fields: dict = {}
    key = None
    for line in head.splitlines():
        top = re.match(r"^([A-Za-z_][\w-]*):\s*(.*)$", line)
        if top:
            key, value = top.group(1), top.group(2).strip()
            fields[key] = [] if value in ("", "|", ">", "|-", ">-") else \
                value.strip("'\"")
            if value in ("|", ">", "|-", ">-"):
                fields[key] = ""
            continue
        if key is None:
            continue
        item = re.match(r"^\s*-\s+(.*)$", line)
        current = fields.get(key)
        if item and isinstance(current, list):
            current.append(item.group(1).strip().strip("'\""))
        elif isinstance(current, list):
            nested = re.match(r"^\s+([\w-]+):\s*(.*)$", line)
            if nested:
                fields.setdefault(f"{key}.{nested.group(1)}",
                                  nested.group(2).strip().strip("'\""))
        elif isinstance(current, str):
            fields[key] = (current + " " + line.strip()).strip()
    return fields, body


def slugify(text: str) -> str:
    text = re.sub(r"<[^>]+>", "", text)
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = text.lower().replace("`", "").replace("*", "")
    text = re.sub(r"[^\w\s-]", "", text)
    return re.sub(r"\s+", "-", text.strip()) or "section"


def yaml_scalar(value) -> str:
    value = str(value)
    if value == "" or re.search(r"[:#\"'{}\[\],&*?|<>=!%@`]", value) \
            or value != value.strip():
        return json.dumps(value, ensure_ascii=False)
    return value


OPERATIONS = ("get", "post", "put", "patch", "delete", "head", "options")


def openapi_body(body: str) -> str | None:
    """An API page is one OpenAPI document in a YAML fence: hundreds of KB in
    one section.  Split it into a section per operation and per component,
    each holding its own YAML, so search finds an endpoint and show prints
    just that.  Text-level: the YAML is machine-written, two-space indented.
    """
    lines = body.splitlines()
    try:
        start = next(i for i, l in enumerate(lines) if l.startswith("```yaml"))
        end = next(i for i in range(len(lines) - 1, start, -1)
                   if lines[i].startswith("```"))
    except StopIteration:
        return None
    spec = [l for l in lines[start + 1:end] if l != "---"]
    if "paths:" not in spec:
        return None
    blocks: list[tuple[str, list[str]]] = []      # (heading, yaml lines)
    rest: list[str] = []
    top = None
    group = None
    path = None
    current: list[str] | None = None

    def begin(heading: str) -> list[str]:
        block: list[str] = []
        blocks.append((heading, block))
        return block

    for line in spec:
        if line and not line.startswith(" "):
            top = line.split(":")[0]
            group = path = current = None
            if top not in ("paths", "components"):
                rest.append(line)
            continue
        if top == "paths":
            hit = re.match(r'^  "?(/[^"]*?)"?:$', line)
            if hit:
                path, current = hit.group(1), None
                continue
            op = re.match(r"^    (\w+):$", line)
            if op and op.group(1) in OPERATIONS:
                current = begin(f"{op.group(1).upper()} {path}")
                continue
            if current is not None and line.startswith("      "):
                current.append(line[6:])
                summary = re.match(r"^      summary: (.*)$", line)
                if summary:
                    heading, block = blocks[-1]
                    blocks[-1] = (f"{heading}: {summary.group(1).strip(chr(39))}",
                                  block)
            continue
        if top == "components":
            sub = re.match(r"^  (\w+):$", line)
            if sub:
                group, current = sub.group(1), None
                continue
            item = re.match(r'^    "?([^\s"][^"]*?)"?:$', line)
            if item and group:
                kind = {"schemas": "Schema", "parameters": "Parameter",
                        "requestBodies": "Request body",
                        "responses": "Response",
                        "securitySchemes": "Security scheme"}.get(group, group)
                current = begin(f"{kind}: {item.group(1)}")
                continue
            if current is not None:
                current.append(line[6:] if line.startswith("      ") else
                               line.strip())
            continue
        rest.append(line)
    out = lines[:start]
    if rest:
        out += ["## About this API", "", "```yaml", *rest, "```", ""]
    for heading, block in blocks:
        out += [f"## {heading}", "", "```yaml", *block, "```", ""]
    out += lines[end + 1:]
    return "\n".join(out)


def convert_page(text: str, path: str, known: dict[str, str], version: str,
                 fetched: str) -> tuple[str, dict]:
    """One Kong page -> (corpus Markdown, facts)."""
    fields, body = front_matter(text)
    if fields.get("content_type") == "api":
        body = openapi_body(body) or body
    title = fields.get("title") or path
    url = SITE + (fields.get("url") or f"/{path}/")
    works_on = fields.get("works_on") if isinstance(fields.get("works_on"),
                                                    list) else []
    minimum = fields.get("min_version.gateway", "")
    tier = fields.get("tier", "") if isinstance(fields.get("tier"), str) else ""

    def link(match):
        target = match.group(2)
        page, _, frag = target.partition("#")
        page = page.split("?")[0].strip("/")
        if page.endswith(".md"):
            page = page[:-3]
        if page in known:
            return f"{match.group(1)}{known[page]}.md" \
                   f"{'#' + frag if frag else ''}{match.group(3)}"
        return f"{match.group(1)}{SITE}{target}{match.group(3)}"

    out: list[str] = []
    used: dict[str, int] = {}
    in_fence = False
    blank = 0
    saw_title = False
    intro: list[str] = []          # text before the first section heading
    sections_started = False
    for raw in body.splitlines():
        line = raw.rstrip()
        if line.lstrip().startswith(("```", "~~~")):
            in_fence = not in_fence
        if not in_fence:
            heading = HEADING_RE.match(line)
            if heading and len(heading.group(1)) == 1 and not saw_title:
                saw_title = True
                continue
            if not line:
                blank += 1
                if blank > 1:
                    continue
            else:
                blank = 0
            line = SITE_LINK_RE.sub(link, line)
            if heading and len(heading.group(1)) >= 1:
                level = max(2, len(heading.group(1)))
                # "[sync](/deck/gateway/sync/)" -> "sync"; the site renders a
                # version badge glued to the title: "…sourcesv3.14+"
                text_ = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1",
                               heading.group(2))
                badge = re.search(r"(?<=\S)(v\d+(?:\.\d+)*\+)$", text_)
                if badge:
                    text_ = text_[:badge.start()]
                slug = slugify(text_)
                if badge:
                    text_ += f" ({badge.group(1)})"
                n = used.get(slug, 0)
                used[slug] = n + 1
                anchor = slug if n == 0 else f"{slug}-{n}"
                if not sections_started and any(s.strip() for s in intro):
                    out += ['<a id="overview"></a>', "## Overview", ""]
                out += intro if not sections_started else []
                sections_started = True
                if out and out[-1] != "":
                    out.append("")
                out += [f'<a id="{anchor}"></a>', "#" * level + " " + text_]
                continue
        else:
            blank = 0
        (out if sections_started else intro).append(line)
    if not sections_started:
        if any(s.strip() for s in intro):
            out += ['<a id="overview"></a>', "## Overview", ""] + intro

    facts = {"title": title, "url": url, "works_on": works_on,
             "min_version": minimum, "tier": tier}
    release = f"Kong Gateway {minimum}+" if minimum else ""
    about = " · ".join(x for x in (
        release, tier and f"{tier} tier",
        works_on and "works on: " + ", ".join(works_on)) if x)
    description = fields.get("description")
    head = [
        "---",
        f"id: {yaml_scalar(known[path])}",
        f"title: {yaml_scalar(title)}",
        "product: Kong",
        f"version: {yaml_scalar(version)}",
        f"release: {yaml_scalar(release)}",
        f"doc_date: {yaml_scalar(fetched)}",
        "pages: 0",
        f"source_url: {yaml_scalar(url)}",
        f"generated_by: kong2md.py {TOOL_VERSION}",
        "---",
        "",
        f"# {title}",
        "",
    ]
    if isinstance(description, str) and description:
        head += [f"> {description}", ""]
    if about:
        head += [f"> {about}", ""]
    while out and out[-1] == "":
        out.pop()
    return "\n".join(head + out) + "\n", facts


def convert(set_path: Path, only: list[str] | None = None,
            quiet: bool = False) -> dict:
    """source/pages.zip -> md/*.md.  Unchanged files are not rewritten; files
    for pages no longer in the source are removed."""
    archive = set_path / SOURCE
    if not archive.is_file():
        raise SystemExit(f"No Kong pages at {archive}; run "
                         f"`isc_docs.py fetch --product Kong`")
    info = common.set_info(set_path)
    version = set_path.name
    fetched = info.get("fetched", "")
    md_dir = set_path / "md"
    md_dir.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(archive) as zf:
        index = json.loads(zf.read("pages.json"))
        names = set(zf.namelist())
        pages = {p["path"]: zf.read(f"pages/{p['path']}.md").decode(
            "utf-8", "replace") for p in index
            if f"pages/{p['path']}.md" in names}
    if only:
        prefixes = tuple(o.strip().strip("/") for o in only if o.strip())
        pages = {p: t for p, t in pages.items() if p.startswith(prefixes)}
    # Pages that do not run on a self-managed gateway are left out, and so
    # are links to them: they point at Kong's site instead.
    kept = {}
    skipped = 0
    for path, text in pages.items():
        fields, _ = front_matter(text)
        works_on = fields.get("works_on")
        if isinstance(works_on, list) and works_on and "on-prem" not in works_on:
            skipped += 1
            continue
        kept[path] = text
    known = {path: doc_id(path) for path in kept}
    written = unchanged = 0
    wanted = set()
    for path, text in sorted(kept.items()):
        markdown, _ = convert_page(text, path, known, version, fetched)
        out = md_dir / f"{known[path]}.md"
        wanted.add(out.name)
        data = markdown.encode("utf-8")
        if out.is_file() and out.read_bytes() == data:
            unchanged += 1
            continue
        out.write_bytes(data)
        written += 1
    removed = 0
    for old in md_dir.glob("*.md"):
        if old.name not in wanted:
            old.unlink()
            removed += 1
    stats = {"pages": len(pages), "converted": written, "unchanged": unchanged,
             "removed": removed, "not_on_prem": skipped}
    if not quiet:
        print(f"{written} converted, {unchanged} unchanged, {removed} removed, "
              f"{skipped} Konnect-only pages left out -> {md_dir}")
    return stats


def fetch(store: Path, spec: dict, force: bool = False, jobs: int | None = None,
          only: list[str] | None = None, have: dict | None = None
          ) -> tuple[Path | None, str]:
    """Download the pages into <store>/Kong/<release>/source/pages.zip.

    Returns (set path, release); the path is None when the set is already
    here and force is not set.
    """
    print(f"Reading {LLMS}", file=sys.stderr)
    try:
        llms = get(LLMS).decode("utf-8", "replace")
    except Exception as exc:  # noqa: BLE001
        raise SystemExit(f"{LLMS}: {exc}")
    release = gateway_release(llms)
    if not release:
        raise SystemExit(f"{LLMS}: no Gateway release found (the Admin API "
                         f"specification is not listed)")
    have = have or {}
    if release in have and (have[release] / "index" / "catalog.json").is_file() \
            and not force:
        print(f"Kong {release} is already here: {have[release]} "
              f"(add --force to download it again)", file=sys.stderr)
        return None, release
    pages = list_pages(llms, spec)
    if only:
        prefixes = tuple(o.strip().strip("/") for o in only if o.strip())
        pages = [p for p in pages if p[1].startswith(prefixes)]
        if not pages:
            raise SystemExit("--only matched no Kong pages")
    path = store / "Kong" / release
    print(f"Downloading {len(pages)} pages for Kong Gateway {release} "
          f"from {SITE}", file=sys.stderr)
    started = time.time()
    failed = download(pages, llms, path / SOURCE, jobs or 8)
    print(f"  {len(pages) - len(failed)} pages in "
          f"{time.time() - started:.0f}s", file=sys.stderr)
    for line in failed[:10]:
        print(f"  ! {line}", file=sys.stderr)
    if len(failed) > 10:
        print(f"  ! … and {len(failed) - 10} more", file=sys.stderr)
    if failed and len(failed) > len(pages) // 10:
        raise SystemExit(f"{len(failed)} of {len(pages)} pages failed; "
                         f"try again later")
    common.write_set_info(path, source=LLMS, fetched=time.strftime("%Y-%m-%d"),
                          pages=len(pages) - len(failed),
                          only=",".join(only) if only else None)
    return path, release
