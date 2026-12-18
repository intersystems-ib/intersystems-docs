# intersystems-docs

The official InterSystems manuals as indexed Markdown, plus a Claude Code skill
that searches them and answers with a citation and a `docs.intersystems.com`
URL.

`docs.intersystems.com` renders client-side, so fetching a page returns an empty
shell. The PDFs are authoritative but opaque to text tooling. This plugin
converts the PDFs once, so every section of every manual takes milliseconds to
reach, for Claude or from a shell.

It works on install: two documentation sets ship inside the skill.

| Included set | Documents | Pages | Sections |
| --- | ---: | ---: | ---: |
| IRIS for Health 2026.3 | 227 | 13,520 | 12,886 |
| Components: IAM 3.14 and 3.10 guides, Kubernetes Operator, VS Code, Studio, drivers, Reports, Adaptive Analytics, AI Hub | 11 | 584 | 608 |

Any other release (IRIS, an older IRIS for Health, a preview) is one command
away: `isc_docs.py fetch` downloads its PDF archive from docs.intersystems.com
and converts it in about 40 seconds. Downloaded sets live outside the plugin, so
they survive plugin updates. A project can pin the release it runs on, and the
skill then answers from that release, downloading it on first use.

For **InterSystems API Manager (IAM)**, which is Kong Gateway Enterprise,
`isc_docs.py fetch --product kong` downloads Kong's own documentation from
developer.konghq.com: the Gateway, its plugins, how-to guides, AI Gateway,
decK and the Admin API, as Markdown that Kong publishes for tools like this one.
InterSystems documents only installing and upgrading IAM; that guide is in the
Components set.

---

# Install

## As a plugin (recommended)

This repository is itself a Claude Code marketplace. In Claude Code:

```
/plugin marketplace add intersystems-ib/intersystems-docs
/plugin install intersystems-docs@intersystems-docs
```

To update, refresh the marketplace, update the plugin, then restart Claude Code:

```bash
claude plugin marketplace update intersystems-docs
claude plugin update intersystems-docs@intersystems-docs
```

Requirements: Python 3.9+ and SQLite with FTS5 (standard on macOS, Windows and
most Linux builds). Tested on macOS, Linux and Windows on every push. On Windows
run the scripts with `python` or `py -3`: the python.org installer provides no
`python3`. Searching and reading use the standard library only. `fetch` and
`build` also need `PyMuPDF` (`pip install pymupdf`).

**The first search builds the search index.** It takes about a second and prints
a one-line notice. The index is derived from the Markdown and is about ten times
larger, so it is not shipped.

## As a clone (to work on the converter)

```bash
git clone https://github.com/intersystems-ib/intersystems-docs.git
ln -s "$PWD/intersystems-docs/skills/intersystems-docs" ~/.claude/skills/intersystems-docs
```

Restart Claude Code, then check it:

```bash
python3 ~/.claude/skills/intersystems-docs/scripts/isc_docs.py doctor
```

Do **not** use both installs at once, or you get the same skill twice.

---

# Where everything is once installed

Two folders, searched together. The plugin, with the set it ships:

```
~/.claude/plugins/cache/intersystems-docs/intersystems-docs/<plugin version>/
└── skills/intersystems-docs/
    ├── SKILL.md                     what Claude reads
    ├── scripts/isc_docs.py          the one command: search, show, fetch, pin…
    ├── references/                  layout, conversion notes, the build runbook
    └── docs/                        the shipped manuals
        ├── corpus.json              product registry: aliases, fallbacks, URLs
        └── IRISForHealth/2026.3/
            ├── md/<DOCID>.md        one Markdown file per manual (GOBJ.md, RSQL.md…)
            └── index/               catalog, section index, SQLite full-text index
        └── Components/current/      the same shape: the components manuals
```

And the download folder, where `fetch` puts every other release:

```
~/.local/share/isc-docs/             ($XDG_DATA_HOME/isc-docs; %LOCALAPPDATA%\isc-docs on Windows)
├── IRISForHealth/2025.1/
│   ├── set.json                     where it came from; "preview": true for a pre-release
│   ├── md/  index/                  as above
│   └── PDF/pdfs.zip                 the source archive
└── Kong/3.16/
    ├── md/  index/                  one Markdown file per developer.konghq.com page
    └── source/pages.zip             the pages as Kong publishes them
```

