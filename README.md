# InterSystems Documentation — searchable corpus + Claude Code skill

The official InterSystems manuals, converted from the shipped PDF archives into
clean, indexed Markdown, plus a Claude Code skill that searches them and the
tooling to add new product versions.

The point is to stop paying for documentation twice. `docs.intersystems.com`
renders client-side, so fetching a page returns an empty shell; the PDFs are
authoritative but opaque to text tooling. This repository converts each PDF set
once, indexes it, and makes any section reachable in milliseconds — by Claude or
from a shell.

| Product | Version | Documents | Pages | Sections |
| --- | --- | ---: | ---: | ---: |
| IRISForHealth | 2026.2 | 226 | 13,160 | 12,752 |

**The source PDFs are deliberately not stored here.** They are large (~66 MB per
version), and nothing needs them except a rebuild. Everything required to search
and read is committed.

---

# Part 1 — Using it as a skill

## Install as a plugin (recommended)

This repository is itself a Claude Code marketplace, and **the plugin carries
the corpus**: installing it brings the 226 converted manuals along with the
skill, so there is nothing else to download or configure.

In Claude Code:

```
/plugin marketplace add intersystems-ib/InterSystemsDocumentation
/plugin install intersystems-docs@intersystems-docs
```

The repository is private, so your GitHub account needs access to
`intersystems-ib`. Updates come through `/plugin update`.

**The first search builds the search index** (about a second, printed as a
one-line notice). The index is derived from the Markdown and is an order of
magnitude larger, so it is not shipped.

## Install as a user skill (for working on the corpus itself)

Use this if you are adding product versions or changing the converter — the
clone stays the source of truth and edits take effect with no reinstall.

```bash
git clone git@github.com:intersystems-ib/InterSystemsDocumentation.git
cd InterSystemsDocumentation
ln -s "$PWD/skills/intersystems-docs" ~/.claude/skills/intersystems-docs
```

Restart Claude Code, then check it:

```bash
python3 ~/.claude/skills/intersystems-docs/scripts/isc_docs.py doctor
```

Do **not** run both installs at once — you would get the same skill twice.

Requirements: Python 3.9+ and SQLite with FTS5 (standard on macOS and most Linux
builds). Searching and reading use the standard library only. `PyMuPDF` is needed
just to *build* — see Part 2.

## Three ways to call it

**1. Automatically.** Ask a documentation question in plain language; the skill
triggers on its own:

> *"search the InterSystems docs for how to restart a production"*
> *"what do the docs say about mirroring?"*
> *"¿qué dice la documentación sobre DTL?"*

**2. By name.** `/intersystems-docs`, optionally with an argument —
`/intersystems-docs restart a production`.

**3. From a shell**, with no Claude involved:

```bash
S=~/.claude/skills/intersystems-docs/scripts/isc_docs.py

python3 $S search "HL7 routing rule set"     # ranked sections across every book
python3 $S show EHL72#EHL72_ruleset          # print exactly that section
python3 $S toc GSQL --depth 2                # the shape of one book
python3 $S list --grep fhir                  # which books cover a subject
python3 $S grep "SetlTrn"                    # exact-string sweep
python3 $S doctor                            # check the install
```

## How the skill works

`search` returns ranked sections, each with a `DOC#ANCHOR` reference, the file
and line range, and a snippet. `show` takes that reference and prints one
section — never a whole book (`RSQL.md` alone is 2.1 MB). This search-then-show
loop is what keeps a documentation lookup cheap in context.

Documents are named by their InterSystems document id — `GOBJ.md`, `RSQL.md`,
`EHL72.md` — which is also the `KEY=` parameter on `docs.intersystems.com` and
the target of every cross-document link.

## Command reference

| Command | Use it for |
| --- | --- |
| `search "<words>"` | The default move. BM25-ranked sections across every book. |
| `show DOC#ANCHOR` | Print one section. Add `--children` for its subsections. |
| `toc DOC --depth 2` | The shape of one book. |
| `list --grep <text>` | Which books exist on a subject. |
| `resolve --product IRIS --version 2024.1` | Which corpus answers a request. |
| `grep "<regex>"` | Exact-string sweep (a method name, an error code). |
| `index` | Rebuild the search index from the Markdown. No PDFs, no PyMuPDF. |
| `build` | Convert new PDFs and rebuild the index (Part 2). |
| `doctor [--deep]` | Check the install; `--deep` re-verifies conversion fidelity. |

Add `--json` to any read command for structured output, `--product` /
`--version` to target a specific set, `-n` to change the hit count.

## Products and versions

Product names match loosely — `iris4h`, `iris for health`, `health connect` and
`IRISForHealth` all resolve to the same set. When a requested product or version
is absent, the tools fall back to the nearest available one and announce it on a
line starting with `!`:

```
! IRIS 2024.1 not available — using IRISForHealth 2026.2
```

The order is: the requested version → the highest older version of that product
→ the closest newer one → the product's fallback chain (IRIS for Health → IRIS →
HealthShare → Ensemble). Aliases and chains live in `corpus.json`.

---

# Part 2 — Adding a new product version

## 1. Get the PDF archive

InterSystems ships the documentation as a PDF archive per product and version.
On a running instance the manuals are also under
`<install-dir>/csp/docbook/pdfs/`. Any zip works — the converter walks it for
`*.pdf` at any depth, and loose `*.pdf` files are picked up too.

