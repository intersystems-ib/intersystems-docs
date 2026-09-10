# InterSystems Documentation — processable corpus

The official InterSystems manuals, converted from the shipped PDF archives into
clean, indexed Markdown, plus the tooling to rebuild it and a Claude Code skill
to search it.

The point is to stop paying for documentation twice. `docs.intersystems.com`
renders client-side, so fetching a page returns an empty shell; the PDFs are
authoritative but opaque to text tooling. This repository turns each PDF set
into Markdown once, indexes it, and makes any section reachable in milliseconds.

Current contents:

| Product | Version | Documents | Pages | Sections |
| --- | --- | ---: | ---: | ---: |
| IRISForHealth | 2026.2 | 226 | 13,160 | 12,752 |

## Quick start

```bash
S=skill/intersystems-docs/scripts/isc_docs.py

python3 $S search "HL7 routing rule set"     # rank sections across every book
python3 $S show EHL72#EHL72_ruleset          # print exactly that section
python3 $S toc GSQL --depth 2                # the shape of one book
python3 $S list --grep fhir                  # which books cover a subject
python3 $S grep "SetlTrn"                    # exact-string sweep
python3 $S doctor                            # check the install
```

`search` returns a ranked list of sections with a `DOC#ANCHOR` reference, the
file and line range, and a snippet. `show` takes that reference and prints one
section — never a whole 2 MB book.

## Layout

```
├── corpus.json                  product registry: aliases, fallback chain, URL template
├── IRISForHealth/2026.2/
│   ├── PDF/pdfs.zip             the shipped manuals — the only input (not versioned)
│   ├── md/<DOCID>.md            226 converted manuals (25 MB)
│   └── index/                   catalog, section index, SQLite FTS5
└── skill/intersystems-docs/     the Claude Code skill and all the tooling
    ├── SKILL.md
    ├── scripts/{isc_docs,pdf2md,build_index,qa_check,common}.py
    └── references/
```

Documents are named by their InterSystems document id — `GOBJ.md`, `RSQL.md`,
`EHL72.md` — which is also the `KEY=` parameter on `docs.intersystems.com` and
the target of every cross-document link.

## Installing the skill

```bash
ln -s "$PWD/skill/intersystems-docs" ~/.claude/skills/intersystems-docs
```

The skill finds the corpus via `$ISC_DOCS_ROOT` → `~/.config/isc-docs/config.json`
(`{"root": "…"}`) → the repository it lives in → `~/dev/InterSystemsDocumentation`.
Nothing is hard-coded, so the skill is publishable on its own and anyone can
point it at their own PDF sets.

## What is and is not in git

Versioned: the converted Markdown, the index metadata, the tooling, the skill.

Not versioned:

| Excluded | Why | How to get it back |
| --- | --- | --- |
| `**/PDF/*.zip`, `*.pdf` | ~66 MB per product/version, and each new version adds another | Keep the archives on disk or a shared drive; drop one back under `<Product>/<Version>/PDF/` to rebuild |
| `**/index/docs.sqlite` | 50 MB binary, fully derived | `isc_docs.py build` — about a second |

A clone is immediately useful without either: **search and read work from the
committed Markdown and index alone.** Only rebuilding needs the PDFs, and every
command says so plainly when they are absent (`doctor` reports `no source
PDFs`).

`.gitattributes` routes `*.zip` and `*.pdf` through **git-lfs**, so if you ever
want an archive versioned after all, `git add -f path/to/pdfs.zip` stores it as
an LFS object rather than bloating the pack. Run `git lfs install` once per
clone first.

## Adding a product or version

Get the PDF archive from InterSystems (or `<install-dir>/csp/docbook/pdfs/` on a
running instance), drop it at `<Product>/<Version>/PDF/pdfs.zip`, and build:

```bash
python3 skill/intersystems-docs/scripts/isc_docs.py build --product IRIS --version 2025.1
```

Conversion is parallel (~40 s for 226 documents on 8 cores), deterministic and
content-hashed — rebuilding with no new PDFs reports `0 converted, 226 unchanged`
and rewrites nothing. When a requested product or version is absent, the tools
fall back to the nearest available set and say so on a `!` line. Details in
`skill/intersystems-docs/references/adding-a-version.md`.

## How the conversion works

The manuals are RenderX XEP output from InterSystems' DocBook source, which makes
them unusually structured. The converter uses that structure instead of guessing
from layout:

- **headings come from the PDF bookmark tree**, never from on-page text — page
  text is sometimes kerned into `1 SDA:The Intermediary Format`, and font size
  does not track heading level;
- **named destinations become `<a id>` anchors**, so cross-document references
  turn into working relative links — `[SELECT](RSQL.md#RSQL_select)`;
- fonts map onto structure: Courier 8 is a code block, Courier 9.5 is inline
  code, Times-Italic is emphasis, bold `Note:` becomes a GitHub alert;
- paragraphs, code blocks and tables that straddle a page break are stitched
  back together; page furniture is stripped; end-of-line hyphenation is undone
  without breaking genuine compounds like `built-in`.

Screenshots are omitted by default (`--images` extracts them) and vector
diagrams are flattened to their labels. Full mapping and limits:
`skill/intersystems-docs/references/conversion-notes.md`.

## Verifying a build

```bash
python3 skill/intersystems-docs/scripts/qa_check.py --deep
```

Per document: every PDF bookmark has a matching heading, no page furniture or
table-of-contents leaders survived, code fences balance, front matter is
complete, cross-document links resolve or are provably stale upstream, and the
Markdown keeps at least 95% of the characters on the PDF's body pages.

The current corpus passes every check: **226/226 documents, all ~12,750
bookmarks matched, median text retention 108%**. 9,909 of 10,352 cross-document
links resolve; the remainder point at books not shipped in this archive or at
destinations InterSystems' own PDFs no longer define — `--deep` confirms this by
reading the target PDFs.

## Requirements

Python 3.9+ and SQLite with FTS5 (standard on macOS and most Linux builds).
`PyMuPDF` is needed only to *build*: `pip install pymupdf`. Searching and reading
use the standard library alone. `ripgrep` is used by `grep` when present.

## Licence and distribution

The converted manuals are **InterSystems Corporation's copyrighted
documentation**, reproduced here for local use. Keep this repository private and
do not redistribute the contents of `*/md/` or `*/PDF/`. The tooling under
`skill/` is the part intended to be shared — it ships with no documentation
content and builds a corpus from whatever PDFs you supply.