**A plugin update replaces the first folder and never touches the second**, so
downloaded releases stay. This holds for a user install and a project install
alike: Claude Code keeps every plugin under `~/.claude/plugins/cache/`, and
nothing is written into your project except `.isc-docs.json` if you pin a
release.

`isc_docs.py doctor` prints both folders and where each set is. Point
`ISC_DOCS_ROOT`, or `~/.config/isc-docs/config.json` with `{"root": "…"}`, at
another folder to download there instead, for example a clone's own
`skills/intersystems-docs/docs/`. With no version asked for, the default is the
newest set that is not marked as a preview.

---

# Using the skill

## Three ways to call it

**1. Automatically.** Ask a documentation question in plain language and the
skill triggers on its own:

> *"search the InterSystems docs for how to restart a production"*
> *"what do the docs say about mirroring?"*
> *"¿qué dice la documentación sobre DTL?"*

**2. By name.** `/intersystems-docs:intersystems-docs`, optionally with an
argument: `/intersystems-docs:intersystems-docs restart a production`. With a
clone install it is `/intersystems-docs`.

**3. From a shell**, with no Claude involved:

```bash
S=~/.claude/skills/intersystems-docs/scripts/isc_docs.py   # or the plugin path above

python3 $S search "HL7 routing rule set"     # ranked sections across every book
python3 $S show EHL72#EHL72_ruleset          # print exactly that section
python3 $S toc GSQL --depth 2                # the shape of one book
python3 $S list --grep fhir                  # which books cover a subject
python3 $S grep "SetlTrn"                    # exact-string sweep
python3 $S doctor                            # check the install
```

## How it works

`search` returns ranked sections, each with a `DOC#ANCHOR` reference, the file
and line range, and a snippet. `show` takes that reference and prints one
section, never a whole book (`RSQL.md` alone is 2.2 MB). This search-then-show
loop keeps a documentation lookup cheap in context.

Documents are named by their InterSystems document id (`GOBJ.md`, `RSQL.md`,
`EHL72.md`), which is also the `KEY=` parameter on `docs.intersystems.com` and
the target of every cross-document link.

## Command reference

| Command | Use it for |
| --- | --- |
| `search "<words>"` | The default move. BM25-ranked sections across every book. |
| `show DOC#ANCHOR` | Print one section. Add `--children` for its subsections. |
| `toc DOC --depth 2` | The shape of one book. |
| `list --grep <text>` | Which books exist on a subject. |
| `resolve --product IRIS --version 2024.1` | Which set answers a request. |
| `grep "<regex>"` | Exact-string sweep (a method name, an error code). |
| `fetch [--product P] [--version V]` | Download a release's PDFs from docs.intersystems.com, convert and index them. |
| `pin [--version V]` | Record the release this project uses, and fetch it if missing. `pin --product kong --version 3.14` records its IAM release. |
| `build` | Convert PDFs already on disk and rebuild the index. |
| `index` | Rebuild the search index from the Markdown. No PDFs, no PyMuPDF. |
| `doctor [--deep]` | Check the install; `--deep` re-verifies conversion fidelity. |

Add `--json` to any read command for structured output, `--product` /
`--version` to target a specific set, `-n` to change the hit count.

## A project's release

