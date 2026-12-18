#!/usr/bin/env python3
"""
pdf2md.py — convert InterSystems product documentation PDFs into Markdown.

These PDFs are produced by RenderX XEP from InterSystems' DocBook source, which
makes them unusually regular: every book carries a complete bookmark outline,
named destinations for every anchor, real hyperlinks (including cross-document
ones), and a small fixed set of fonts that map one-to-one onto document
structure.  This converter reads that structure instead of guessing from
geometry alone.

See references/conversion-notes.md for the full mapping and its known limits.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
import time
import zipfile
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

try:
    import fitz  # PyMuPDF
except ImportError:  # pragma: no cover
    sys.stderr.write("pdf2md requires PyMuPDF:  pip install pymupdf\n")
    raise

TOOL_VERSION = "1.0.0"

# ---------------------------------------------------------------------------
# Style constants, measured across the corpus (see conversion-notes.md).
# ---------------------------------------------------------------------------
HEADER_Y = 45.0          # anything ending above this is a running header
FOOTER_Y = 752.0         # anything starting below this is a running footer
BODY_X = 54.0            # left margin of unindented body text
INDENT_UNIT = 18.0       # each list / definition level indents by 18pt
HEADING_MIN_SIZE = 11.0  # Helvetica-Bold >= 11pt is a heading
DOC_TITLE_SIZE = 24.0    # Helvetica-Bold >= 24pt with no bookmark is the title
CODE_BLOCK_MAX_SIZE = 8.6  # Courier 8.0 = block code, Courier 9.5 = inline code
LINE_MERGE_TOL = 2.5     # baselines within this many points are one visual line
PARA_GAP = 16.0          # vertical gap that separates paragraphs

BULLETS = {"•", "–", "—", "●", "▪", "◦", "-", "⁃"}
BARE_MARKER = re.compile(r"^(?:[A-Z]|\d{1,3})$")
ORDERED_RE = re.compile(r"^(?:\d{1,3}|[a-z]|[ivxlc]{1,5})[.)]$")
ADMONITIONS = {
    "note:": "NOTE", "notes:": "NOTE", "important:": "IMPORTANT", "tip:": "TIP",
    "caution:": "CAUTION", "warning:": "WARNING", "attention:": "IMPORTANT",
}
GFM_ADMONITION = {
    "NOTE": "NOTE", "IMPORTANT": "IMPORTANT", "TIP": "TIP",
    "CAUTION": "CAUTION", "WARNING": "WARNING",
}
LANG_MAP = {
    "objectscript": "objectscript", "class member": "objectscript",
    "class definition": "objectscript", "routine": "objectscript",
    "python": "python", "embedded python": "python", "sql": "sql",
    "xml": "xml", "xsl": "xml", "xslt": "xml", "html": "html", "json": "json",
    "java": "java", "javascript": "javascript", "c++": "cpp", "c#": "csharp",
    ".net": "csharp", "basic": "basic", "terminal": "text", "shell": "bash",
    "unix": "bash", "windows": "bat", "csp": "html", "dtl": "xml", "bpl": "xml",
    "yaml": "yaml", "hl7": "text", "ini": "ini", "cpf": "ini",
}
# Compounds that are genuinely hyphenated; the corpus-derived whitelist below
# extends this per document.
SEED_COMPOUNDS = {
    "built-in", "read-only", "write-once", "case-sensitive", "case-insensitive",
    "third-party", "run-time", "real-time", "end-user", "cross-reference",
    "command-line", "high-availability", "read-write", "left-hand",
    "right-hand", "so-called", "well-known", "up-to-date", "one-to-many",
    "many-to-many", "one-to-one", "point-in-time", "in-place", "on-premises",
}
SENTENCE_END = (".", ":", "!", "?", '"', ")", "”", ";")


# ---------------------------------------------------------------------------
# small helpers
# ---------------------------------------------------------------------------
def norm(s: str) -> str:
    """Whitespace-insensitive key used to match on-page text to bookmarks."""
    return re.sub(r"\s+", "", s).replace(" ", "").lower()


def slug(text: str) -> str:
    s = re.sub(r"[^\w\s-]", "", text.lower()).strip()
    return re.sub(r"[\s_]+", "-", s)


def version_short(version: str) -> str:
    return version.replace(".", "")


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def is_code_font(font: str, size: float) -> bool:
    if font.startswith("Courier"):
        return True
    # Class / property names are set in small sans inside Times body text.
    return font.startswith("Helvetica") and "Bold" not in font and size < 9.5


def span_kind(span: dict) -> str:
    font, size = span["font"], span["size"]
    if font.startswith("Courier"):
        return "code"
    if font.startswith("Helvetica") and "Bold" not in font and size < 9.5:
        return "code"
    bold = "Bold" in font
    ital = "Italic" in font or "Oblique" in font
    if bold and ital:
        return "strongem"
    if bold:
        return "strong"
    if ital:
        return "em"
    return "plain"


IDENTIFIER_RE = re.compile(r"^[\s]*[%$^]?[A-Za-z0-9_.]+(\(\))?[\s]*$")


def looks_like_identifier(text: str) -> bool:
    t = text.strip()
    if not t or " " in t:
        return False
    return bool(
        t.startswith(("%", "$", "^", "##"))
        or "()" in t
        or ("." in t and IDENTIFIER_RE.match(t))
    )


def wrap(kind: str, text: str) -> str:
    """Apply inline markers, hoisting surrounding whitespace outside them."""
    if not text.strip():
        return text
    lead = text[: len(text) - len(text.lstrip())]
    trail = text[len(text.rstrip()):]
    core = text.strip()
    if kind == "code":
        fence = "`"
        while fence in core:
            fence += "`"
        pad = " " if core.startswith("`") or core.endswith("`") else ""
        return f"{lead}{fence}{pad}{core}{pad}{fence}{trail}"
    if kind == "strong":
        return f"{lead}**{core}**{trail}"
    if kind == "em":
        return f"{lead}*{core}*{trail}"
    if kind == "strongem":
        return f"{lead}***{core}***{trail}"
    return text


# ---------------------------------------------------------------------------
# page geometry
# ---------------------------------------------------------------------------
def rule_bands(page) -> tuple[float, float]:
    """Header/footer rules are full-width hairlines; use them when present."""
    top, bottom = HEADER_Y, FOOTER_Y
    for d in page.get_drawings():
        r = d["rect"]
        # Only the true page furniture: a full-text-width hairline in the very
        # top or bottom margin.  Reference pages also draw a decorative rule
        # under section headings, and tables draw full-width row separators.
        if r.height > 2.5 or r.width < 470:
            continue
        if r.y0 < 50:
            top = max(top, r.y1 + 1)
        elif r.y0 > 740:
            bottom = min(bottom, r.y0 - 1)
    return top, bottom


def page_tables(page, min_drawings: int = 4):
    """find_tables() is ~10x the cost of text extraction, so gate it."""
    rules = 0
    for d in page.get_drawings():
        r = d["rect"]
        if r.width > 400 and r.height < 2.5:
            continue
        rules += 1
    if rules < min_drawings:
        return []
    try:
        found = page.find_tables()
    except Exception:
        return []
    out = []
    for t in found.tables:
        try:
            rows = t.extract()
        except Exception:
            continue
        if not rows or len(rows) < 2:
            continue
        out.append((fitz.Rect(t.bbox), rows))
    return out


DIAGRAM_MIN_PARTS = 12
DIAGRAM_GAP = 18.0
DIAGRAM_LABEL_MAX = 60


def diagram_regions(page, table_rects):
    """Bounding boxes of clustered vector art (flow charts, figures).

    Clustering matters: a single union of every drawing on the page would
    stretch from the first box to the last and swallow the prose in between.
    """
    rects = []
    for d in page.get_drawings():
        r = d["rect"]
        if r.width > 400 and r.height < 2.5:
            continue
        if r.is_empty or (r.width < 1 and r.height < 1):
            continue
        if any(tr.intersects(r) for tr in table_rects):
            continue
        rects.append(fitz.Rect(r))

    clusters: list[dict] = []
    for r in rects:
        grown = fitz.Rect(r.x0 - DIAGRAM_GAP, r.y0 - DIAGRAM_GAP,
                          r.x1 + DIAGRAM_GAP, r.y1 + DIAGRAM_GAP)
        hits = [c for c in clusters if c["box"].intersects(grown)]
        if not hits:
            clusters.append({"box": fitz.Rect(r), "n": 1})
            continue
        base = hits[0]
        base["box"] |= r
        base["n"] += 1
        for other in hits[1:]:
            base["box"] |= other["box"]
            base["n"] += other["n"]
            clusters.remove(other)

    return [c["box"] for c in clusters
            if c["n"] >= DIAGRAM_MIN_PARTS
            and c["box"].height >= 60 and c["box"].width >= 120]


def logical_lines(page, top, bottom, skip_rects):
    """Text lines, with same-baseline fragments merged into one visual line."""
    raw = []
    for block in page.get_text("dict")["blocks"]:
        if block["type"] != 0:
            continue
        for line in block["lines"]:
            spans = [s for s in line["spans"] if s["text"]]
            if not any(s["text"].strip() for s in spans):
                continue
            x0, y0, x1, y1 = line["bbox"]
            if y1 < top or y0 > bottom:
                continue
            mid = fitz.Point((x0 + x1) / 2, (y0 + y1) / 2)
            if any(r.contains(mid) for r in skip_rects):
                continue
            raw.append({"y": y0, "x0": x0, "x1": x1, "spans": spans})
    raw.sort(key=lambda r: (round(r["y"], 1), r["x0"]))
    merged = []
    for r in raw:
        if merged and abs(r["y"] - merged[-1]["y"]) <= LINE_MERGE_TOL:
            merged[-1]["segs"].append(r)
            merged[-1]["segs"].sort(key=lambda s: s["x0"])
        else:
            merged.append({"y": r["y"], "segs": [r]})
    for m in merged:
        m["spans"] = [s for seg in m["segs"] for s in seg["spans"]]
        m["text"] = "".join(s["text"] for s in m["spans"])
        m["x0"] = m["segs"][0]["x0"]
    return merged


# ---------------------------------------------------------------------------
# link resolution
# ---------------------------------------------------------------------------
def link_target(link: dict) -> str | None:
    """Turn a PDF link into a Markdown target, or None if not representable."""
    uri = link.get("uri")
    if uri:
        return uri
    fname = link.get("file")
    if fname:
        base, _, frag = fname.partition("#")
        doc_id = Path(base).stem
        if not doc_id:
            return None
        anchor = ""
        if frag.startswith("nameddest="):
            anchor = "#" + frag[len("nameddest="):]
        return f"{doc_id}.md{anchor}"
    dest = link.get("nameddest")
    if dest:
        return f"#{dest}"
    return None


def page_links(page):
    out = []
    for l in page.get_links():
        tgt = link_target(l)
        if tgt:
            out.append((fitz.Rect(l["from"]), tgt))
    return out


# ---------------------------------------------------------------------------
# converter
# ---------------------------------------------------------------------------
class Converter:
    def __init__(self, data: bytes, doc_id: str, product: str, version: str,
                 url_template: str, source_pdf: str, want_images: bool = False,
                 asset_dir: Path | None = None):
        self.doc = fitz.open(stream=data, filetype="pdf")
        self.doc_id = doc_id
        self.product = product
        self.version = version
        self.url_template = url_template
        self.source_pdf = source_pdf
        self.want_images = want_images
        self.asset_dir = asset_dir
        self.blocks: list[dict] = []
        self.warnings: list[str] = []
        self.figure_n = 0
        self.pending_head = None
        self.ti = 0

    # -- metadata ----------------------------------------------------------
    def metadata(self) -> dict:
        m = self.doc.metadata or {}
        kw = m.get("keywords") or ""
        def grab(pat):
            hit = re.search(pat, kw)
            return hit.group(1).strip() if hit else ""
        release = grab(r"Release:\s*([^;]+)")
        return {
            "id": self.doc_id,
            "title": (m.get("title") or self.doc_id).strip(),
            "product": self.product,
            "version": self.version,
            "release": release,
            "doc_date": grab(r"Date:\s*([^;]+)"),
            "pages": self.doc.page_count,
            "source_pdf": self.source_pdf,
            "source_url": self.url_template.format(
                id=self.doc_id, vershort=version_short(self.version),
                version=self.version),
        }

    # -- pre-pass ----------------------------------------------------------
    def compound_words(self) -> set[str]:
        """Hyphenated words seen mid-line are real compounds, not hyphenation."""
        found = set(SEED_COMPOUNDS)
        for page in self.doc:
            for raw in page.get_text("text").splitlines():
                line = raw.rstrip()
                if line.endswith("-"):
                    line = line.rsplit(" ", 1)[0] if " " in line else ""
                for hit in re.finditer(r"\b([A-Za-z]{2,})-([A-Za-z]{2,})\b", line):
                    found.add(hit.group(0).lower())
        return found

    def body_start(self) -> int:
        """First page of real content: title page, copyright and TOC precede it."""
        for level, title, page in self.toc:
            if norm(title) != norm("Table of Contents"):
                return page - 1
        return min(4, self.doc.page_count - 1)

    def anchor_list(self) -> list[tuple[int, float, str]]:
        try:
            names = self.doc.resolve_names()
        except Exception:
            return []
        out = []
        height = self.doc[0].rect.height if self.doc.page_count else 792.0
        for name, info in names.items():
            if name in ("TOCchapters", "article-start") or name.startswith("TOC"):
                continue
            page = info.get("page")
            if page is None or page < 0:
                continue
            to = info.get("to")
            y = height - to[1] if to else 0.0
            out.append((page, y, name))
        out.sort(key=lambda a: (a[0], a[1]))
        return out

    # -- inline rendering --------------------------------------------------
    def render_spans(self, spans_with_x, links) -> str:
        runs: list[list] = []
        prev_x1 = None
        for x0, x1, span in spans_with_x:
            if prev_x1 is not None and x0 - prev_x1 > 3:
                runs.append(["plain", " ", None])
            prev_x1 = x1
            kind = span_kind(span)
            text = span["text"]
            if kind in ("strong", "strongem") and looks_like_identifier(text):
                kind = "code"
            mid = fitz.Point((x0 + x1) / 2,
                             (span["bbox"][1] + span["bbox"][3]) / 2)
            target = None
            for rect, tgt in links:
                if rect.contains(mid):
                    target = tgt
                    break
            runs.append([kind, text, target])
        # merge adjacent runs that share style and link target
        merged: list[list] = []
        for r in runs:
            if merged and merged[-1][0] == r[0] and merged[-1][2] == r[2]:
                merged[-1][1] += r[1]
            else:
                merged.append(list(r))
        # a link that spans styles: group consecutive runs with same target
        out = []
        i = 0
        while i < len(merged):
            target = merged[i][2]
            if target is None:
                out.append(wrap(merged[i][0], merged[i][1]))
                i += 1
                continue
            group = []
            while i < len(merged) and merged[i][2] == target:
                group.append(merged[i])
                i += 1
            inner = "".join(wrap(k, t) for k, t, _ in group)
            lead = inner[: len(inner) - len(inner.lstrip())]
            trail = inner[len(inner.rstrip()):]
            core = inner.strip()
            if not core:
                out.append(inner)
                continue
            safe = target.replace("(", "%28").replace(")", "%29") if " " in target else target
            out.append(f"{lead}[{core}]({safe}){trail}")
        return "".join(out)

    def render_line(self, line, links, skip_first_seg=False) -> str:
        segs = line["segs"][1:] if skip_first_seg else line["segs"]
        items = []
        for seg in segs:
            for s in seg["spans"]:
                items.append((s["bbox"][0], s["bbox"][2], s))
        items.sort(key=lambda t: t[0])
        return self.render_spans(items, links).strip()

    # -- block helpers -----------------------------------------------------
    def push(self, block):
        self.blocks.append(block)

    def last(self):
        return self.blocks[-1] if self.blocks else None

    MARK = r"(?:\*{1,3}|`{1,3}|_{1,3})"
    LINK_TAIL = re.compile(r"\[([^\]]*)\]\(([^)]+)\)$")
    LINK_HEAD = re.compile(r"^\[([^\]]*)\]\(([^)]+)\)")
    HYPHEN_TAIL = re.compile(r"([A-Za-z]{2,})-(" + MARK + r")?$")
    HYPHEN_HEAD = re.compile(r"^(" + MARK + r")?([A-Za-z]{2,})")

    def join(self, prev: str, nxt: str) -> str:
        """Join two wrapped lines, undoing hyphenation and split links."""
        if not prev:
            return nxt
        if not nxt:
            return prev

        # A hyperlink broken across lines is one link, not two.
        tail, head = self.LINK_TAIL.search(prev), self.LINK_HEAD.match(nxt)
        if tail and head and tail.group(2) == head.group(2):
            inner = self.join(tail.group(1), head.group(1))
            return (prev[:tail.start()] + f"[{inner}]({tail.group(2)})"
                    + nxt[head.end():])

        left = self.HYPHEN_TAIL.search(prev)
        if left:
            right = self.HYPHEN_HEAD.match(nxt)
            if right and (left.group(2) or "") == (right.group(1) or ""):
                compound = f"{left.group(1)}-{right.group(2)}".lower()
                if compound not in self.compounds:
                    # drop the hyphen, and the emphasis markers that would
                    # otherwise split the word in two
                    marker = left.group(2) or ""
                    return (prev[:left.end(1)] + nxt[len(marker):]
                            if marker else prev[:-1] + nxt)
                return prev + nxt
        return prev + " " + nxt

    def depth_of(self, x: float) -> int:
        return max(0, min(6, int(round((x - BODY_X) / INDENT_UNIT))))

    def is_heading_font(self, spans) -> bool:
        real = [s for s in spans if s["text"].strip()]
        if not real:
            return False
        # Headings may embed inline code ("6.2 Direct Calls to DispatchRequest"
        # sets the identifier in Courier-Bold), so judge by the dominant span.
        biggest = max(real, key=lambda s: s["size"])
        if not biggest["font"].startswith("Helvetica-Bold"):
            return False
        if biggest["size"] < HEADING_MIN_SIZE:
            return False
        return all("Bold" in s["font"] or s["font"].startswith("Courier")
                   for s in real)

    # -- headings ----------------------------------------------------------
    def emit_heading(self, level: int, title: str):
        names = self.pending_anchors
        self.pending_anchors = []
        self.push({"t": "h", "level": level, "text": title, "anchors": names})

    def flush_pending_head(self):
        """Emit a heading whose on-page text never completed the bookmark."""
        if not self.pending_head:
            return
        level, title, _ = self.pending_head["bm"]
        self.ti = self.pending_head["index"] + 1
        self.pending_head = None
        self.emit_heading(level, title)

    def try_heading(self, line, pno) -> bool:
        key = norm(line["text"])
        if not key:
            return False
        if self.pending_head:
            bm = self.pending_head["bm"]
            if self.pending_head.get("mode") == "suffix":
                # Chapter pages print a huge "1" / "A" and then the title;
                # the bookmark spells it "1 Title" or "Appendix A: Title".
                if norm(bm[1]).endswith(key):
                    self.flush_pending_head()
                    return True
                self.flush_pending_head()
                return False
            combined = self.pending_head["key"] + key
            if norm(bm[1]).startswith(combined):
                self.pending_head["key"] = combined
                if combined == norm(bm[1]):
                    self.flush_pending_head()
                return True
            # The page lays the title out differently from the bookmark, e.g.
            # a big "A" plus "Object-Specific ..." for "Appendix A: Object-
            # Specific ...".  Trust the bookmark and re-try this line.
            self.flush_pending_head()
        bare = BARE_MARKER.match(line["text"].strip())
        if bare and self.ti < len(self.toc):
            level, title, page = self.toc[self.ti]
            if page <= pno + 2 and re.search(
                    r"(?:^|\s)" + re.escape(bare.group(0)) + r"(?:\s|:|$)", title):
                self.pending_head = {"bm": (level, title, page), "key": key,
                                     "index": self.ti, "mode": "suffix"}
                return True

        for j in range(self.ti, min(self.ti + 6, len(self.toc))):
            level, title, page = self.toc[j]
            if page > pno + 2:
                break
            nt = norm(title)
            if nt == key:
                if j > self.ti:
                    for k in range(self.ti, j):
                        self.warnings.append(f"bookmark not found on page: {self.toc[k][1]!r}")
                self.ti = j + 1
                self.emit_heading(level, title)
                return True
            if j == self.ti and nt.startswith(key):
                self.pending_head = {"bm": (level, title, page), "key": key,
                                     "index": j}
                return True
        return False

    # -- block builders ----------------------------------------------------
    def add_code(self, line):
        text = line["text"].rstrip()
        last = self.last()
        if last and last["t"] == "code" and self.continues(line):
            last["lines"].append(text)
            return
        lang = ""
        indent = self.depth_of(line["x0"])
        if last and last["t"] == "label":
            label = last["text"].strip().lower().rstrip(":")
            if label in LANG_MAP:
                lang = LANG_MAP[label]
                self.blocks.pop()
        self.push({"t": "code", "lang": lang, "lines": [text], "indent": indent,
                   "labelled": bool(lang)})

    def add_li(self, line, ordered, marker, links):
        content_x = line["segs"][1]["x0"]
        depth = self.depth_of(line["segs"][0]["x0"])
        text = self.render_line(line, links, skip_first_seg=True)
        self.push({"t": "li", "ordered": ordered, "marker": marker.rstrip(".)"),
                   "depth": depth, "text": text, "content_x": content_x})

    def add_admon(self, line, kind, links):
        text = self.render_line(line, links, skip_first_seg=True)
        self.push({"t": "admon", "kind": kind, "text": text,
                   "content_x": line["segs"][1]["x0"]})

    def add_table(self, rows):
        rows = [[(c or "").strip() for c in row] for row in rows]
        rows = [r for r in rows if any(c for c in r)]
        if len(rows) < 2:
            return
        last = self.last()
        if (last and last["t"] == "table" and self.cross_page
                and len(last["rows"][0]) == len(rows[0])
                and norm("".join(last["rows"][0])) == norm("".join(rows[0]))):
            last["rows"].extend(rows[1:])
            return
        self.push({"t": "table", "rows": rows})

    def add_figure(self, rect, xref, pno):
        self.figure_n += 1
        path = ""
        if self.want_images and self.asset_dir is not None:
            try:
                img = self.doc.extract_image(xref)
                self.asset_dir.mkdir(parents=True, exist_ok=True)
                name = f"p{pno + 1:04d}-{self.figure_n}.{img['ext']}"
                (self.asset_dir / name).write_bytes(img["image"])
                path = f"assets/{self.doc_id}/{name}"
            except Exception as exc:
                self.warnings.append(f"image extraction failed: {exc}")
        self.push({"t": "figure", "n": self.figure_n, "page": pno + 1, "path": path})

    def add_para(self, line, links):
        text = self.render_line(line, links)
        if not text:
            return
        last = self.last()
        if last and last["t"] in ("para", "li", "admon") and self.continues(line):
            anchor_x = last.get("content_x", last.get("x", BODY_X))
            if abs(line["x0"] - anchor_x) <= 3.0:
                last["text"] = self.join(last["text"], text)
                return
        self.push({"t": "para", "text": text, "x": line["x0"],
                   "indent": self.depth_of(line["x0"])})

    def continues(self, line) -> bool:
        """True when this line belongs to the block already in progress."""
        if self.cross_page:
            last = self.last()
            if last is None:
                return False
            if last["t"] == "code":
                return True
            tail = (last.get("text") or "").rstrip()
            return bool(tail) and not tail.endswith(SENTENCE_END)
        return (line["y"] - self.last_y) <= PARA_GAP

    # -- images ------------------------------------------------------------
    def page_images(self, page):
        out = []
        for info in page.get_images(full=True):
            xref = info[0]
            try:
                rects = page.get_image_rects(xref)
            except Exception:
                rects = []
            for r in rects:
                if r.width < 24 or r.height < 24:
                    continue
                out.append((r, xref))
        return out

    # -- main loop ---------------------------------------------------------
    def handle_line(self, line, links, pno):
        spans = [s for s in line["spans"] if s["text"].strip()]
        if not spans:
            return
        segs = line["segs"]
        first_text = "".join(s["text"] for s in segs[0]["spans"]).strip()

        if self.pending_head and not self.is_heading_font(spans):
            self.flush_pending_head()

        if self.is_heading_font(spans):
            if self.try_heading(line, pno):
                return
            if max(s["size"] for s in spans) >= DOC_TITLE_SIZE:
                return  # document or part title; emitted from metadata instead

        if all(s["font"].startswith("Courier") and s["size"] <= CODE_BLOCK_MAX_SIZE
               for s in spans):
            self.add_code(line)
            return

        if len(segs) >= 2 and first_text in BULLETS:
            self.add_li(line, False, "-", links)
            return
        if len(segs) >= 2 and ORDERED_RE.match(first_text):
            self.add_li(line, True, first_text, links)
            return

        low = first_text.lower()
        if len(segs) >= 2 and low in ADMONITIONS and segs[0]["x0"] <= BODY_X + 60:
            self.add_admon(line, ADMONITIONS[low], links)
            return

        if (all(s["font"].startswith("Helvetica-Bold") for s in spans)
                and len(line["text"].strip()) <= 48):
            self.push({"t": "label", "text": line["text"].strip(), "x": line["x0"]})
            return

        self.add_para(line, links)

    def convert(self) -> tuple[str, dict]:
        # Books carry a dangling "Index" bookmark pointing at page 0; the
        # back-of-book index itself is not in the PDF.
        self.toc = [t for t in self.doc.get_toc()
                    if norm(t[1]) != norm("Table of Contents") and t[2] > 0]
        meta = self.metadata()
        self.compounds = self.compound_words()
        anchors = self.anchor_list()
        ai = 0
        self.pending_anchors = []
        self.last_y = -1e9
        self.cross_page = False

        for pno in range(self.body_start(), self.doc.page_count):
            page = self.doc[pno]
            top, bottom = rule_bands(page)
            tables = page_tables(page)
            table_rects = [r for r, _ in tables]
            diags = diagram_regions(page, table_rects)
            lines = logical_lines(page, top, bottom, table_rects)

            items = []
            labels: dict[int, list[str]] = {}
            for line in lines:
                box = None
                text = line["text"].strip()
                # Headings and prose stay in the flow even when a figure is
                # drawn around them; only short labels belong to the diagram.
                if (diags and text and len(text) <= DIAGRAM_LABEL_MAX
                        and not self.is_heading_font(line["spans"])):
                    cx = (line["x0"] + line["segs"][-1]["x1"]) / 2
                    point = fitz.Point(cx, line["y"] + 4)
                    box = next((i for i, d in enumerate(diags)
                                if d.contains(point)), None)
                if box is not None:
                    # Diagram labels sit at unrelated x positions on a shared
                    # baseline; keep them as separate labels.
                    for seg in line["segs"]:
                        part = "".join(sp["text"] for sp in seg["spans"]).strip()
                        if part:
                            labels.setdefault(box, []).append(part)
                    continue
                items.append((line["y"], 0, "line", line))
            for rect, rows in tables:
                items.append((rect.y0, 1, "table", rows))
            for index, parts in labels.items():
                items.append((diags[index].y0, 2, "diagram", parts))
            for rect, xref in self.page_images(page):
                items.append((rect.y0, 3, "image", (rect, xref, pno)))
            items.sort(key=lambda it: (round(it[0], 1), it[1]))

            # A named destination sits just above the heading it labels, so
            # bind it to the next heading rather than to the text in between.
            head_ys = sorted(l["y"] for l in lines
                             if self.is_heading_font(l["spans"]))
            page_anchors = []
            while ai < len(anchors) and anchors[ai][0] < pno:
                page_anchors.append((-1e9, anchors[ai][2]))
                ai += 1
            while ai < len(anchors) and anchors[ai][0] == pno:
                ay = anchors[ai][1]
                bind = next((hy for hy in head_ys
                             if -3 <= hy - ay <= 140), ay)
                page_anchors.append((bind, anchors[ai][2]))
                ai += 1
            page_anchors.sort(key=lambda a: a[0])
            pi = 0

            links = page_links(page)
            self.cross_page = True
            for y, _, kind, payload in items:
                while pi < len(page_anchors) and page_anchors[pi][0] <= y + 3:
                    self.pending_anchors.append(page_anchors[pi][1])
                    pi += 1
                n_before = len(self.blocks)
                if kind == "line":
                    self.handle_line(payload, links, pno)
                elif kind == "table":
                    self.add_table(payload)
                elif kind == "diagram":
                    self.push({"t": "diagram", "labels": payload})
                elif kind == "image":
                    self.add_figure(*payload)
                if self.pending_anchors:
                    self.blocks.insert(
                        n_before, {"t": "anchor", "names": self.pending_anchors})
                    self.pending_anchors = []
                self.last_y = y
                self.cross_page = False
            if pi < len(page_anchors):
                self.push({"t": "anchor",
                           "names": [n for _, n in page_anchors[pi:]]})

        leftover = [a[2] for a in anchors[ai:]]
        if leftover:
            self.push({"t": "anchor", "names": leftover})
        for entry in self.toc[self.ti:]:
            self.warnings.append(f"bookmark never matched: {entry[1]!r}")

        markdown = self.render(meta)
        stats = {
            "headings": sum(1 for b in self.blocks if b["t"] == "h"),
            "bookmarks": len(self.toc),
            "tables": sum(1 for b in self.blocks if b["t"] == "table"),
            "code_blocks": sum(1 for b in self.blocks if b["t"] == "code"),
            "figures": sum(1 for b in self.blocks if b["t"] == "figure"),
            "warnings": len(self.warnings),
        }
        return markdown, stats

    # -- rendering ---------------------------------------------------------
    def render(self, meta) -> str:
        out: list[str] = ["---"]
        for key in ("id", "title", "product", "version", "release", "doc_date",
                    "pages", "source_pdf", "source_url"):
            out.append(f"{key}: {yaml_scalar(meta[key])}")
        if meta["release"] and self.version not in meta["release"]:
            out.append("stale_release: true")
        out.append(f"generated_by: pdf2md.py {TOOL_VERSION}")
        out.append("---")
        out.append("")
        out.append(f"# {meta['title']}")
        out.append("")

        heads = [b for b in self.blocks if b["t"] == "h"]
        if heads:
            out.append("## Contents")
            out.append("")
            for h in heads:
                pad = "  " * max(0, h["level"] - 1)
                anchor = h["anchors"][0] if h["anchors"] else slug(h["text"])
                out.append(f"{pad}- [{h['text']}](#{anchor})")
            out.append("")

        list_depth = None
        stack: list[int] = []
        prev = None
        for b in self.blocks:
            kind = b["t"]
            if kind == "li":
                if prev != "li":
                    out.append("")
                # Map the PDF's absolute indents onto consecutive markdown
                # levels, so a list that starts indented is still a list.
                while stack and stack[-1] > b["depth"]:
                    stack.pop()
                if not stack or stack[-1] < b["depth"]:
                    stack.append(b["depth"])
                depth = len(stack) - 1
                marker = f"{b['marker']}." if b["ordered"] else "-"
                out.append("  " * depth + f"{marker} {b['text']}")
                list_depth = depth
                prev = "li"
                continue
            if prev == "li":
                out.append("")

            if kind == "anchor":
                out.append("".join(f'<a id="{n}"></a>' for n in b["names"]))
                out.append("")
            elif kind == "h":
                if b["anchors"]:
                    out.append("".join(f'<a id="{n}"></a>' for n in b["anchors"]))
                    out.append("")
                out.append("#" * min(6, b["level"] + 1) + " " + b["text"])
                out.append("")
                list_depth, stack = None, []
            elif kind == "para":
                pad = self.pad_for(b["indent"], list_depth)
                out.append(pad + b["text"])
                out.append("")
                if b["indent"] == 0:
                    list_depth, stack = None, []
            elif kind == "code":
                pad = self.pad_for(b["indent"], list_depth)
                fence = "```"
                body = "\n".join(b["lines"])
                while fence in body:
                    fence += "`"
                lang = b["lang"] or ("" if b.get("labelled") else infer_lang(b["lines"]))
                out.append(pad + fence + lang)
                out.extend(pad + l for l in b["lines"])
                out.append(pad + fence)
                out.append("")
            elif kind == "table":
                out.extend(table_md(b["rows"]))
                out.append("")
            elif kind == "admon":
                out.append(f"> [!{GFM_ADMONITION.get(b['kind'], 'NOTE')}]")
                out.append(f"> {b['text']}")
                out.append("")
            elif kind == "label":
                out.append(f"**{b['text']}**")
                out.append("")
            elif kind == "figure":
                if b["path"]:
                    out.append(f"![Figure {b['n']}]({b['path']})")
                else:
                    out.append(f"> **Figure {b['n']}** — image omitted "
                               f"(see PDF page {b['page']})")
                out.append("")
            elif kind == "diagram":
                labels = " · ".join(b["labels"])
                out.append(f"> **Diagram:** {labels}")
                out.append("")
            prev = kind

        text = "\n".join(out)
        text = re.sub(r"\n{3,}", "\n\n", text)
        return text.rstrip() + "\n"

    @staticmethod
    def pad_for(indent: int, list_depth) -> str:
        if list_depth is None or indent <= list_depth:
            return ""
        return "  " * (list_depth + 1)


def yaml_scalar(value) -> str:
    if isinstance(value, int):
        return str(value)
    text = str(value)
    if not text:
        return '""'
    if re.search(r'[:#\'"\[\]{}]|^\s|\s$', text) or text[0] in "&*!|>%@`-?":
        return '"' + text.replace("\\", "\\\\").replace('"', '\\"') + '"'
    return text


XML_RE = re.compile(r"^\s*<[A-Za-z?!][\w:.-]*[\s>/]")
SQL_RE = re.compile(r"^\s*(select|insert\s+into|update\s+\w|delete\s+from|"
                    r"create\s+(table|view|index|procedure)|alter\s+table|"
                    r"drop\s+table)\b", re.I | re.M)
PY_RE = re.compile(r"^\s*(import\s+\w|from\s+\w+\s+import|def\s+\w+\s*\(|"
                   r"class\s+\w+.*:\s*$|print\()", re.M)
COS_RE = re.compile(r"##class\(|\$\$\$|\$SYSTEM|^\s*(set|do|write|quit|kill|merge|"
                    r"new|tstart|tcommit|zwrite)\s", re.I | re.M)
CLS_RE = re.compile(r"^\s*(Class\s+[\w.%]+\s+Extends|Method\s+\w+\(|"
                    r"ClassMethod\s+\w+\(|Property\s+\w+\s+As|Parameter\s+\w+)", re.M)


def infer_lang(lines: list[str]) -> str:
    """Best-effort fence language when the PDF carried no style label."""
    body = "\n".join(lines)
    if not body.strip():
        return ""
    if CLS_RE.search(body) or COS_RE.search(body):
        return "objectscript"
    if XML_RE.match(body) and "</" in body:
        return "xml"
    if SQL_RE.search(body):
        return "sql"
    if PY_RE.search(body):
        return "python"
    if body.lstrip().startswith("{") and '":' in body:
        return "json"
    return ""


def table_md(rows) -> list[str]:
    width = max(len(r) for r in rows)
    padded = [list(r) + [""] * (width - len(r)) for r in rows]

    def cell(value):
        return (value or "").replace("|", "\\|").replace("\n", "<br>").strip()

    lines = ["| " + " | ".join(cell(c) for c in padded[0]) + " |",
             "| " + " | ".join("---" for _ in padded[0]) + " |"]
    for row in padded[1:]:
        lines.append("| " + " | ".join(cell(c) for c in row) + " |")
    return lines


# ---------------------------------------------------------------------------
# driver
# ---------------------------------------------------------------------------
def discover_sources(version_dir: Path) -> list[dict]:
    """Every PDF under <version>/PDF, whether zipped or loose."""
    pdf_dir = version_dir / "PDF"
    if not pdf_dir.is_dir():
        return []
    jobs = []
    for archive in sorted(pdf_dir.glob("*.zip")):
        with zipfile.ZipFile(archive) as zf:
            for member in zf.namelist():
                if member.lower().endswith(".pdf") and not member.startswith("__"):
                    jobs.append({"zip": str(archive), "member": member,
                                 "doc_id": Path(member).stem})
    for loose in sorted(pdf_dir.glob("*.pdf")):
        jobs.append({"zip": None, "member": str(loose), "doc_id": loose.stem})
    seen, unique = set(), []
    for job in jobs:
        if job["doc_id"] in seen:
            continue
        seen.add(job["doc_id"])
        unique.append(job)
    return sorted(unique, key=lambda j: j["doc_id"])


def listed_books(version_dir: Path) -> set[str] | None:
    """Doc ids the archive's own index.html links to, upper-cased.

    The Components archive keeps superseded PDFs (IAM 0.34, a 2025.2 copy of
    the System Administration Guide…) next to the current ones; its index page
    lists only the current books.  None when there is no index page.
    """
    found: set[str] = set()
    seen_index = False
    for archive in sorted((version_dir / "PDF").glob("*.zip")):
        with zipfile.ZipFile(archive) as zf:
            for member in zf.namelist():
                if member.lower().endswith("index.html"):
                    seen_index = True
                    html = zf.read(member).decode("utf-8", "replace")
                    found |= {m.upper() for m in re.findall(
                        r'href="[^"]*?([^"/]+)\.pdf"', html, re.I)}
    return found if seen_index else None


def read_source(job: dict) -> bytes:
    if job["zip"]:
        with zipfile.ZipFile(job["zip"]) as zf:
            return zf.read(job["member"])
    return Path(job["member"]).read_bytes()


def source_label(job: dict, version_dir: Path) -> str:
    if job["zip"]:
        rel = Path(job["zip"]).relative_to(version_dir)
        return f"{rel}!{job['member']}"
    return str(Path(job["member"]).relative_to(version_dir))


def convert_one(job: dict) -> dict:
    started = time.time()
    try:
        data = read_source(job)
        sha = sha256_bytes(data)
        out_path = Path(job["out"])
        if not job["force"] and job.get("known_sha") == sha and out_path.is_file():
            return {"id": job["doc_id"], "skipped": True, "pdf_sha256": sha,
                    "stats": job.get("known_stats", {}), "warnings": []}
        converter = Converter(
            data, job["doc_id"], job["product"], job["version"],
            job["url_template"], job["source_label"], job["want_images"],
            Path(job["asset_dir"]) if job.get("asset_dir") else None)
        markdown, stats = converter.convert()
        if not job["dry_run"]:
            out_path.parent.mkdir(parents=True, exist_ok=True)
            previous = out_path.read_text(encoding="utf-8") if out_path.is_file() else None
            if previous != markdown:
                # bytes, not text: no CRLF on Windows, same file everywhere
                out_path.write_bytes(markdown.encode("utf-8"))
                written = True
            else:
                written = False
        else:
            written = False
        return {
            "id": job["doc_id"], "skipped": False, "written": written,
            "pdf_sha256": sha, "md_sha256": sha256_bytes(markdown.encode()),
            "bytes": len(markdown.encode()), "stats": stats,
            "warnings": converter.warnings[:20],
            "seconds": round(time.time() - started, 2),
        }
    except Exception as exc:  # keep one bad PDF from killing the run
        import traceback
        return {"id": job["doc_id"], "error": f"{exc}",
                "trace": traceback.format_exc()[-800:], "warnings": []}


def main(argv=None) -> int:
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import common

    ap = argparse.ArgumentParser(description="Convert InterSystems doc PDFs to Markdown")
    ap.add_argument("--root", help="corpus root (default: auto-detected)")
    ap.add_argument("--product")
    ap.add_argument("--version")
    ap.add_argument("--only", help="comma separated doc ids")
    ap.add_argument("--jobs", type=int, default=max(1, (os.cpu_count() or 4) - 2))
    ap.add_argument("--force", action="store_true", help="reconvert unchanged PDFs")
    ap.add_argument("--images", action="store_true", help="extract embedded images")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--quiet", action="store_true")
    args = ap.parse_args(argv)

    common.utf8_stdio()
    lib = common.find_library(args.root)
    config = common.load_config(lib)
    res = common.resolve(lib, config, args.product, args.version,
                         require_index=False)
    for note in res.notes:
        print(f"! {note}", file=sys.stderr)

    jobs = discover_sources(res.path)
    if not jobs:
        print(f"No PDFs under {res.path / 'PDF'}.\n"
              f"The source archives are not kept in git — put the manuals for "
              f"{res.label} at\n  {res.path / 'PDF'}/pdfs.zip\n"
              f"and run this again. The converted Markdown in md/ is usable "
              f"without them; only rebuilding needs the PDFs.", file=sys.stderr)
        return 1
    if config["products"].get(res.product, {}).get("listed_only"):
        listed = listed_books(res.path)
        if listed is not None:
            jobs = [j for j in jobs if j["doc_id"].upper() in listed]
    if args.only:
        wanted = {d.strip().upper() for d in args.only.split(",")}
        jobs = [j for j in jobs if j["doc_id"].upper() in wanted]
        if not jobs:
            print("--only matched no documents", file=sys.stderr)
            return 1

    md_dir = res.md_dir
    manifest_path = res.index_dir / "manifest.json"
    manifest = {}
    if manifest_path.is_file():
        try:
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        except ValueError:
            manifest = {}
    known = manifest.get("docs", {})
    url_template = common.doc_url(config, res.product, res.version, "{id}")

    for job in jobs:
        job.update({
            "out": str(md_dir / f"{job['doc_id']}.md"),
            "asset_dir": str(md_dir / "assets" / job["doc_id"]),
            "product": res.product, "version": res.version,
            "url_template": url_template,
            "source_label": source_label(job, res.path),
            "want_images": args.images, "force": args.force,
            "dry_run": args.dry_run,
            "known_sha": known.get(job["doc_id"], {}).get("pdf_sha256"),
            "known_stats": known.get(job["doc_id"], {}).get("stats", {}),
        })

    started = time.time()
    results = []
    if args.jobs > 1 and len(jobs) > 1:
        with ProcessPoolExecutor(max_workers=args.jobs) as pool:
            for i, result in enumerate(pool.map(convert_one, jobs, chunksize=1), 1):
                results.append(result)
                if not args.quiet:
                    report(result, i, len(jobs))
    else:
        for i, job in enumerate(jobs, 1):
            result = convert_one(job)
            results.append(result)
            if not args.quiet:
                report(result, i, len(jobs))

    errors = [r for r in results if r.get("error")]
    converted = [r for r in results if not r.get("error") and not r.get("skipped")]
    skipped = [r for r in results if r.get("skipped")]

    if not args.dry_run:
        docs = dict(known)
        for r in results:
            if r.get("error"):
                continue
            docs[r["id"]] = {k: r[k] for k in ("pdf_sha256", "md_sha256", "bytes",
                                               "stats") if k in r}
        manifest_path.parent.mkdir(parents=True, exist_ok=True)
        manifest_path.write_text(json.dumps({
            "tool_version": TOOL_VERSION,
            "product": res.product, "version": res.version,
            "generated": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
            "docs": docs,
        }, indent=1, sort_keys=True) + "\n", encoding="utf-8")

    elapsed = time.time() - started
    print(f"\n{len(converted)} converted, {len(skipped)} unchanged, "
          f"{len(errors)} failed in {elapsed:.1f}s -> {md_dir}")
    warn_total = sum(len(r.get("warnings", [])) for r in results)
    if warn_total:
        print(f"{warn_total} structural warnings (run qa_check.py for detail)")
    for err in errors:
        print(f"  FAILED {err['id']}: {err['error']}", file=sys.stderr)
    return 1 if errors else 0


def report(result: dict, i: int, total: int):
    if result.get("error"):
        flag, extra = "FAIL", result["error"][:60]
    elif result.get("skipped"):
        flag, extra = "skip", ""
    else:
        stats = result.get("stats", {})
        extra = (f"{stats.get('headings', 0)}/{stats.get('bookmarks', 0)} headings"
                 f", {stats.get('tables', 0)} tables, {result.get('bytes', 0) // 1024}KB")
        flag = "ok" if not result.get("warnings") else "warn"
    print(f"[{i:3d}/{total}] {result['id']:<14} {flag:<5} {extra}")


if __name__ == "__main__":
    raise SystemExit(main())