## 2. Put it in place — temporarily

```
<repo>/<Product>/<Version>/PDF/pdfs.zip
```

Use the directory names already in `corpus.json` (`IRISForHealth`, `IRIS`,
`HealthShare`, `Ensemble`, `Cache`) so aliases and the fallback chain keep
working. A genuinely new product needs an entry there:

```json
"IRIS": {
  "urlkey": "iris",
  "aliases": ["iris", "intersystems iris"],
  "fallback_products": ["IRISForHealth"]
}
```

`urlkey` plus the version without its dot builds the `docs.intersystems.com`
URL — `iris` + `20251` → `…/iris20251/…?KEY=GOBJ`. Check one URL in a browser
after the first build.

**The archive is ignored by git and does not need to be kept.** Once the build
is done you can delete it; the converted Markdown is what gets committed. Keep
it only if you expect to re-run the converter itself.

## 3. Build

```bash
python3 skills/intersystems-docs/scripts/isc_docs.py build --product IRIS --version 2025.1
```

Roughly 40 seconds for a 226-document set on 8 cores. Conversion is the slow
half; indexing takes about a second.

| Flag | Effect |
| --- | --- |
| `--jobs N` | worker processes; defaults to CPUs − 2 |
| `--force` | reconvert even when the PDF is unchanged |
| `--only GSQL,RCOS` | just these documents — the fast loop when tuning |
| `--images` | extract screenshots into `md/assets/<DOCID>/` |
| `--dry-run` | convert and report, write nothing |

Builds are incremental, content-hashed and deterministic: re-running with no new
PDFs reports `0 converted, 226 unchanged` in a fraction of a second, and an
unchanged document is never rewritten, so it never shows up in `git diff`.

Needs `PyMuPDF` (`pip install pymupdf`). It is the only non-stdlib dependency,
and only this step uses it.

## 4. Verify

```bash
python3 skills/intersystems-docs/scripts/qa_check.py --deep
python3 skills/intersystems-docs/scripts/isc_docs.py search "mirroring" --product IRIS --version 2025.1
```

`qa_check` proves the conversion is faithful, per document: every PDF bookmark
has a matching heading, no running header/footer or table-of-contents leaders
survived, code fences balance, front matter is complete, every cross-document
link resolves or is provably stale upstream, and the Markdown retains at least
95% of the characters on the PDF's body pages. Treat any reported problem as a
conversion bug — the checks are tuned to be silent when the corpus is right.

The current set passes all of them: **226/226 documents, every one of ~12,750
bookmarks matched, median text retention 108%.**

## 5. Commit — Markdown only

```bash
git add IRISForHealth corpus.json && git commit -m "Add IRIS 2025.1 documentation"
```

`.gitignore` keeps `*.zip`, `*.pdf` and the rebuildable `docs.sqlite` out. You
can now delete the archive from `PDF/`.

## Refreshing an existing version

Put the new archive back in place and re-run `build`. Only documents whose PDF
bytes changed are reconverted. If you change the *converter* rather than the
PDFs, pass `--force`, since nothing else would trigger a rebuild.

---

# What is and is not in git

Versioned: the converted Markdown, the index metadata, the tooling, the skill.

| Excluded | Why | Consequence |
| --- | --- | --- |
| `**/PDF/*.zip`, `*.pdf` | ~66 MB per version, and nothing needs them except a rebuild | A clone can search everything but cannot re-convert until an archive is supplied |
| `**/index/docs.sqlite` | 50 MB binary, fully derived | `isc_docs.py build` regenerates it in about a second |

Every command says so plainly when the PDFs are absent — `doctor` reports
`no source PDFs (search works, rebuilding needs them)`.

`.gitattributes` routes `*.zip` and `*.pdf` through **git-lfs**, so if you ever
decide an archive should be versioned after all, `git add -f path/to/pdfs.zip`
stores it as an LFS object instead of bloating the pack. Run `git lfs install`
once per clone first.

# How the conversion works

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
- paragraphs, code blocks and tables that straddle a page break are stitched back
  together; page furniture is stripped; end-of-line hyphenation is undone without
  breaking genuine compounds like `built-in`.

Screenshots are omitted by default (`--images` extracts them) and vector diagrams
are flattened to their labels. Full mapping and known limits:
`skills/intersystems-docs/references/conversion-notes.md`.

# Layout

```
├── corpus.json                  product registry: aliases, fallback chain, URL template
├── IRISForHealth/2026.2/
│   ├── PDF/                     where an archive goes during a build (not versioned)
│   ├── md/<DOCID>.md            226 converted manuals (25 MB)
│   └── index/                   catalog, section index, SQLite FTS5
├── .claude-plugin/              marketplace.json + plugin.json
└── skills/intersystems-docs/    the skill and all the tooling
    ├── SKILL.md
    ├── scripts/{isc_docs,pdf2md,build_index,qa_check,common}.py
    └── references/
        ├── corpus-layout.md     directory contract, front matter, index schemas
        ├── conversion-notes.md  what each PDF construct becomes, and the limits
        └── adding-a-version.md  the build runbook
```

# Licence and distribution

The converted manuals are **InterSystems Corporation's copyrighted
documentation**, reproduced here for internal use. Keep this repository private
and do not redistribute the contents of `*/md/`. The tooling under `skill/` is
the shareable part — it contains no documentation content and builds a corpus
from whatever PDFs you supply.
