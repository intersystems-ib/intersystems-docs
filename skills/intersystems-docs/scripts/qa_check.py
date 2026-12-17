#!/usr/bin/env python3
"""
qa_check.py — verify that the generated Markdown faithfully represents the PDFs.

The strongest signal is structural: every PDF bookmark must appear as a heading.
On top of that this checks that page furniture was stripped, that fences and
tables are well formed, that every cross-document link resolves, and — when
PyMuPDF is available — that no document silently lost most of its text.

    qa_check.py                     check the default corpus
    qa_check.py --deep              also compare against the PDF text
    qa_check.py --doc GSQL          check one document
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common  # noqa: E402

NBSP_RUN = re.compile(" {3,}")
DOT_LEADER = re.compile(r"\.{8,}\s*\d+\s*$")   # "Section Title ......... 42"
FENCE = re.compile(r"^\s*```")
LINK = re.compile(r"\]\((?!https?:|#)([A-Za-z0-9_.-]+)\.md(?:#([^)\s]+))?\)")
REQUIRED_KEYS = ("id", "title", "product", "version", "pages", "source_url")
TEXT_RATIO_MIN = 0.95


def prose_lines(text: str):
    """Yield (line_number, line) outside fenced code blocks."""
    fenced = False
    for number, line in enumerate(text.splitlines(), 1):
        if FENCE.match(line):
            fenced = not fenced
            continue
        if not fenced:
            yield number, line


def frontmatter(text: str) -> dict:
    if not text.startswith("---\n"):
        return {}
    end = text.find("\n---\n", 3)
    if end < 0:
        return {}
    out = {}
    for line in text[4:end].splitlines():
        key, _, value = line.partition(":")
        out[key.strip()] = value.strip().strip('"')
    return out


def collect_anchors(md_dir: Path) -> dict[str, set[str]]:
    anchors: dict[str, set[str]] = {}
    for path in md_dir.glob("*.md"):
        found = set(re.findall(r'<a id="([^"]+)"></a>', path.read_text(encoding="utf-8")))
        anchors[path.stem] = found
    return anchors


def pdf_source(res: common.Resolution) -> Path | None:
    """The PDF archive directory, when it is present.

    The source manuals are deliberately not kept in git, so a fresh clone has
    the Markdown but no PDFs; the checks that read them are skipped, not failed.
    """
    pdf_dir = res.path / "PDF"
    if not pdf_dir.is_dir():
        return None
    if any(pdf_dir.glob("*.zip")) or any(pdf_dir.glob("*.pdf")):
        return pdf_dir
    return None


def pdf_destinations(res: common.Resolution, wanted: set[str]) -> dict[str, set]:
    """Named destinations actually defined by each target PDF."""
    try:
        import fitz
    except ImportError:
        return {}
    out: dict[str, set] = {}
    pdf_dir = res.path / "PDF"
    for archive in sorted(pdf_dir.glob("*.zip")):
        with zipfile.ZipFile(archive) as zf:
            for member in zf.namelist():
                doc_id = Path(member).stem
                if not member.lower().endswith(".pdf") or doc_id not in wanted:
                    continue
                with fitz.open(stream=zf.read(member), filetype="pdf") as doc:
                    try:
                        out[doc_id] = set(doc.resolve_names())
                    except Exception:
                        out[doc_id] = set()
    return out


def pdf_text_lengths(res: common.Resolution, wanted: set[str]) -> dict[str, int]:
    try:
        import fitz
    except ImportError:
        return {}
    out: dict[str, int] = {}
    pdf_dir = res.path / "PDF"
    for archive in sorted(pdf_dir.glob("*.zip")):
        with zipfile.ZipFile(archive) as zf:
            for member in zf.namelist():
                if not member.lower().endswith(".pdf"):
                    continue
                doc_id = Path(member).stem
                if doc_id not in wanted:
                    continue
                with fitz.open(stream=zf.read(member), filetype="pdf") as doc:
                    out[doc_id] = body_chars(doc)
    for loose in sorted(pdf_dir.glob("*.pdf")):
        if loose.stem in wanted:
            with fitz.open(loose) as doc:
                out[loose.stem] = body_chars(doc)
    return out


def body_chars(doc) -> int:
    """Characters on the body pages only.

    The title page, the copyright boilerplate and the PDF's own table of
    contents are dropped by the converter on purpose, and in a six-page
    document they outweigh the content.
    """
    start = min(4, doc.page_count - 1)   # mirrors Converter.body_start()
    for level, title, page in doc.get_toc():
        if re.sub(r"\s+", "", title).lower() != "tableofcontents" and page > 0:
            start = page - 1
            break
    return sum(len(re.sub(r"\s+", "", doc[i].get_text("text")))
               for i in range(start, doc.page_count))


def run(res: common.Resolution, config: dict, deep: bool = False,
        only: str | None = None, quiet: bool = False) -> bool:
    md_dir = res.md_dir
    if not md_dir.is_dir():
        print(f"no markdown at {md_dir}", file=sys.stderr)
        return False
    manifest = {}
    manifest_path = res.index_dir / "manifest.json"
    if manifest_path.is_file():
        manifest = json.loads(manifest_path.read_text(encoding="utf-8")).get("docs", {})

    anchors = collect_anchors(md_dir)
    files = sorted(md_dir.glob("*.md"))
    if only:
        files = [f for f in files if f.stem.upper() == only.upper()]
        if not files:
            print(f"no document {only!r}", file=sys.stderr)
            return False

    problems: list[str] = []
    external: set[str] = set()
    dangling: list[tuple[str, str, str]] = []
    link_total = link_ok = 0
    checked = 0

    for path in files:
        text = path.read_text(encoding="utf-8")
        doc = path.stem
        checked += 1
        fm = frontmatter(text)
        missing = [k for k in REQUIRED_KEYS if not fm.get(k)]
        if missing:
            problems.append(f"{doc}: front matter missing {', '.join(missing)}")

        # Only headings outside code fences count: shell and Apache samples
        # legitimately contain lines like "#### BEGIN-ApacheCSP-SECTION ####".
        headings = furniture = leaders = 0
        for _, line in prose_lines(text):
            if re.match(r"^#{2,6} ", line):
                headings += 1
            if NBSP_RUN.search(line):
                furniture += 1
            if DOT_LEADER.search(line):
                leaders += 1
        if "\n## Contents\n" in text[:4000]:
            headings -= 1                      # the generated Contents block

        stats = manifest.get(doc, {}).get("stats", {})
        want = stats.get("bookmarks")
        if want is not None and headings != want:
            problems.append(
                f"{doc}: {headings} headings but {want} PDF bookmarks")
        if furniture:
            problems.append(f"{doc}: running header/footer survived "
                            f"on {furniture} line(s)")
        if leaders:
            problems.append(f"{doc}: {leaders} table-of-contents leader line(s)")
        if len(FENCE.findall(text)) % 2:
            problems.append(f"{doc}: unbalanced code fence")

        for target, anchor in LINK.findall(text):
            link_total += 1
            if target not in anchors:
                external.add(target)
                continue                       # a book not shipped in this set
            if anchor and anchor not in anchors[target]:
                dangling.append((doc, target, anchor))
                continue
            link_ok += 1

    if deep and pdf_source(res) is None:
        if not quiet:
            print(f"! no PDF archive under {res.path / 'PDF'} — skipping the "
                  f"checks that read the source manuals.\n"
                  f"  The archives are not kept in git; see "
                  f"references/adding-a-version.md.")
    elif deep:
        # A cross-reference can dangle because InterSystems' own PDF no longer
        # defines that destination.  Only an anchor that exists in the target
        # PDF but not in our Markdown is a conversion defect.
        real = pdf_destinations(res, {t for _, t, _ in dangling})
        lost = [(src, tgt, anc) for src, tgt, anc in dangling
                if anc in real.get(tgt, set())]
        for src, tgt, anc in lost[:20]:
            problems.append(f"{src}: link to {tgt}#{anc} exists in the PDF "
                            f"but not in the Markdown")
        if not quiet and dangling:
            print(f"stale upstream cross-references: {len(dangling) - len(lost)} "
                  f"(the target PDF does not define them either)")

        lengths = pdf_text_lengths(res, {f.stem for f in files})
        if not lengths and not quiet:
            print("! PyMuPDF is not installed (pip install pymupdf) — "
                  "skipping the text-coverage check")
        for path in files:
            source = lengths.get(path.stem)
            if not source:
                continue
            text = path.read_text(encoding="utf-8")
            # compare like with like: drop front matter and the generated
            # Contents block, which have no counterpart in the PDF body
            text = re.sub(r"\A---\n.*?\n---\n", "", text, flags=re.S)
            text = re.sub(r"\n## Contents\n.*?(?=\n[^\s-])", "\n", text,
                          count=1, flags=re.S)
            body = re.sub(r"\s+", "", text)
            ratio = len(body) / source
            if ratio < TEXT_RATIO_MIN:
                problems.append(
                    f"{path.stem}: markdown holds only {ratio:.0%} of the "
                    f"PDF's characters")

    if not quiet:
        print(f"{res.label}: checked {checked} document(s)")
        if link_total:
            print(f"cross-document links: {link_ok}/{link_total} resolve "
                  f"({link_ok / link_total:.1%}); {len(dangling)} point at a "
                  f"missing anchor, {sum(1 for _ in external)} at "
                  f"{len(external)} book(s) not in this set")
        if problems:
            print(f"\n{len(problems)} problem(s):")
            for line in problems[:60]:
                print(f"  - {line}")
            if len(problems) > 60:
                print(f"  … and {len(problems) - 60} more")
        else:
            print("no problems found")
    return not problems


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="QA the generated Markdown")
    ap.add_argument("--root")
    ap.add_argument("--product")
    ap.add_argument("--version")
    ap.add_argument("--doc")
    ap.add_argument("--deep", action="store_true",
                    help="also compare character counts against the PDFs")
    args = ap.parse_args(argv)
    common.utf8_stdio()
    lib = common.find_library(args.root)
    config = common.load_config(lib)
    res = common.resolve(lib, config, args.product, args.version,
                         require_index=False)
    return 0 if run(res, config, args.deep, args.doc) else 1


if __name__ == "__main__":
    raise SystemExit(main())
