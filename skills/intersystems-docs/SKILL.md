---
name: intersystems-docs
description: Search and read the official InterSystems product documentation from a local, indexed Markdown corpus built from the PDF manuals — IRIS for Health and Health Connect ship with it; IRIS, HealthShare, Ensemble and Cache only when those sets are installed. Use this instead of fetching docs.intersystems.com, which renders client-side and returns almost nothing to a fetch. Use whenever a question needs an authoritative answer about ObjectScript, InterSystems SQL, class definitions, interoperability and productions, HL7, FHIR, DICOM, security, mirroring, system administration, the Management Portal, configuration parameters, error codes, or any InterSystems API, and whenever the user names a documentation book by its KEY (RSQL, RCOS, GOBJ, GSQL, EHL72, GSA, ROBJ, RACS). Also covers InterSystems API Manager (IAM) — Kong Gateway Enterprise: its install and upgrade guide, and Kong's own documentation of routes, services, plugins, the Admin API and decK — and the separately published components (Kubernetes Operator, VS Code, Studio, drivers, Reports, Adaptive Analytics). Trigger phrases include "InterSystems docs", "IRIS documentation", "what do the docs say", "ObjectScript reference", "SQL reference", "which book covers", "cite the documentation", "documentacion de IRIS", "buscar en la documentacion", "IAM", "API Manager", "Kong", "Kong plugin", "IKO".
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

On Windows, where the python.org installer provides no `python3`, use `python`
or `py -3` instead; the scripts behave the same.

Typically that is one of:

```bash
# installed as a plugin
python3 ~/.claude/plugins/cache/intersystems-docs/intersystems-docs/*/skills/intersystems-docs/scripts/isc_docs.py …
# installed as a user skill (symlinked clone)
python3 ~/.claude/skills/intersystems-docs/scripts/isc_docs.py …
```

The script finds the manuals with no arguments. It searches two folders
together: the set the plugin ships, in this skill's own `docs/` folder, and every
set downloaded with `fetch`, in `~/.local/share/isc-docs/`, which plugin updates
leave alone. `resolve` and `doctor` print both.

| Command | Use it for |
| --- | --- |
| `search "<words>"` | The default move. BM25-ranked sections across every book. |
| `show DOC#ANCHOR` | Print exactly one section — the output of `search` hands you the ref. |
| `toc DOC --depth 2` | The shape of one book before choosing a section. |
| `list --grep fhir` | Which books exist on a subject. |
| `resolve --product IRIS --version 2024.1` | Which corpus actually answers a request. |
| `grep "<regex>"` | Exact-string sweep when full-text search is too fuzzy (a method name, an error code). |
| `fetch [--version 2026.3]` | Download a PDF set from docs.intersystems.com (the project's pinned release, else the latest), convert and index it. |
| `pin --version 2025.1` | Record the release this project uses, and fetch it if it is missing. `pin` alone shows it; `pin --clear` removes it. `pin --product kong --version 3.14` records the IAM release next to it. |
| `build` | Convert PDFs already on disk and rebuild the index. |
| `doctor [--deep]` | Check the install; `--deep` re-verifies conversion fidelity. |

Add `--json` to any read command for structured output, `--product` /
`--version` to target a specific set, `-n` to change the hit count. `show` stops
at 40 KB and says so on the last line; if a section really is that long, `Read`
the file at the line range it printed rather than raising `--max-bytes`.

## The workflow — do not skip steps

1. **`search`, in English**, with the user's own terms. Read the ranked section
   paths.
2. **`show DOC#ANCHOR`** on the best hit. That prints only that section, plus
   the file and line range it came from.
3. **Only then**, if you need more, `Read` the Markdown file at the line offset
   `show` printed, or re-run `show … --children` to include subsections.

**The corpus is English — translate the query, not the answer.** The manuals
contain no Spanish text, so a Spanish query matches nothing real, and because
search falls back to partial matches it then returns something *plausible and
wrong*: `search "regla de enrutamiento"` answers with a DocDB section on JSON,
matched on `de` inside `De-Normalized`. Translate the domain terms first —
*transformación* → `transformation`, *regla de enrutamiento* → `routing rule`,
*cola de mensajes* → `message queue`, *mensajería* → `messaging` — then reply to
the user in the language they asked in, quoting the documentation verbatim in
English.

**`! no section contains every term` means the query failed.** Search prints
that line when nothing matched every word and it has dropped back to OR-matching;
the hits under it are often unrelated to the question. Do not `show` or cite
them — re-query first (translate, drop noise words, or use a distinctive
identifier). This `!` is a different signal from the product and version `!`
lines below, which say *which set* answered.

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
is not free: **whenever you see one of those `!` lines, tell the user which set
actually answered them**, because behaviour does change between versions and
products. (A `!` about partial matches is the other signal entirely — see the
workflow above.)

**A single book missing from the chosen set is taken from an older version.** A
new release — a preview especially — can ship without some books (the 2027.1
preview has no FHIR Server manuals). `search`, `show`, `toc`, `list` and `grep`
then use that book from the newest older version of the same product that has
it, never from a newer one. Search marks such hits `[2026.3]`, `list` marks the
books `[from 2026.3]`, and `show`/`toc` print
`! HXFHIRSTD is not in IRISForHealth 2027.1 — using IRISForHealth 2026.3`.
Tell the user when an answer came from the older release. `resolve` lists which
books are backfilled; `--no-backfill` restricts a command to the chosen set.

Run `resolve` when you are unsure what is installed.

**With no version asked for, the default is the project's pinned release, else
the newest release that is not a preview.** A preview set (`resolve` labels it
`(preview)`) answers only when asked for by version or pinned; say so when it
does.

## IAM, Kong and the other components

Two products sit beside the IRIS releases. **They answer only when named with
`--product`**; a search without it never reaches them.

| Question about | Product | What is in it |
| --- | --- | --- |
| Using IAM: routes, services, consumers, plugins, rate limiting, authentication, the Admin API, decK, Kong Manager | `--product kong` (alias `iam`) | Kong's own documentation of Kong Gateway Enterprise, which InterSystems ships as IAM. Downloaded on first use. |
| Installing, upgrading or licensing IAM; the Kubernetes Operator (IKO); VS Code; Studio; client drivers; InterSystems Reports; Adaptive Analytics | `--product components` | InterSystems' components manuals: `CIAM3.14` and `CIAM3.10` (the IAM guides), `AIKO*`, `GVSCO`, `GSTUDIO`, `GDRIVE`, `GISR`, `AADAN_comp`, `BAIHUB`. Ships with the plugin. |

```bash
… search "rate limiting by consumer" --product kong
… search "upgrade IAM postgres" --product components
```

**Kong's site documents only the newest Gateway release** (the set is named
after it, e.g. `Kong 3.16`) and marks later changes inline: `> v3.14+ By
default, Routes only accept requests over HTTPS`. IAM's version is the Kong
Gateway version it is built on (IAM 3.14 is Kong Gateway 3.14). **Before quoting
Kong text, check its `vX.Y+` marks and a plugin's `Kong Gateway X.Y+` line
against the IAM release the user runs**, and say when something is newer than
it. When a project records its IAM release (`pin --product kong --version 3.14`
writes `"versions": {"Kong": "3.14"}` into `.isc-docs.json`), every Kong command
prints a `!` line naming it; when the user mentions their IAM release, pin it.

