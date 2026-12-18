#!/usr/bin/env python3
"""
isc_docs.py — search and read the InterSystems documentation corpus.

    isc_docs.py search "routing rule set"        rank sections by relevance
    isc_docs.py show EHL72#EHL72_rules           print exactly one section
    isc_docs.py toc GSQL --depth 2               section tree of one book
    isc_docs.py list --grep fhir                 which books exist
    isc_docs.py resolve --product IRIS           which corpus answers a request
    isc_docs.py grep "SetlTrn"                   regex sweep over the markdown
    isc_docs.py fetch [--version 2026.3]         download PDFs, convert, index
    isc_docs.py pin --version 2025.1             this project wants that release
    isc_docs.py build                            (re)convert and (re)index
    isc_docs.py doctor                           check the install

Standard library only; PyMuPDF is needed for `build` alone.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import sqlite3
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common  # noqa: E402

BM25_WEIGHTS = "0, 0, 10, 3, 1"          # doc, sid, title, path, body
DEFAULT_MAX_BYTES = 40000
FTS_SYNTAX = re.compile(r'["*]|\b(?:AND|OR|NOT|NEAR)\b')
WORD = re.compile(r"[\w%$^.#]+", re.UNICODE)


# ---------------------------------------------------------------------------
# helpers
# ---------------------------------------------------------------------------
def ensure_index(res: common.Resolution, config: dict) -> Path:
    """Build the full-text index on demand.

    The database is derived from the Markdown and is an order of magnitude
    larger, so it is not distributed with the corpus.  The first search after
    an install builds it, which takes about a second and needs no third-party
    package — only the Markdown that is already there.
    """
    path = res.index_dir / "docs.sqlite"
    if path.is_file():
        return path
    if not (res.md_dir.is_dir() and any(res.md_dir.glob("*.md"))):
        raise SystemExit(
            f"No documentation for {res.label} at {res.md_dir}.\n"
            f"Convert a PDF set first:  {Path(__file__).name} build "
            f"--product {res.product} --version {res.version}")
    import build_index
    print(f"Building the search index for {res.label} (first use)…",
          file=sys.stderr)
    try:
        build_index.build(res, config, quiet=True)
    except (OSError, sqlite3.Error) as exc:
        raise SystemExit(
            f"Could not write the index to {res.index_dir}: {exc}\n"
            f"If that location is read-only, fetch the set into the "
            f"download folder instead (see `doctor`).")
    return path


def open_db(res: common.Resolution, config: dict) -> sqlite3.Connection:
    path = ensure_index(res, config)
    # as_uri() gives file:///C:/… on Windows and escapes spaces everywhere
    db = sqlite3.connect(path.resolve().as_uri() + "?mode=ro", uri=True)
    db.row_factory = sqlite3.Row
    return db


class Corpus:
    """The chosen set plus, per missing book, the older set that supplies it."""

    def __init__(self, lib, config, args):
        self.config = config
        self.res = common.resolve(lib, config, args.product, args.version)
        owner = {} if getattr(args, "no_backfill", False) else \
            common.backfill(lib, self.res)
        self.owner = {doc.upper(): res for doc, res in owner.items()}
        self._dbs: dict = {}

    def db(self, res: common.Resolution | None = None) -> sqlite3.Connection:
        res = res or self.res
        if res not in self._dbs:
            self._dbs[res] = open_db(res, self.config)
        return self._dbs[res]

    def layers(self) -> dict:
        """{older set: [upper-cased doc ids it supplies]}, newest first."""
        out: dict = {}
        for doc, res in self.owner.items():
            out.setdefault(res, []).append(doc)
        return out

    def locate(self, doc: str):
        """(set, db, real id) for a document id, or None."""
        real = resolve_doc_id(self.db(), doc)
        if real:
            return self.res, self.db(), real
        res = self.owner.get(doc.upper())
        if res:
            db = self.db(res)
            real = resolve_doc_id(db, doc)
            if real:
                return res, db, real
        return None

    def note(self, res: common.Resolution, doc: str) -> list[str]:
        if res == self.res:
            return []
        return [f"! {doc} is not in {self.res.label} — using {res.label}"]


def fts_query(text: str, join: str = "AND") -> str | None:
    """Accept plain phrases as well as raw FTS5 syntax."""
    text = text.strip()
    if not text:
        raise SystemExit("empty query")
    if FTS_SYNTAX.search(text):
        return text if join == "AND" else None
    words = WORD.findall(text)
    if not words:
        raise SystemExit(f"nothing searchable in {text!r}")
    if join == "OR" and len(words) < 2:
        return None
    quoted = ['"' + w.replace('"', '""') + '"' for w in words]
    return f" {join} ".join(quoted)


def note_lines(res: common.Resolution) -> list[str]:
    return [f"! {n}" for n in res.notes]


def slice_section(res: common.Resolution, row, end: int | None = None) -> str:
    path = res.md_dir / f"{row['doc']}.md"
    raw = path.read_bytes()
    return raw[row["byte_start"]:end or row["byte_end"]].decode("utf-8", "replace")


def find_section(db, doc: str, anchor: str = "", line: int = 0,
                 number: str = ""):
    if anchor:
        row = db.execute(
            "SELECT s.* FROM anchors a JOIN sections s ON s.sid = a.sid "
            "WHERE a.doc = ? AND a.name = ?", (doc, anchor)).fetchone()
        if row:
            return row
        row = db.execute(
            "SELECT * FROM sections WHERE doc = ? AND anchor = ?",
            (doc, anchor)).fetchone()
        if row:
            return row
        # tolerate a GitHub-style slug
        want = anchor.strip("#").lower().replace("-", "")
        for cand in db.execute("SELECT * FROM sections WHERE doc = ?", (doc,)):
            if re.sub(r"[^a-z0-9]", "", cand["title"].lower()) == want:
                return cand
        return None
    if number:
        return db.execute(
            "SELECT * FROM sections WHERE doc = ? AND number = ?",
            (doc, number)).fetchone()
    if line:
        return db.execute(
            "SELECT * FROM sections WHERE doc = ? AND line_start <= ? "
            "ORDER BY line_start DESC LIMIT 1", (doc, line)).fetchone()
    return None


def children_end(db, row) -> int:
    """End offset of this section including everything nested under it."""
    nxt = db.execute(
        "SELECT byte_start FROM sections WHERE doc = ? AND sid > ? "
        "AND level <= ? ORDER BY sid LIMIT 1",
        (row["doc"], row["sid"], row["level"])).fetchone()
    if nxt:
        return nxt["byte_start"]
    doc = db.execute("SELECT bytes FROM docs WHERE id = ?",
                     (row["doc"],)).fetchone()
    return doc["bytes"] if doc else row["byte_end"]


def parse_target(target: str) -> tuple[str, str, int]:
    doc, anchor, line = target, "", 0
    if "#" in target:
        doc, anchor = target.split("#", 1)
    elif ":" in target:
        doc, _, tail = target.partition(":")
        if tail.isdigit():
            line = int(tail)
    return doc.strip().upper(), anchor.strip(), line


def resolve_doc_id(db, doc: str) -> str | None:
    row = db.execute("SELECT id FROM docs WHERE upper(id) = ?",
                     (doc.upper(),)).fetchone()
    return row["id"] if row else None


def human_bytes(n: int) -> str:
    return f"{n / 1024:.0f}KB" if n >= 1024 else f"{n}B"


# ---------------------------------------------------------------------------
# commands
# ---------------------------------------------------------------------------
def cmd_search(args, lib, config):
    corpus = Corpus(lib, config, args)
    res = corpus.res

    # Search the chosen set, then each older set restricted to the books it
    # supplies.  BM25 scores from sets this alike are close enough to merge.
    targets = [(res, None)] + list(corpus.layers().items())
    if args.doc:
        found = corpus.locate(args.doc)
        targets = [(found[0], [found[2].upper()])] if found else \
            [(res, [args.doc.upper()])]

    def run(match: str):
        hits = []
        for layer, docs in targets:
            sql = (f"SELECT f.sid, f.doc, bm25(section_fts, {BM25_WEIGHTS}) AS score, "
                   "snippet(section_fts, 4, '<<', '>>', ' … ', 18) AS snip "
                   "FROM section_fts f WHERE section_fts MATCH ?")
            params: list = [match]
            if docs:
                sql += f" AND upper(f.doc) IN ({','.join('?' * len(docs))})"
                params += docs
            sql += " ORDER BY score LIMIT ?"
            params.append(args.limit)
            try:
                hits += [(layer, h) for h in
                         corpus.db(layer).execute(sql, params).fetchall()]
            except sqlite3.OperationalError as exc:
                raise SystemExit(f"bad query {args.query!r}: {exc}")
        return sorted(hits, key=lambda lh: lh[1]["score"])[:args.limit]

    hits = run(fts_query(args.query))
    relaxed = False
    if not hits:
        # No section carries every term — fall back to best partial matches
        # rather than making the caller guess which word to drop.
        loose = fts_query(args.query, "OR")
        if loose:
            hits = run(loose)
            relaxed = bool(hits)

    rows = []
    for layer, hit in hits:
        db = corpus.db(layer)
        meta = db.execute("SELECT * FROM sections WHERE sid = ?",
                          (hit["sid"],)).fetchone()
        title = db.execute("SELECT title FROM docs WHERE id = ?",
                           (meta["doc"],)).fetchone()["title"]
        ref = f"{meta['doc']}#{meta['anchor']}" if meta["anchor"] else \
              f"{meta['doc']}:{meta['line_start']}"
        rows.append({
            "ref": ref, "doc": meta["doc"], "doc_title": title,
            "version": layer.version, "section": meta["title"],
            "path": meta["path"], "file": f"{meta['doc']}.md",
            "lines": [meta["line_start"], meta["line_end"]],
            "score": round(hit["score"], 3),
            "snippet": re.sub(r"\s+", " ", hit["snip"]).strip(),
        })

    if args.json:
        print(json.dumps({"product": res.product, "version": res.version,
                          "notes": res.notes, "query": args.query,
                          "relaxed": relaxed, "hits": rows}, indent=1))
        return 0
    for line in note_lines(res):
        print(line)
    older = sorted({r["version"] for r in rows if r["version"] != res.version},
                   key=common.version_key, reverse=True)
    if older:
        print(f"! some books are not in {res.label} — hits marked "
              f"[{'/'.join(older)}] come from that older set")
    if not rows:
        print(f"no hits for {args.query!r} in {res.label}")
        print("try fewer words, or `list --grep` to find the right book")
        return 1
    if relaxed:
        print("! no section contains every term — showing best partial matches")
    print(f"{res.label} · {len(rows)} hit(s) for {args.query!r}\n")
    for i, row in enumerate(rows, 1):
        mark = "" if row["version"] == res.version else f" [{row['version']}]"
        print(f"{i:2}. {row['ref']}{mark}   {row['path']}")
        print(f"    {row['file']}:{row['lines'][0]}-{row['lines'][1]} · "
              f"{row['doc_title']}")
        print(f"    {row['snippet'][:280]}")
        print()
    print(f"read one with:  {Path(sys.argv[0]).name} show {rows[0]['ref']}")
    return 0


def cmd_show(args, lib, config):
    corpus = Corpus(lib, config, args)
    doc, anchor, line = parse_target(args.target)
    found = corpus.locate(doc)
    if not found:
        print(f"no document {doc!r} in {corpus.res.label}; "
              f"try `list --grep {doc}`", file=sys.stderr)
        return 1
    res, db, doc = found
    notes = note_lines(corpus.res) + corpus.note(res, doc)
    meta = db.execute("SELECT * FROM docs WHERE id = ?", (doc,)).fetchone()

    if not (anchor or line or args.section):
        if args.all:
            text = (res.md_dir / f"{doc}.md").read_text(encoding="utf-8")
            print(text[:args.max_bytes])
            if len(text.encode()) > args.max_bytes:
                print(f"\n… truncated at {args.max_bytes} bytes; "
                      f"read {res.md_dir / (doc + '.md')} directly")
            return 0
        for note in notes:
            print(note)
        print(f"{doc} — {meta['title']}  ({meta['pages']} pages, "
              f"{meta['sections']} sections, {human_bytes(meta['bytes'])})")
        print(f"file: {res.md_dir / (doc + '.md')}")
        if meta["url"]:
            print(f"url:  {meta['url']}")
        print("\nPick a section (add --all to dump the whole book):\n")
        return print_toc(db, doc, args.depth or 2)

    row = find_section(db, doc, anchor, line, args.section or "")
    if row is None:
        print(f"no section {args.target!r}; showing the table of contents\n",
              file=sys.stderr)
        return print_toc(db, doc, 2)

    end = children_end(db, row) if args.children else row["byte_end"]
    text = slice_section(res, row, end)
    payload = text.encode()
    truncated = len(payload) > args.max_bytes
    if truncated:
        text = payload[:args.max_bytes].decode("utf-8", "ignore")

    if args.json:
        print(json.dumps({"doc": doc, "version": res.version,
                          "anchor": row["anchor"],
                          "title": row["title"], "path": row["path"],
                          "lines": [row["line_start"], row["line_end"]],
                          "truncated": truncated, "text": text}, indent=1))
        return 0
    for note in notes:
        print(note)
    print(f"{doc} § {row['path']}")
    print(f"file: {res.md_dir / (doc + '.md')}  "
          f"lines {row['line_start']}-{row['line_end']}")
    url = meta["url"]
    if url and row["anchor"] and row["anchor"] != "overview" and \
            not doc.startswith("api.") and \
            config["products"].get(res.product, {}).get("source") == "kong":
        url += "#" + row["anchor"]      # Kong's pages use the same anchors
    if url:
        print(f"url:  {url}")
    print("─" * 72)
    print(text.rstrip())
    if truncated:
        print(f"\n… truncated at {args.max_bytes} bytes. Read the file directly "
              f"with offset={row['line_start']}.")
    if not args.children:
        kids = db.execute(
            "SELECT count(*) AS n FROM sections WHERE doc = ? AND sid > ? "
            "AND level > ? AND byte_start < ?",
            (doc, row["sid"], row["level"], children_end(db, row))).fetchone()["n"]
        if kids:
            print(f"\n({kids} subsection(s) not shown — add --children)")
    return 0


def print_toc(db, doc: str, depth: int) -> int:
    rows = db.execute(
        "SELECT * FROM sections WHERE doc = ? AND level <= ? ORDER BY sid",
        (doc, depth)).fetchall()
    for row in rows:
        ref = f"{doc}#{row['anchor']}" if row["anchor"] else \
              f"{doc}:{row['line_start']}"
        pad = "  " * (row["level"] - 1)
        print(f"{pad}{row['title']}")
        print(f"{pad}    {ref}  (lines {row['line_start']}-{row['line_end']})")
    return 0


def cmd_toc(args, lib, config):
    corpus = Corpus(lib, config, args)
    found = corpus.locate(args.doc)
    if not found:
        print(f"no document {args.doc!r} in {corpus.res.label}",
              file=sys.stderr)
        return 1
    res, db, doc = found
    meta = db.execute("SELECT * FROM docs WHERE id = ?", (doc,)).fetchone()
    rows = db.execute(
        "SELECT * FROM sections WHERE doc = ? AND level <= ? ORDER BY sid",
        (doc, args.depth)).fetchall()
    if args.json:
        print(json.dumps([dict(r) for r in rows], indent=1))
        return 0
    for note in note_lines(corpus.res) + corpus.note(res, doc):
        print(note)
    print(f"{doc} — {meta['title']}  ({meta['pages']} pages, "
          f"{meta['sections']} sections)\n")
    return print_toc(db, doc, args.depth)


def cmd_list(args, lib, config):
    corpus = Corpus(lib, config, args)
    res = corpus.res
    rows = [dict(r, version=res.version) for r in
            corpus.db().execute("SELECT * FROM docs").fetchall()]
    for layer, docs in corpus.layers().items():
        rows += [dict(r, version=layer.version) for r in corpus.db(layer).execute(
            f"SELECT * FROM docs WHERE upper(id) IN ({','.join('?' * len(docs))})",
            docs).fetchall()]
    rows.sort(key=lambda r: r["id"].upper())
    if args.grep:
        pat = re.compile(args.grep, re.I)
        rows = [r for r in rows if pat.search(r["id"]) or pat.search(r["title"])]
    if args.json:
        print(json.dumps(rows, indent=1))
        return 0
    for note in note_lines(res):
        print(note)
    older = sum(r["version"] != res.version for r in rows)
    print(f"{res.label} · {len(rows)} document(s)"
          + (f", {older} not in this set and taken from an older one"
             if older else "") + "\n")
    for row in rows:
        flag = " (older release)" if row["stale"] else ""
        if row["version"] != res.version:
            flag = f" [from {row['version']}]"
        size = f"{row['pages']:>5}p" if row["pages"] else \
            f"{human_bytes(row['bytes']):>6}"
        print(f"{row['id']:<14} {size}  {row['title']}{flag}")
    return 0


def cmd_resolve(args, lib, config):
    res = common.resolve(lib, config, args.product, args.version,
                         require_index=False)
    have = common.available(lib)
    sets = lib.sets()
    owner = {} if args.no_backfill else common.backfill(lib, res)
    if args.json:
        print(json.dumps({"root": str(lib.store),
                          "roots": [str(r) for r in lib.roots],
                          "product": res.product,
                          "version": res.version, "path": str(res.path),
                          "preview": res.preview, "exact": res.exact,
                          "pinned_by": res.pinned_by,
                          "missing": list(res.missing) if res.missing else None,
                          "notes": res.notes,
                          "backfill": {d: r.version for d, r in owner.items()},
                          "available": have}, indent=1))
        return 0
    for line in note_lines(res):
        print(line)
    print(f"using:   {res.label}")
    if res.pinned_by:
        print(f"pinned:  {res.pinned_by}")
    print(f"path:    {res.path}")
    print(f"indexed: {'yes' if (res.index_dir / 'catalog.json').is_file() else 'no'}")
    layers: dict = {}
    for doc, layer in owner.items():
        layers.setdefault(layer.version, []).append(doc)
    for version, docs in layers.items():
        print(f"backfill: {len(docs)} book(s) missing here come from "
              f"{version}: {' '.join(sorted(docs))}")
    print(f"\ndownloads go to: {lib.store}")
    print("available:")
    for product, versions in have.items():
        print(f"  {product}: " + ", ".join(
            v + (" (preview)" if common.is_preview(sets[product][v]) else "")
            for v in versions))
    return 0


def cmd_grep(args, lib, config):
    res = common.resolve(lib, config, args.product, args.version,
                         require_index=False)
    targets = [str(res.md_dir)]
    owner = {} if args.no_backfill else common.backfill(lib, res)
    for layer in dict.fromkeys(owner.values()):
        targets += sorted(str(p) for p in layer.md_dir.glob("*.md")
                          if owner.get(p.stem) == layer)
    for note in note_lines(res):
        print(note, flush=True)
    if shutil.which("rg"):
        cmd = ["rg", "--line-number", "--max-count", str(args.max_count),
               "--color", "never"]
        if args.ignore_case:
            cmd.append("--ignore-case")
        return subprocess.call(cmd + [args.pattern, *targets])
    return python_grep(args, targets)


def python_grep(args, targets: list[str]) -> int:
    """ripgrep's output and exit codes, for machines without it (Windows has
    no grep at all, and POSIX grep reads `a|b` literally)."""
    try:
        pattern = re.compile(args.pattern, re.I if args.ignore_case else 0)
    except re.error as exc:
        raise SystemExit(f"bad pattern {args.pattern!r}: {exc}")
    files: list[Path] = []
    for target in map(Path, targets):
        files += sorted(target.glob("*.md")) if target.is_dir() else [target]
    found = False
    for path in files:
        count = 0
        with open(path, encoding="utf-8", errors="replace") as fh:
            for number, line in enumerate(fh, 1):
                if pattern.search(line):
                    print(f"{path}:{number}:{line.rstrip()}")
                    found = True
                    count += 1
                    if count >= args.max_count:
                        break
    return 0 if found else 1


def cmd_index(args, lib, config):
    """Rebuild the index from the Markdown alone — no PDFs, no PyMuPDF."""
    import build_index
    res = common.resolve(lib, config, args.product, args.version,
                         require_index=False)
    for note in note_lines(res):
        print(note)
    db = res.index_dir / "docs.sqlite"
    if db.is_file():
        db.unlink()
    build_index.build(res, config)
    return 0


def cmd_build(args, lib, config):
    import build_index
    product = common.canonical_product(config, args.product)
    if config["products"].get(product or "", {}).get("source") == "kong":
        import kong2md
        res = common.resolve(lib, config, product, args.version,
                             require_index=False, use_pin=False)
        if not res.path.is_dir():
            raise SystemExit("! " + common.fetch_hint("Kong", None))
        only = args.only.split(",") if getattr(args, "only", None) else None
        kong2md.convert(res.path, only)
        if getattr(args, "dry_run", False):
            return 0
        build_index.build(res, config)
        return 0
    import pdf2md
    # Build one set where it lives; a set not yet anywhere goes to the store.
    res = common.resolve(lib, config, args.product, args.version,
                         require_index=False)
    if args.version and (res.version != args.version
                         or (args.product and not res.exact)):
        product = common.canonical_product(config, args.product) \
            or res.product
        path = lib.path(product, args.version)
        res = common.Resolution(product, args.version, path)
    one = common.Library([res.path.parent.parent], res.path.parent.parent,
                         "build")
    argv = ["--root", str(one.store), "--product", res.product,
            "--version", res.version]
    for flag in ("force", "images", "dry_run"):
        if getattr(args, flag, False):
            argv.append("--" + flag.replace("_", "-"))
    if args.jobs:
        argv += ["--jobs", str(args.jobs)]
    if getattr(args, "only", None):
        argv += ["--only", args.only]
    rc = pdf2md.main(argv)
    if rc or getattr(args, "dry_run", False):
        return rc
    if getattr(args, "preview", False):
        common.write_set_info(res.path, preview=True)
    build_index.build(common.resolve(one, config, res.product, res.version,
                                     require_index=False, use_pin=False),
                      config)
    return 0


RELEASE = re.compile(rb"Release:\s*Version\s+(\d{4}\.\d+)")


def archive_release(archive: Path) -> str | None:
    """The release named in the PDFs' metadata: 'Release: Version 2026.3'.

    XEP writes it into each PDF's Keywords.  Read it with PyMuPDF when present,
    else find it in the raw bytes, where XEP leaves the Info dictionary plain.
    """
    import zipfile
    with zipfile.ZipFile(archive) as zf:
        members = [m for m in zf.namelist() if m.lower().endswith(".pdf")]
        for member in members[:5]:
            data = zf.read(member)
            try:
                import fitz
                keywords = fitz.open(stream=data, filetype="pdf") \
                    .metadata.get("keywords", "")
                found = RELEASE.search(keywords.encode())
            except ImportError:
                found = RELEASE.search(data)
            if found:
                return found.group(1).decode()
    return None


def download(url: str, dest: Path) -> None:
    import urllib.error
    import urllib.request
    req = urllib.request.Request(url, headers={"User-Agent": "isc-docs-fetch"})
    try:
        with urllib.request.urlopen(req, timeout=60) as resp, \
                open(dest, "wb") as out:
            total = int(resp.headers.get("Content-Length") or 0)
            done = 0
            while chunk := resp.read(1 << 20):
                out.write(chunk)
                done += len(chunk)
                if total and sys.stderr.isatty():
                    print(f"\r  {done >> 20} / {total >> 20} MB", end="",
                          file=sys.stderr)
        if total and sys.stderr.isatty():
            print(file=sys.stderr)
    except urllib.error.HTTPError as exc:
        dest.unlink(missing_ok=True)
        raise SystemExit(f"{url}: HTTP {exc.code} — no PDF archive published "
                         f"for that product and version")
    except (urllib.error.URLError, OSError) as exc:
        dest.unlink(missing_ok=True)
        raise SystemExit(f"{url}: {exc}")


def have_pymupdf() -> bool:
    try:
        import fitz  # noqa: F401
        return True
    except ImportError:
        return False


def cmd_fetch(args, lib, config):
    """Download a PDF archive from docs.intersystems.com, then build it."""
    pin, pinned_by = common.project_pin()
    if not (args.product or args.version):
        args.product, args.version = pin.get("product"), pin.get("version")
        if args.product or args.version:
            print(f"fetching what {pinned_by} asks for", file=sys.stderr)
    product = common.canonical_product(config, args.product) \
        or config.get("default_product")
    spec = config["products"].get(product)
    if not spec:
        raise SystemExit(f"unknown product {args.product!r}; add it to "
                         f"{lib.store / common.CONFIG_NAME}")
    if args.product and not args.version and not spec.get("latest_only"):
        args.version = common.pinned_version(config, pin, product)
    have = lib.sets().get(product, {})
    if spec.get("source") == "kong":
        return fetch_kong(args, lib, config, spec, have)
    if spec.get("latest_only") and args.version:
        print(f"! {product} is published for its current release only; "
              f"fetching that", file=sys.stderr)
    want = spec.get("archive_version") or args.version or "latest"
    if want in have and (have[want] / "index" / "catalog.json").is_file() \
            and not args.force:
        print(f"{product} {want} is already here: {have[want]}",
              file=sys.stderr)
        return 0
    if not getattr(args, "no_build", False) and not have_pymupdf():
        raise SystemExit(
            "fetch converts the PDFs, which needs PyMuPDF. Install it with\n"
            "  pip install pymupdf\n"
            "or run this command through uv, which needs no install:\n"
            "  uv run --with pymupdf python3 " + " ".join(sys.argv))
    slug = "latest" if want == "latest" else common.version_short(want)
    url = spec.get("archive_url") or (
        f"https://docs.intersystems.com/{spec['urlkey']}{slug}"
        f"/csp/docbook/pdfs.zip")
    lib.store.mkdir(parents=True, exist_ok=True)
    tmp = lib.store / f".fetch-{product}-{slug}.zip"
    print(f"Downloading {url}", file=sys.stderr)
    download(url, tmp)
    # an archive that spans releases (Components) is named, not numbered
    version = spec.get("archive_version") or archive_release(tmp)
    if not version:
        tmp.unlink()
        raise SystemExit(f"{url}: no release number in the PDFs' metadata")
    if want != "latest" and version != want:
        print(f"! asked for {want}, the archive is release {version}",
              file=sys.stderr)
    path = lib.store / product / version
    target = path / "PDF" / "pdfs.zip"
    target.parent.mkdir(parents=True, exist_ok=True)
    tmp.replace(target)
    common.write_set_info(path, source=url, preview=bool(args.preview),
                          fetched=time.strftime("%Y-%m-%d"))
    print(f"{product} {version} → {target}", file=sys.stderr)
    if getattr(args, "no_build", False):
        return 0
    args.product, args.version = product, version
    return cmd_build(args, common.Library([lib.store], lib.store, "fetch"),
                     config)


def fetch_kong(args, lib, config, spec, have):
    """Kong's pages for the newest Gateway release, converted and indexed."""
    import build_index
    import kong2md
    only = args.only.split(",") if getattr(args, "only", None) else None
    path, release = kong2md.fetch(lib.store, spec, args.force, args.jobs,
                                  only, have)
    if path is None or getattr(args, "no_build", False):
        return 0
    kong2md.convert(path)
    one = common.Library([lib.store], lib.store, "fetch")
    build_index.build(common.resolve(one, config, "Kong", release,
                                     require_index=False, use_pin=False),
                      config)
    return 0


