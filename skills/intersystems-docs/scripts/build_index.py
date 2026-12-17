#!/usr/bin/env python3
"""
build_index.py — build the catalog, section index and full-text index.

Reads the generated Markdown (never the PDFs) so the index always describes
exactly what a reader will see.  Produces, under <version>/index/:

    catalog.json    per-document metadata
    catalog.md      doc-id -> title table, readable by humans and by Claude
    sections.jsonl  one row per heading, with byte and line offsets
    docs.sqlite     SQLite FTS5, BM25 ranked

Standard library only.
"""

from __future__ import annotations

import argparse
import json
import re
import sqlite3
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common  # noqa: E402

INDEX_VERSION = "1.0.0"

HEADING_RE = re.compile(r"^(#{1,6})\s+(.*)$")
ANCHOR_RE = re.compile(r'<a id="([^"]+)"></a>')
LINK_RE = re.compile(r"\[([^\]]*)\]\([^)]*\)")
NUMBER_RE = re.compile(r"^((?:\d+|[A-Z])(?:\.\d+)*)\s+(.*)$")

SCHEMA = """
PRAGMA journal_mode = OFF;
PRAGMA synchronous = OFF;
CREATE TABLE meta (key TEXT PRIMARY KEY, value TEXT);
CREATE TABLE docs (
    id TEXT PRIMARY KEY, title TEXT, release TEXT, doc_date TEXT,
    pages INTEGER, bytes INTEGER, lines INTEGER, sections INTEGER,
    url TEXT, stale INTEGER
);
CREATE VIRTUAL TABLE doc_fts USING fts5(
    id UNINDEXED, title,
    tokenize='porter unicode61 remove_diacritics 2');
CREATE TABLE sections (
    sid INTEGER PRIMARY KEY, doc TEXT, anchor TEXT, level INTEGER,
    number TEXT, title TEXT, path TEXT,
    byte_start INTEGER, byte_end INTEGER,
    line_start INTEGER, line_end INTEGER
);
CREATE INDEX sections_doc ON sections(doc);
CREATE TABLE anchors (doc TEXT, name TEXT, sid INTEGER);
CREATE INDEX anchors_name ON anchors(doc, name);
CREATE VIRTUAL TABLE section_fts USING fts5(
    doc UNINDEXED, sid UNINDEXED, title, path, body,
    tokenize='porter unicode61 remove_diacritics 2');
"""


def parse_frontmatter(text: str) -> tuple[dict, int]:
    """Return (fields, offset of the first line after the front matter)."""
    if not text.startswith("---\n"):
        return {}, 0
    end = text.find("\n---\n", 3)
    if end < 0:
        return {}, 0
    fields = {}
    for line in text[4:end].splitlines():
        key, _, value = line.partition(":")
        value = value.strip()
        if len(value) >= 2 and value[0] == '"' and value[-1] == '"':
            value = value[1:-1].replace('\\"', '"').replace("\\\\", "\\")
        fields[key.strip()] = value
    return fields, end + 5


def plain(text: str) -> str:
    """Markdown -> indexable text: drop anchors and link targets."""
    text = ANCHOR_RE.sub("", text)
    text = LINK_RE.sub(r"\1", text)
    return text


def parse_document(path: Path) -> tuple[dict, list[dict]]:
    raw = path.read_bytes()
    text = raw.decode("utf-8")
    fields, body_offset = parse_frontmatter(text)

    # byte offset and 1-based line number of every line
    offsets, line_no, pos = [], 1, 0
    for line in text.splitlines(keepends=True):
        offsets.append((pos, line_no, line))
        pos += len(line.encode("utf-8"))
        line_no += 1
    total_bytes, total_lines = len(raw), line_no - 1

    sections: list[dict] = []
    stack: list[tuple[int, str]] = []
    pending_anchors: list[str] = []
    current = None
    in_fence = False

    def close(end_byte: int, end_line: int):
        if current is not None:
            current["byte_end"] = end_byte
            current["line_end"] = end_line
            sections.append(current)

    for byte_pos, number, line in offsets:
        if byte_pos < body_offset:
            continue
        stripped = line.rstrip("\n")
        if stripped.startswith("```"):
            in_fence = not in_fence
        found = ANCHOR_RE.findall(stripped)
        if found and not in_fence:
            pending_anchors.extend(found)
            continue
        match = None if in_fence else HEADING_RE.match(stripped)
        if not match:
            continue
        hashes, title = match.group(1), match.group(2).strip()
        level = len(hashes) - 1          # '#' is the document title
        if level <= 0:
            pending_anchors = []
            continue
        if level == 1 and title == "Contents" and not sections and current is None:
            pending_anchors = []
            continue
        close(byte_pos, number - 1)
        while stack and stack[-1][0] >= level:
            stack.pop()
        numbered = NUMBER_RE.match(title)
        current = {
            "doc": fields.get("id", path.stem),
            "anchor": pending_anchors[0] if pending_anchors else "",
            "anchors": list(pending_anchors),
            "level": level,
            "number": numbered.group(1) if numbered else "",
            "title": title,
            "path": " > ".join([t for _, t in stack] + [title]),
            "byte_start": byte_pos,
            "line_start": number,
        }
        stack.append((level, title))
        pending_anchors = []
    close(total_bytes, total_lines)

    doc = {
        "id": fields.get("id", path.stem),
        "title": fields.get("title", path.stem),
        "release": fields.get("release", ""),
        "doc_date": fields.get("doc_date", ""),
        "pages": int(fields.get("pages") or 0),
        "url": fields.get("source_url", ""),
        "stale": fields.get("stale_release", "") == "true",
        "bytes": total_bytes,
        "lines": total_lines,
        "sections": len(sections),
        "file": path.name,
    }
    return doc, sections