Kong page ids are their URL paths with dots: `gateway.entities.route`,
`plugins.rate-limiting-advanced`, `plugins.openid-connect.reference` (the
configuration parameters). The Admin API is one document,
`api.gateway.admin-ee.<release>`, with a section per endpoint (`POST
/{workspace}/routes: Create a new Route in a workspace`) and per schema; search
it with `--doc`. `show` prints the page's URL on developer.konghq.com with the
section's anchor: cite that. Pages that run only on Konnect, Kong's SaaS, are
left out; text on a kept page about Konnect, KIC or Terraform does not apply to
IAM.

**When `--product kong` says `Kong is not downloaded — get it with: isc_docs.py
fetch --product Kong`, run that at once, without asking**, and tell the user: about four
minutes for some 2,000 pages, no PyMuPDF needed. Kong publishes new releases every few months; `fetch
--product kong --force` refreshes it, and `fetch --product components --force`
refreshes the components set.

## A project's release

A project states which release it uses in `.isc-docs.json` at its root, or with
`ISC_DOCS_VERSION` (and `ISC_DOCS_PRODUCT`) in its `.claude/settings.json`
`"env"`. Every command then defaults to that release; `resolve` prints
`pinned:` and what pinned it. An explicit `--version` still wins.

**When the user says which release a project runs on** ("this customer is on
2025.1", "use the 2024.1 docs here"), pin it from the project's folder:

```bash
python3 <skill directory>/scripts/isc_docs.py pin --version 2025.1 [--product IRIS]
```

That writes `.isc-docs.json` at the git root (suggest committing it, so the
whole team gets the same answers) and fetches the release if it is missing.

**When a `!` line says a set `is not downloaded — get it with: isc_docs.py
fetch …`, run that command at once, without asking**, when the release is
pinned or the user asked for that release by number. It takes about 40 seconds
and 70 MB. Tell the user it was downloaded, then repeat the lookup. Otherwise
(the version came up only in passing) answer from the nearest set, as the `!`
line says, and offer the download. If `fetch` stops because PyMuPDF is
missing, run the `uv run --with pymupdf …` command it prints when `uv` is on
the PATH; else ask the user to `pip install pymupdf`. A 404 means
docs.intersystems.com publishes no archive for that release: say so and use the
nearest set.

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

When the user asks for it, or as described above for a pinned or requested
release. It downloads ~70 MB and needs `PyMuPDF`:

```bash
python3 <skill directory>/scripts/isc_docs.py fetch                       # latest IRIS for Health
python3 <skill directory>/scripts/isc_docs.py fetch --version 2026.1
python3 <skill directory>/scripts/isc_docs.py fetch --product IRIS --version 2025.1
```

`fetch` downloads `pdfs.zip` from docs.intersystems.com, reads the release from
the PDFs' own metadata, stores it at
`~/.local/share/isc-docs/<Product>/<Version>/PDF/pdfs.zip` and builds it — about
40 seconds. It does nothing if the set is already there. `build` converts an
archive already in place. Add `--preview` to either for a pre-release set, so
it never becomes the default.
Conversion is idempotent and content-hashed: a rebuild only touches documents
whose PDF changed. See `references/adding-a-version.md`.

The download folder is `$ISC_DOCS_ROOT`, else `"root"` in
`~/.config/isc-docs/config.json`, else `~/.local/share/isc-docs/`; this skill's
own `docs/` folder is always searched after it. `--root` uses one folder alone.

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