def project_folder() -> Path:
    """The git work tree around the current folder, else the folder itself."""
    try:
        top = subprocess.run(["git", "rev-parse", "--show-toplevel"],
                             capture_output=True, text=True, check=True)
        return Path(top.stdout.strip())
    except (OSError, subprocess.CalledProcessError):
        return Path.cwd()


def cmd_pin(args, lib, config):
    """Record the release a project uses, then make sure it is downloaded."""
    path = project_folder() / common.PROJECT_FILE
    product = common.canonical_product(config, args.product)
    companion = config["products"].get(product or "", {}).get("companion")
    try:
        current = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        current = {}
    if args.clear:
        if companion and isinstance(current.get("versions"), dict):
            current["versions"].pop(product, None)
            if not current["versions"]:
                current.pop("versions")
        if not companion or not current:
            path.unlink(missing_ok=True)
            print(f"removed {path}; the newest release is the default again")
        else:
            path.write_text(json.dumps(current, indent=1) + "\n",
                            encoding="utf-8")
            print(f"{path}: {json.dumps(current)}")
        return 0
    if not (args.product or args.version):
        pin, pinned_by = common.project_pin()
        print(json.dumps(pin) + f"  ({pinned_by})" if pinned_by
              else "no release pinned here")
        return 0
    if companion:
        # Kong 3.14: the IAM this project runs, next to its IRIS release
        if not args.version:
            raise SystemExit(f"pin {product} with --version, e.g. the IAM "
                             f"release the project runs")
        current.setdefault("versions", {})[product] = args.version
        path.write_text(json.dumps(current, indent=1) + "\n", encoding="utf-8")
        print(f"{path}: {json.dumps(current)}")
        if product in lib.sets() or args.no_fetch:
            return 0
        args.product, args.version = product, None
        return cmd_fetch(args, lib, config)
    pin = {k: v for k, v in current.items() if k == "versions"}
    if args.product:
        pin["product"] = product
    if args.version:
        pin["version"] = args.version
    path.write_text(json.dumps(pin, indent=1) + "\n", encoding="utf-8")
    print(f"{path}: {json.dumps(pin)}")
    if os.environ.get("ISC_DOCS_VERSION") or os.environ.get("ISC_DOCS_PRODUCT"):
        print("! $ISC_DOCS_PRODUCT/$ISC_DOCS_VERSION are set and take "
              "precedence over this file")
    product = pin.get("product") or config.get("default_product")
    if not args.version or args.version in lib.sets().get(product, {}) \
            or args.no_fetch:
        return 0
    args.product, args.version = product, args.version
    return cmd_fetch(args, lib, config)


