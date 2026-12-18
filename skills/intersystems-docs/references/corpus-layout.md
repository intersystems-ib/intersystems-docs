# Corpus layout and index schemas

Read this before scripting against the corpus. Everything below is produced by
`scripts/build_index.py` and is safe to parse; nothing else in the tree is a
stable interface.

## Directory contract

The library is two folders, searched together, the first one winning when both
hold the same set:

1. the **download folder**, where `fetch` writes: `$ISC_DOCS_ROOT`, else
   `"root"` in `~/.config/isc-docs/config.json`, else `~/.local/share/isc-docs/`;
2. the skill's own **`docs/`** folder, with the set the plugin ships.

`--root <folder>` replaces both with that one folder. Each has the same shape:

```
<folder>/
├── corpus.json                  product registry (aliases, fallback chain, URL template)
└── <Product>/<Version>/
    ├── set.json                 facts the PDFs lack: {"preview": true}, fetch source
    ├── PDF/pdfs.zip             the shipped manuals — the only input (not in git)
    ├── md/<DOCID>.md            one Markdown file per manual
    │   └── assets/<DOCID>/      images, only when converted with --images
    └── index/
        ├── catalog.json         per-document metadata
        ├── catalog.md           doc-id -> title table, for humans and for Claude
        ├── sections.jsonl       one row per heading, with byte and line offsets
        ├── docs.sqlite          SQLite FTS5 full-text index (rebuildable, gitignored)
        └── manifest.json        build provenance and source hashes
```

`<Product>` and `<Version>` are directory names; `corpus.json` maps loose names
onto them. A version directory counts as present once it has `PDF/` or `md/`,
and as usable once `index/catalog.json` exists. A set whose `set.json` says
`"preview": true` (written by `fetch --preview` or `build --preview`) is used
only when asked for by version or pinned, never as the default.

A project pins a release in `.isc-docs.json` at its root
(`{"product": "IRISForHealth", "version": "2025.1"}`, written by
`isc_docs.py pin`), found by walking up from the current folder. A
`"versions"` object records the releases of companion products, such as the
IAM a project runs (`"versions": {"Kong": "3.14"}`, written by `pin --product
kong --version 3.14`); a command naming that product reports it.
`$ISC_DOCS_PRODUCT` / `$ISC_DOCS_VERSION` take precedence over it, and an
explicit `--product` / `--version` over both.

`PDF/` and `index/docs.sqlite` are excluded from git — the archives are large
and the database is derived. The upstream repository tracks two sets
(`IRISForHealth/2026.3` and `Components/current`); sets converted locally are ignored by default and work
exactly the same, tracked or not. Nothing about *searching* depends on git: it
depends on `md/` and `index/` being on disk. Only *rebuilding* needs the PDF
archive back in place, which `isc_docs.py fetch` does.

**Document ids are the PDF basenames** (`GOBJ`, `RSQL`, `EHL72`) and are also the
`KEY=` parameter on `docs.intersystems.com`. They are unique across the set,
which is why cross-document links need no mapping table.

## Markdown front matter

```yaml
---
id: AHXDT
title: Data Transformations in InterSystems Healthcare Products
product: IRISForHealth
version: "2026.2"
release: Version 2026.2          # as printed in the PDF
doc_date: 2026-09-09
pages: 6
source_pdf: PDF/pdfs.zip!pdfs/pdfs/AHXDT.pdf
source_url: https://docs.intersystems.com/irisforhealth20262/…?KEY=AHXDT
stale_release: true              # only when release != the version directory
generated_by: pdf2md.py 1.0.0
---
```

`stale_release` marks a manual InterSystems did not refresh for this release —
its content is older than the rest of the set. `catalog.md` lists them together.

## Anchors

Every named destination in the PDF is emitted as `<a id="NAME"></a>` on its own
line immediately before the heading it labels:

```markdown
<a id="AHXDT_SDA"></a>

## 1 SDA: The Intermediary Format
```

Cross-document links therefore resolve as plain relative Markdown links —
`[SELECT](RSQL.md#RSQL_select)` — and work in any viewer, on GitHub, and for
`isc_docs.py show`.