Tell Claude which release a project runs on (*"this customer is on IRIS for
Health 2025.1"*), or run it yourself in the project:

```bash
python3 $S pin --version 2025.1                  # writes .isc-docs.json, fetches if missing
python3 $S pin                                   # show the pin
python3 $S pin --clear                           # back to the newest release
```

`.isc-docs.json` sits at the git root; commit it and everyone on the project gets
answers from the same release. Every command then defaults to it, and an
explicit `--version` still wins. The alternative is an environment variable in
the project's `.claude/settings.json`:

```json
{ "env": { "ISC_DOCS_VERSION": "2025.1", "ISC_DOCS_PRODUCT": "IRISForHealth" } }
```

It takes precedence over `.isc-docs.json` and applies from the next Claude Code
start. When a pinned release is not downloaded yet, every command says so on a
`!` line with the `fetch` command to run, and the skill runs it.

## IAM, Kong and the other components

Two products sit beside the IRIS releases and answer only when named:

```bash
python3 $S search "rate limiting by consumer" --product kong    # alias: iam
python3 $S show plugins.rate-limiting-advanced.reference --product kong
python3 $S search "upgrade IAM" --product components             # IAM install, IKO, VS Code…
```

- **`kong`** is Kong's documentation of Kong Gateway Enterprise, which
  InterSystems ships as IAM: about 2,000 pages, each one document named after
  its URL (`gateway.entities.route`, `plugins.openid-connect.reference`), and
  the Admin API with a section per endpoint. Pages for Konnect (Kong's SaaS),
  Kubernetes, Mesh and Insomnia are left out. The first use downloads it:
  about four minutes, 40 MB of Markdown plus a 100 MB search index, no PyMuPDF
  needed. `fetch --product kong --force` refreshes it.
- **`components`** is InterSystems' separately published manuals: the IAM
  install and upgrade guides, the Kubernetes Operator, VS Code, Studio, the
  client drivers, InterSystems Reports, Adaptive Analytics and the AI Hub. It
  ships with the plugin; `fetch --product components --force` refreshes it. Its
  archive also holds superseded copies (IAM 0.34, 2025.2 copies of IRIS
  manuals); only the books its own index page lists are converted.

Kong documents only its newest Gateway release and marks later changes inline
(`v3.14+`). IAM's version is the Kong Gateway version it is built on, so a
project records its IAM release with `pin --product kong --version 3.14`, which
adds `"versions": {"Kong": "3.14"}` to `.isc-docs.json`. Every Kong answer then
names that release, and the skill checks the version marks against it.

## Products and versions

Product names match loosely: `iris4h`, `iris for health`, `health connect` and
`IRISForHealth` all resolve to the same set. When a requested product or version
is absent, the tools answer from the nearest available one and announce it on
lines starting with `!`, together with the `fetch` command that would get the
release asked for:

```
! product 'IRIS' is not in this corpus
! IRIS 2024.1 not available — using IRISForHealth 2026.3
! IRIS 2024.1 is not downloaded — get it with: isc_docs.py fetch --product IRIS --version 2024.1
```

When a release was asked for by name or pinned, the skill runs that `fetch`
itself and answers from the release asked for.

The order is: the requested version → the highest older version of that product
→ the closest newer one → the product's fallback chain (IRIS for Health → IRIS →
HealthShare → Ensemble). Aliases and chains live in `docs/corpus.json`.

Fallback also works one book at a time. When the chosen set lacks a book that an
older version of the same product has (a preview release often ships without
some manuals), `search`, `show`, `toc`, `list` and `grep` use the book from the
newest older version that has it, never from a newer one, and label it. `search`
marks each borrowed hit with its version; `show` and `toc` name the book:

```
! some books are not in IRISForHealth 2027.1 (preview) — hits marked [2026.3] come from that older set
 4. HXFHIROVW#HXFHIROVW_server_arch_interactions [2026.3]   3 FHIR Server: An Introduction > …

! HXFHIRSTD is not in IRISForHealth 2027.1 (preview) — using IRISForHealth 2026.3
```

`resolve` lists the backfilled books; `--no-backfill` keeps a command to the
chosen set alone.

---

# Adding a release

```bash
python3 $S fetch                                  # latest IRIS for Health
python3 $S fetch --version 2026.1                 # a specific release
python3 $S fetch --product IRIS --version 2025.1  # another product
python3 $S fetch --version 2027.1 --preview       # a pre-release: never the default
```

`fetch` downloads
`https://docs.intersystems.com/<product><version>/csp/docbook/pdfs.zip` (about
70 MB; `latest` is the current release), reads the release number from the
PDFs' own metadata, stores the archive at
`~/.local/share/isc-docs/<Product>/<Version>/PDF/pdfs.zip`, then converts and
indexes it. A set already there is not downloaded again. Not every version has
an archive (2025.2 has none), and `fetch` says so. `fetch` needs PyMuPDF and
checks for it first; without it, prefix the command with
`uv run --with pymupdf`.

For an archive you already have (from an instance's
`<install-dir>/csp/docbook/pdfs/`, say), put it at
`~/.local/share/isc-docs/<Product>/<Version>/PDF/pdfs.zip` and run
`build --product <Product> --version <Version>` (`--preview` for a
pre-release). Builds are incremental,
content-hashed and deterministic: an unchanged PDF is never reconverted and its
Markdown is never rewritten. `--force` reconverts anyway (after changing the
converter); `--only GSQL,RCOS` limits a build to some books.

A new product needs an entry in `docs/corpus.json`. Its `urlkey` plus the version
without its dot form both the download URL and the citation URL:

```json
"IRIS": {
  "urlkey": "iris",
  "aliases": ["iris", "intersystems iris"],
  "fallback_products": ["IRISForHealth"]
}
```

Then verify the conversion:

```bash
python3 skills/intersystems-docs/scripts/qa_check.py --deep --version 2026.3
```

`qa_check` checks each document: every PDF bookmark has a matching heading, no
running header, footer or table-of-contents leader survived, code fences
balance, front matter is complete, every cross-document link resolves or is
provably stale upstream, and the Markdown keeps at least 95% of the characters
on the PDF's body pages. The included set passes every check. Treat any reported
problem as a conversion bug.

Full runbook: `skills/intersystems-docs/references/adding-a-version.md`.

## Changing the shipped set (maintainers)

The repository tracks two sets, `IRISForHealth/2026.3` and `Components/current`;
everything else under `docs/` is ignored by git. To refresh the components set,
run `fetch --product components --force` with `ISC_DOCS_ROOT` pointing at the
clone's `skills/intersystems-docs/docs` and commit the result. To ship a newer
IRIS for Health release, `fetch` it, run `qa_check --deep`, change the
version in the two re-include lines of `.gitignore`, `git rm -r --cached` the
old set, `git add` the new one, and update the figures in this README, in
`references/conversion-notes.md` and in `.claude-plugin/*.json`.

---

# What is and is not in git

| Excluded | Why | Consequence |
| --- | --- | --- |
| `*.zip`, `*.pdf` | ~70 MB per release, and nothing needs them except a rebuild | `fetch` downloads them again when needed |
| `**/index/docs.sqlite` | 50 MB binary, fully derived | Built on first search, in about a second |
| Every set except `IRISForHealth/2026.3` and `Components/current` | Keeps the plugin at ~30 MB | Sets you fetch work normally; track one on purpose with `git add -f` |

`.gitattributes` routes `*.zip` and `*.pdf` through git-lfs, should an archive
ever be versioned deliberately.

# How the conversion works

The manuals are RenderX XEP output from InterSystems' DocBook source, which makes
them unusually structured. The converter uses that structure instead of guessing
from layout:

- **headings come from the PDF bookmark tree**, never from on-page text. Page
  text is sometimes kerned into `1 SDA:The Intermediary Format`, and font size
  does not track heading level;
- **named destinations become `<a id>` anchors**, so cross-document references
  turn into working relative links: `[SELECT](RSQL.md#RSQL_select)`;
- fonts map onto structure: Courier 8 is a code block, Courier 9.5 is inline
  code, Times-Italic is emphasis, bold `Note:` becomes a GitHub alert;
- paragraphs, code blocks and tables that straddle a page break are stitched back
  together; page furniture is stripped; end-of-line hyphenation is undone without
  breaking genuine compounds like `built-in`.

Screenshots are omitted by default (`build --images` extracts them) and vector
diagrams are flattened to their labels. Full mapping and known limits:
`skills/intersystems-docs/references/conversion-notes.md`.

# Repository layout

```
├── .claude-plugin/              marketplace.json + plugin.json
├── .github/workflows/test.yml   smoke test on Linux, macOS and Windows, every push
├── tests/smoke_test.py          the same test, locally: python tests/smoke_test.py
└── skills/intersystems-docs/    the plugin's only skill: everything lives here
    ├── SKILL.md
    ├── scripts/{isc_docs,pdf2md,kong2md,build_index,qa_check,common}.py
    ├── references/
    │   ├── corpus-layout.md     directory contract, front matter, index schemas
    │   ├── conversion-notes.md  what each PDF construct becomes, and the limits
    │   └── adding-a-version.md  the fetch and build runbook
    └── docs/
        ├── corpus.json
        ├── IRISForHealth/2026.3/{md,index}
        └── Components/current/{md,index}
```

# Licence and distribution

The manuals under `docs/*/*/md/` are **InterSystems Corporation's copyrighted
documentation**, which InterSystems publishes on docs.intersystems.com. They are
included here only converted to Markdown, so they can be searched, and every
section links back to its page on docs.intersystems.com. For anything
authoritative, docs.intersystems.com remains the source.

The tooling under `scripts/` contains no documentation content: it builds a
corpus from the PDF archives InterSystems publishes, and from the Markdown
pages Kong publishes on developer.konghq.com. Kong's documentation is MIT
licensed (github.com/Kong/developer.konghq.com); it is never shipped here, only
downloaded to your machine by `fetch --product kong`.