def section_body(raw: bytes, section: dict) -> str:
    return raw[section["byte_start"]:section["byte_end"]].decode("utf-8", "replace")


def build(res: common.Resolution, config: dict, quiet: bool = False) -> dict:
    md_dir, index_dir = res.md_dir, res.index_dir
    if not md_dir.is_dir():
        raise SystemExit(f"No markdown at {md_dir}; run pdf2md.py first")
    index_dir.mkdir(parents=True, exist_ok=True)

    db_path = index_dir / "docs.sqlite"
    tmp_path = index_dir / "docs.sqlite.tmp"
    if tmp_path.exists():
        tmp_path.unlink()
    db = sqlite3.connect(tmp_path)
    db.executescript(SCHEMA)

    catalog, jsonl, sid = [], [], 0
    files = sorted(md_dir.glob("*.md"))
    for path in files:
        raw = path.read_bytes()
        doc, sections = parse_document(path)
        catalog.append(doc)
        db.execute(
            "INSERT INTO docs VALUES (?,?,?,?,?,?,?,?,?,?)",
            (doc["id"], doc["title"], doc["release"], doc["doc_date"],
             doc["pages"], doc["bytes"], doc["lines"], doc["sections"],
             doc["url"], int(doc["stale"])))
        db.execute("INSERT INTO doc_fts (id, title) VALUES (?,?)",
                   (doc["id"], doc["title"]))
        for section in sections:
            sid += 1
            body = plain(section_body(raw, section))
            db.execute(
                "INSERT INTO sections VALUES (?,?,?,?,?,?,?,?,?,?,?)",
                (sid, section["doc"], section["anchor"], section["level"],
                 section["number"], section["title"], section["path"],
                 section["byte_start"], section["byte_end"],
                 section["line_start"], section["line_end"]))
            db.execute(
                "INSERT INTO section_fts (doc, sid, title, path, body) "
                "VALUES (?,?,?,?,?)",
                (section["doc"], sid, section["title"], section["path"], body))
            for name in section["anchors"]:
                db.execute("INSERT INTO anchors VALUES (?,?,?)",
                           (section["doc"], name, sid))
            jsonl.append({
                "doc": section["doc"], "anchor": section["anchor"],
                "level": section["level"], "number": section["number"],
                "title": section["title"], "path": section["path"],
                "byte_start": section["byte_start"],
                "byte_end": section["byte_end"],
                "line_start": section["line_start"],
                "line_end": section["line_end"],
                "url": doc["url"],
            })

    stamp = time.strftime("%Y-%m-%dT%H:%M:%S%z")
    for key, value in (("index_version", INDEX_VERSION),
                       ("product", res.product), ("version", res.version),
                       ("generated", stamp), ("documents", str(len(catalog))),
                       ("sections", str(sid))):
        db.execute("INSERT INTO meta VALUES (?,?)", (key, value))
    db.commit()
    db.execute("INSERT INTO section_fts(section_fts) VALUES ('optimize')")
    db.commit()
    db.close()
    tmp_path.replace(db_path)

    (index_dir / "catalog.json").write_text(json.dumps({
        "product": res.product, "version": res.version, "generated": stamp,
        "index_version": INDEX_VERSION,
        "documents": sorted(catalog, key=lambda d: d["id"]),
    }, indent=1) + "\n", encoding="utf-8")
    with (index_dir / "sections.jsonl").open("w", encoding="utf-8", newline="\n") as fh:
        for row in jsonl:
            fh.write(json.dumps(row, separators=(",", ":")) + "\n")
    (index_dir / "catalog.md").write_text(catalog_md(res, catalog, sid, stamp), encoding="utf-8")

    summary = {"documents": len(catalog), "sections": sid,
               "pages": sum(d["pages"] for d in catalog),
               "bytes": sum(d["bytes"] for d in catalog)}
    if not quiet:
        print(f"indexed {summary['documents']} documents, "
              f"{summary['sections']} sections, "
              f"{summary['pages']} pages -> {index_dir}")
    return summary


def catalog_md(res, catalog, sections, stamp) -> str:
    out = [f"# {res.product} {res.version} — documentation catalog", "",
           f"{len(catalog)} documents · {sum(d['pages'] for d in catalog)} pages · "
           f"{sections} sections · generated {stamp}", "",
           "Search with `isc_docs.py search`; read one section with "
           "`isc_docs.py show DOC#ANCHOR`.", "",
           "| Doc | Title | Pages | Sections |", "| --- | --- | ---: | ---: |"]
    for doc in sorted(catalog, key=lambda d: d["id"]):
        flag = " ⚠" if doc["stale"] else ""
        out.append(f"| [{doc['id']}](../md/{doc['file']}) | {doc['title']}{flag} "
                   f"| {doc['pages']} | {doc['sections']} |")
    stale = [d for d in catalog if d["stale"]]
    if stale:
        out += ["", "## Documents carrying an older release", "",
                "These PDFs were not refreshed for this release; the content is "
                "older than the rest of the set.", ""]
        for doc in sorted(stale, key=lambda d: d["id"]):
            out.append(f"- **{doc['id']}** — {doc['title']} ({doc['release']})")
    return "\n".join(out) + "\n"


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Index the generated Markdown")
    ap.add_argument("--root")
    ap.add_argument("--product")
    ap.add_argument("--version")
    ap.add_argument("--quiet", action="store_true")
    args = ap.parse_args(argv)
    common.utf8_stdio()
    lib = common.find_library(args.root)
    config = common.load_config(lib)
    res = common.resolve(lib, config, args.product, args.version,
                         require_index=False)
    build(res, config, args.quiet)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