## sections.jsonl

One JSON object per line, in document order:

| field | meaning |
| --- | --- |
| `doc` | document id |
| `anchor` | primary `<a id>` for the section, `""` if it has none |
| `level` | 1 = `##`, 2 = `###`, … (`#` is the document title) |
| `number` | leading section number, e.g. `"1.2"` or `"B.5"`, `""` if unnumbered |
| `title` | heading text, taken from the PDF bookmark |
| `path` | breadcrumb, e.g. `1 SDA… > 1.1 Transforming To and From SDA` |
| `byte_start` / `byte_end` | byte range of the section in the `.md` file |
| `line_start` / `line_end` | 1-based line range — pass these to `Read` |
| `url` | the document's `docs.intersystems.com` URL |

A section ends at the next heading of *any* level, so nested subsections are
separate rows. `isc_docs.py show --children` extends the range to the next
heading of the same or shallower level.

The generated `## Contents` block is deliberately **not** indexed as a section;
it would otherwise outrank real content for every heading word in the book.

## docs.sqlite

```sql
meta(key, value)                    -- index_version, product, version, generated, counts
docs(id, title, release, doc_date, pages, bytes, lines, sections, url, stale)
doc_fts(id UNINDEXED, title)        -- FTS5, for "which book covers X"
sections(sid, doc, anchor, level, number, title, path,
         byte_start, byte_end, line_start, line_end)
anchors(doc, name, sid)             -- every anchor, including non-heading ones
section_fts(doc UNINDEXED, sid UNINDEXED, title, path, body)   -- FTS5
```

Both FTS5 tables use `porter unicode61 remove_diacritics 2`, so English stemming
and accent-insensitive matching work. Rank with the same weights the CLI uses:

```sql
SELECT f.sid, f.doc, bm25(section_fts, 0, 0, 10, 3, 1) AS score,
       snippet(section_fts, 4, '<<', '>>', ' … ', 18)
FROM section_fts f
WHERE section_fts MATCH ?
ORDER BY score           -- bm25() is negative; lower is better
LIMIT 10;
```

Title is weighted 10x and the breadcrumb 3x against body text. The database is
opened read-only by the CLI and can be deleted at any time — `build` recreates
it, writing to a temporary file and renaming it into place so a partial build
never replaces a working index.

## manifest.json

`docs.<ID>.pdf_sha256` drives incremental conversion: a document is reconverted
only when its PDF bytes change, or when `--force` is passed. `stats.bookmarks`
and `stats.headings` are what `qa_check.py` compares to prove nothing was lost.

## Products that are not PDF releases

`corpus.json` marks two products differently from the IRIS releases:

- **`latest_only`**: the publisher keeps only current documentation. The
  newest set always answers; a version asked for or pinned is reported, not
  downloaded, and no book is backfilled from an older set.
- **`companion`**: never a fallback for another product, and never answers
  unless named with `--product`.

`Components/current` is built from
`https://docs.intersystems.com/components/csp/docbook/pdfs.zip` (`archive_url`)
like any PDF set, except that `listed_only` converts only the books the
archive's own `index.html` links to; its version is the name `current`
(`archive_version`), since the archive spans products and releases.

`Kong/<release>` is built by `scripts/kong2md.py` from the Markdown pages
listed in `https://developer.konghq.com/llms.txt`: the sections named in
`kong_sections`, without the paths in `kong_exclude` and without pages whose
`works_on` lacks `on-prem`. The pages are kept in `source/pages.zip` (with
`llms.txt` and `pages.json`), so `build --product kong` reconverts offline.
The release is the version of the Gateway Admin API specification listed
there. Each page becomes one document whose id is its URL path with dots
(`gateway/entities/route/` → `gateway.entities.route`; ids over 100 characters
are cut and end in a hash), with the same front matter as a PDF book (`pages:
0`; `release:` holds the page's minimum Gateway version, e.g. `Kong Gateway
3.10+`), an `<a id>` before every heading using the site's own anchor slugs,
and links to other kept pages rewritten to `<id>.md`. API reference pages, one
OpenAPI document each, get a section per operation and per component.