def cmd_doctor(args, lib, config):
    ok = True
    print(f"python:  {sys.version.split()[0]}")
    try:
        import fitz
        print(f"pymupdf: {fitz.__doc__.splitlines()[0].split(':')[0]}")
    except ImportError:
        print("pymupdf: MISSING (needed only for `build`)")
    print(f"sqlite:  {sqlite3.sqlite_version}")
    try:
        sqlite3.connect(":memory:").execute(
            "CREATE VIRTUAL TABLE t USING fts5(a)")
        print("fts5:    yes")
    except sqlite3.OperationalError:
        print("fts5:    MISSING — search will not work")
        ok = False
    print(f"ripgrep: {'yes' if shutil.which('rg') else 'no (grep fallback)'}")
    print(f"downloads go to: {lib.store}  ({lib.origin})")
    pin, pinned_by = common.project_pin()
    if pinned_by:
        print(f"pinned here: {json.dumps(pin)}  ({pinned_by})")
    for root in lib.roots:
        print(f"library: {root}" + ("" if root.is_dir() else "  (empty)"))
    sets = lib.sets()
    for product, versions in common.available(lib).items():
        for version in versions:
            path = sets[product][version]
            md = len(list((path / "md").glob("*.md"))) if (path / "md").is_dir() else 0
            catalog = path / "index" / "catalog.json"
            where = "shipped" if path.parent.parent == common.BUNDLED_ROOT \
                else str(path.parent.parent)
            label = f"{product} {version}" + (
                " (preview)" if common.is_preview(path) else "")
            if not catalog.is_file():
                print(f"  {label}: {md} md files, NO INDEX "
                      f"— run `build --product {product} --version {version}`"
                      f"  [{where}]")
                ok = False
                continue
            data = json.loads(catalog.read_text(encoding="utf-8"))
            docs = data["documents"]
            stale = [d["id"] for d in docs if d["stale"]]
            pdf_dir = path / "PDF"
            has_pdf = (pdf_dir.is_dir() and (any(pdf_dir.glob("*.zip"))
                                             or any(pdf_dir.glob("*.pdf")))) \
                or (path / "source").is_dir()
            pages = sum(d["pages"] for d in docs)
            print(f"  {label}: {len(docs)} documents, "
                  + (f"{pages} pages, " if pages else "")
                  + f"{sum(d['sections'] for d in docs)} sections"
                  + (f", {len(stale)} at an older release" if stale else "")
                  + ("" if has_pdf else "; no source PDFs")
                  + f"  [{where}]")
            if md != len(docs):
                print(f"    ! {md} markdown files but {len(docs)} indexed "
                      f"— re-run build")
                ok = False
    if args.deep:
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        import qa_check
        res = common.resolve(lib, config, args.product, args.version)
        ok = qa_check.run(res, config) and ok
    return 0 if ok else 1


