---
name: intersystems-docs
description: Search and read the official InterSystems product documentation (IRIS, IRIS for Health, HealthShare, Health Connect, Ensemble, Cache) from a local, indexed Markdown corpus built from the PDF manuals. Use this instead of fetching docs.intersystems.com, which renders client-side and returns almost nothing to a fetch. Use whenever a question needs an authoritative answer about ObjectScript, InterSystems SQL, class definitions, interoperability and productions, HL7, FHIR, DICOM, security, mirroring, system administration, the Management Portal, configuration parameters, error codes, or any InterSystems API, and whenever the user names a documentation book by its KEY (RSQL, RCOS, GOBJ, GSQL, EHL72, GSA, ROBJ, RACS). Trigger phrases include "InterSystems docs", "IRIS documentation", "what do the docs say", "ObjectScript reference", "SQL reference", "which book covers", "cite the documentation", "documentacion de IRIS", "buscar en la documentacion".
---

# InterSystems documentation — search and read

A local corpus of the official InterSystems manuals, converted from the shipped
PDFs into Markdown and indexed for full-text search. It is authoritative: the
text is InterSystems', not a summary, and every section carries the
`docs.intersystems.com` URL it came from.

**Always prefer this skill over the web.** `docs.intersystems.com` is a
client-side-rendered application; fetching a page returns a shell with no
content. The corpus here is the same material, already extracted.

## One entry point

Every command below is `scripts/isc_docs.py`, inside **this skill's own
directory** — the base directory printed when this skill was loaded. Use that
path; it is the only one that is correct for both install methods:

```bash
python3 <skill directory>/scripts/isc_docs.py <command> …
```

Typically that is one of:

```bash
# installed as a plugin
python3 ~/.claude/plugins/cache/intersystems-docs/intersystems-docs/*/skills/intersystems-docs/scripts/isc_docs.py …
# installed as a user skill (symlinked clone)
python3 ~/.claude/skills/intersystems-docs/scripts/isc_docs.py …
```

The script finds its own documentation corpus; it needs no arguments to locate
anything.

| Command | Use it for |
| --- | --- |
| `search "<words>"` | The default move. BM25-ranked sections across every book. |
| `show DOC#ANCHOR` | Print exactly one section — the output of `search` hands you the ref. |
| `toc DOC --depth 2` | The shape of one book before choosing a section. |
| `list --grep fhir` | Which books exist on a subject. |
| `resolve --product IRIS --version 2024.1` | Which corpus actually answers a request. |
| `grep "<regex>"` | Exact-string sweep when full-text search is too fuzzy (a method name, an error code). |
| `build` | Convert new PDFs and rebuild the index. |
| `doctor [--deep]` | Check the install; `--deep` re-verifies conversion fidelity. |

Add `--json` to any read command for structured output, `--product` /
`--version` to target a specific set, `-n` to change the hit count.

## The workflow — do not skip steps

1. **`search`** with the words the user used. Read the ranked section paths.
2. **`show DOC#ANCHOR`** on the best hit. That prints only that section, plus
   the file and line range it came from.
3. **Only then**, if you need more, `Read` the Markdown file at the line offset
   `show` printed, or re-run `show … --children` to include subsections.

**Never read a whole book.** `RSQL.md` is 2.1 MB and `RCOS.md` is 2.0 MB — they
will swamp the context and tell you less than one `show` does. Never `grep` the
PDF zip, and never re-derive a table of contents by scanning a file; `toc` and
the index already have it.

If `search` returns nothing useful, try: fewer and more distinctive words; then
`list --grep <topic>` to find the right book, then `search --doc <ID>`; then
`grep` for an exact identifier.

## Products and versions

Ask for what the user actually asked for:

```bash
… search "mirror failover" --product IRISForHealth --version 2026.2
```

Product names are matched loosely — `iris4h`, `iris for health`, `health
connect` and `IRISForHealth` all resolve to the same set.

**When the exact set is missing, the tool falls back and says so on a line
starting with `!`.** The order is: the requested version → the highest older
version of that product → the closest newer one → the product's fallback chain
(IRIS for Health → IRIS → HealthShare → Ensemble). Fallback is a feature, but it
is not free: **whenever you see a `!` line, tell the user which set actually
answered them**, because behaviour does change between versions and products.

Run `resolve` when you are unsure what is installed.

## Citing an answer

Give the book, the section and the URL — all three are in `show`'s header:

> `EHL72 § 6 Defining Routing Rule Sets for HL7` —
> https://docs.intersystems.com/irisforhealth20262/csp/docbook/DocBook.UI.Page.cls?KEY=EHL72

Quote the documentation's own words for anything normative (a keyword's meaning,
a limit, a required setting). Do not paraphrase syntax.

If the corpus does not cover something, say so plainly rather than filling the
gap from memory — a handful of books (release notes, some HealthShare
references) are not in every PDF set, and `search` will simply return nothing.

## Adding a product or a version

Drop the PDF archive at `<Product>/<Version>/PDF/pdfs.zip` under the corpus root,
then:

```bash
python3 <skill directory>/scripts/isc_docs.py build --product IRIS --version 2025.1
```

Conversion is parallel, idempotent and content-hashed: a rebuild only touches
documents whose PDF changed. The PDF archives are not kept in git, so `build`
needs one put back in place first — it says so if it is missing. Searching and
reading never need them. See `references/adding-a-version.md`.

The corpus root is found in this order: `$ISC_DOCS_ROOT` →
`~/.config/isc-docs/config.json` (`{"root": "…"}`) → **the install this skill
lives in** (so a plugin install carries its own corpus) →
`~/dev/InterSystemsDocumentation`.

The full-text index is not distributed — it is large, binary and derived — so
**the first search after an install builds it**, which takes about a second and
prints a one-line notice. Nothing else is needed to make a fresh install work.
`isc_docs.py index` rebuilds it on demand; unlike `build` it needs no PDFs and
no third-party package.

## Reference files — load on demand

- `references/corpus-layout.md` — directory contract, front-matter fields, and
  the `sections.jsonl` / SQLite schemas. Read before scripting against the index.
- `references/conversion-notes.md` — what each PDF construct becomes in Markdown
  and the known limits. **Read this before concluding the corpus is wrong about
  something**; screenshots are omitted and diagrams are flattened to their
  labels, both on purpose.
- `references/adding-a-version.md` — the build and refresh runbook.

## Boundary with `iris-interop-skills`

That plugin owns *how to build* interoperability components — conventions, TDD,
the IRIS MCP. This skill owns *what the documentation says*. When building a
production, follow the plugin; use this skill to look up the reference text it
cites (adapter settings, HL7 schema semantics, class parameters) and quote it.
