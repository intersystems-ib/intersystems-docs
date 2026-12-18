# Adding or refreshing a product version

## The short way: `fetch`

docs.intersystems.com publishes every release's manuals as one archive,
`https://docs.intersystems.com/<urlkey><version without dot>/csp/docbook/pdfs.zip`,
with `latest` in place of the version for the current release. `fetch` downloads
it, reads the release from the PDFs' metadata (`Release: Version 2026.3`), puts
it in the download folder and runs `build`:

```bash
python3 scripts/isc_docs.py fetch                                  # latest IRIS for Health
python3 scripts/isc_docs.py fetch --version 2026.1
python3 scripts/isc_docs.py fetch --product IRIS --version 2025.1
python3 scripts/isc_docs.py fetch --no-build                       # download only
python3 scripts/isc_docs.py pin --version 2025.1                   # pin a project, fetch if missing
```

The download folder is `~/.local/share/isc-docs/` (`$XDG_DATA_HOME/isc-docs`;
`%LOCALAPPDATA%\isc-docs` on Windows), outside the plugin, so a plugin update
keeps every set fetched there. `$ISC_DOCS_ROOT`, or `"root"` in
`~/.config/isc-docs/config.json`, moves it. The skill's own `docs/` folder, with
the set the plugin ships, is always searched as well; when both hold a set, the
download folder's copy wins. `doctor` prints both folders and where each set is.

About 70 MB and 40 seconds. Not every version has an archive (2025.2 returns
404); `fetch` says so. Then go to step 4. The manual route below is for an
archive you already have.

## 1. Get the PDF set

From a running instance the manuals are also under
`<install-dir>/csp/docbook/pdfs/`. Any zip works: the converter walks the
archive for `*.pdf` at any depth, and loose `*.pdf` files are picked up too.

## 2. Drop it in place

```
~/.local/share/isc-docs/<Product>/<Version>/PDF/pdfs.zip
```

(or under `<skill>/docs/` in a clone, to work on the set the plugin ships).

The archives are **not kept in git** (~66 MB each); `fetch` gets one back
whenever a rebuild needs it. `git add -f` would store one as a git-lfs object if
you ever want it versioned.

Use the directory names already in `corpus.json` (`IRISForHealth`, `IRIS`,
`HealthShare`, `Ensemble`, `Cache`) so aliases and the fallback chain keep
working. A new product needs an entry in `corpus.json`:

```json
"IRIS": {
  "urlkey": "iris",
  "aliases": ["iris", "intersystems iris"],
  "fallback_products": ["IRISForHealth"]
}
```

`urlkey` + the version without its dot build the `docs.intersystems.com` URL —
`iris` + `20251` → `https://docs.intersystems.com/iris20251/…?KEY=GOBJ`. Check
one URL in a browser after the first build.

## 3. Build

```bash
python3 scripts/isc_docs.py build --product IRIS --version 2025.1
```

That converts every PDF and rebuilds the index. Roughly 40 seconds for a
226-document set on 8 cores; conversion is the slow half, indexing takes a
second.

Useful flags (they pass through to `pdf2md.py`):

| Flag | Effect |
| --- | --- |
| `--jobs N` | worker processes; defaults to CPUs − 2 |
| `--force` | reconvert even when the PDF is unchanged |
| `--only GSQL,RCOS` | just these documents — the fast loop when tuning |
| `--images` | extract screenshots into `md/assets/<DOCID>/` |
| `--dry-run` | convert and report, write nothing |

Rebuilds are incremental and content-hashed: re-running with no new PDFs
reports `0 converted, 226 unchanged` in a fraction of a second. Output is
deterministic, so an unchanged document is never rewritten and never shows up in
`git diff`.

## 4. Verify

```bash
python3 scripts/isc_docs.py doctor          # install + index health
python3 scripts/qa_check.py --deep          # conversion fidelity
python3 scripts/isc_docs.py search "mirroring" --product IRIS --version 2025.1
```

`doctor` flags a version whose Markdown file count and index disagree. Treat any
`qa_check` problem as a conversion bug — the checks are tuned to be quiet when
the corpus is right.

## 5. Refreshing an existing version

Run `fetch --version <version>` again, or replace `PDF/pdfs.zip` and re-run
`build`. Only documents whose PDF bytes
changed are reconverted, and the index is rebuilt from whatever Markdown is on
disk. If you change the converter itself, pass `--force`, because the PDFs are
unchanged and nothing else would trigger a rebuild.

## 6. Kong and the components set

Neither follows the release-by-release model:

```bash
isc_docs.py fetch --product kong              # developer.konghq.com, newest Gateway release
isc_docs.py fetch --product kong --force      # refresh: Kong publishes every few months
isc_docs.py fetch --product components --force
isc_docs.py build --product kong              # reconvert source/pages.zip, offline
```

`fetch --product kong` needs no PyMuPDF. `--only gateway/entities,plugins/acl`
limits it to pages under those URL paths. A new Gateway release lands in its
own folder (`Kong/3.17`) and becomes the answer; delete the older folder when
you like. Which pages are taken is set in `corpus.json` (`kong_sections`,
`kong_exclude`, `kong_api`); see `corpus-layout.md`.

## Troubleshooting

| Symptom | Cause |
| --- | --- |
| `No InterSystems documentation found in …` | Neither the download folder nor the skill's `docs/` folder holds a set — run `fetch`, or point `ISC_DOCS_ROOT` at an existing corpus. |
| `No search index for …` | The Markdown exists but the index does not — run `build`. |
| `fetch converts the PDFs, which needs PyMuPDF` / `pdf2md requires PyMuPDF` | `pip install pymupdf`, or run the same command as `uv run --with pymupdf python3 …`. Only `fetch` and `build` need it; search and read are standard library. `fetch` checks before downloading. |
| A document reports fewer headings than bookmarks | A layout the converter has not seen. `qa_check.py --doc <ID>` names it; the font and geometry constants live at the top of `pdf2md.py`. |
| `Kong is not downloaded — get it with: isc_docs.py fetch --product Kong` | Kong's documentation is fetched on first use, not shipped. Run the command. |
| `N of M pages failed; try again later` | developer.konghq.com refused or timed out on more than a tenth of the pages. Nothing was replaced; run it again later. |