# ---------------------------------------------------------------------------
def build_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(
        prog="isc_docs.py",
        description="Search and read the InterSystems documentation corpus.")
    ap.add_argument("--root", help="corpus root (default: auto-detect)")
    sub = ap.add_subparsers(dest="cmd", required=True)

    def shared(p):
        p.add_argument("--product", help="e.g. IRISForHealth, IRIS")
        p.add_argument("--version", help="e.g. 2026.2")
        p.add_argument("--json", action="store_true")
        return p

    def reader(p):
        p.add_argument("--no-backfill", action="store_true",
                       help="do not take books missing from this set "
                            "from an older version")
        return shared(p)

    def converter(p):
        p.add_argument("--force", action="store_true",
                       help="reconvert even when the PDF is unchanged")
        p.add_argument("--jobs", type=int, help="worker processes")
        p.add_argument("--only", help="comma-separated doc ids, e.g. GSQL,RCOS")
        p.add_argument("--images", action="store_true",
                       help="extract screenshots into md/assets/<DOCID>/")
        p.add_argument("--dry-run", action="store_true",
                       help="convert and report, write nothing")
        p.add_argument("--preview", action="store_true",
                       help="mark the set as a preview: used only when asked "
                            "for by version, never as the default")

    s = reader(sub.add_parser("search", help="rank sections by relevance"))
    s.add_argument("query")
    s.add_argument("-n", "--limit", type=int, default=8)
    s.add_argument("--doc", help="restrict to one document id")
    s.set_defaults(func=cmd_search)

    s = reader(sub.add_parser("show", help="print one section"))
    s.add_argument("target", help="DOC, DOC#ANCHOR or DOC:LINE")
    s.add_argument("--section", help='section number, e.g. "3.2"')
    s.add_argument("--children", action="store_true",
                   help="include nested subsections")
    s.add_argument("--all", action="store_true", help="dump the whole document")
    s.add_argument("--depth", type=int, default=0)
    s.add_argument("--max-bytes", type=int, default=DEFAULT_MAX_BYTES)
    s.set_defaults(func=cmd_show)

    s = reader(sub.add_parser("toc", help="section tree of one document"))
    s.add_argument("doc")
    s.add_argument("--depth", type=int, default=2)
    s.set_defaults(func=cmd_toc)

    s = reader(sub.add_parser("list", help="list documents"))
    s.add_argument("--grep", help="filter on id or title")
    s.set_defaults(func=cmd_list)

    s = reader(sub.add_parser("resolve", help="show which corpus is used"))
    s.set_defaults(func=cmd_resolve)

    s = reader(sub.add_parser("grep", help="regex sweep over the markdown"))
    s.add_argument("pattern")
    s.add_argument("-i", "--ignore-case", action="store_true")
    s.add_argument("--max-count", type=int, default=3)
    s.set_defaults(func=cmd_grep)

    s = shared(sub.add_parser(
        "index", help="rebuild the search index from the Markdown (no PDFs needed)"))
    s.set_defaults(func=cmd_index)

    s = shared(sub.add_parser("build", help="convert PDFs and rebuild the index"))
    converter(s)
    s.set_defaults(func=cmd_build)

    s = shared(sub.add_parser(
        "fetch", help="download a PDF set from docs.intersystems.com and build it"))
    s.add_argument("--no-build", action="store_true",
                   help="download only; run `build` later")
    converter(s)
    s.set_defaults(func=cmd_fetch)

    s = shared(sub.add_parser(
        "pin", help="record the release this project uses, and fetch it"))
    s.add_argument("--clear", action="store_true", help="remove the pin")
    s.add_argument("--no-fetch", action="store_true",
                   help="record the pin only; do not download")
    converter(s)
    s.set_defaults(func=cmd_pin)

    s = shared(sub.add_parser("doctor", help="check the install"))
    s.add_argument("--deep", action="store_true", help="run conversion QA too")
    s.set_defaults(func=cmd_doctor)
    return ap


def main(argv=None) -> int:
    common.utf8_stdio()
    args = build_parser().parse_args(argv)
    lib = common.find_library(args.root)
    config = common.load_config(lib)
    return args.func(args, lib, config)


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except BrokenPipeError:
        os._exit(0)
