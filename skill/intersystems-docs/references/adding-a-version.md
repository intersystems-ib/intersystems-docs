# Adding or refreshing a product version

## 1. Get the PDF set

InterSystems ships the full documentation as a PDF archive per product and
version. From a running instance the manuals are also under
`<install-dir>/csp/docbook/pdfs/`. Any zip works: the converter walks the
archive for `*.pdf` at any depth, and loose `*.pdf` files are picked up too.

## 2. Drop it in place

```
<corpus root>/<Product>/<Version>/PDF/pdfs.zip
```

The archives are **not kept in git** (~66 MB each), so this step is manual on
every clone that needs to rebuild. Keep them somewhere durable — a shared drive
or the InterSystems download you started from. `git add -f` would store one as a
git-lfs object if you ever want it versioned.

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

Replace `PDF/pdfs.zip` and re-run `build`. Only documents whose PDF bytes
changed are reconverted, and the index is rebuilt from whatever Markdown is on
disk. If you change the converter itself, pass `--force`, because the PDFs are
unchanged and nothing else would trigger a rebuild.

## Troubleshooting

| Symptom | Cause |
| --- | --- |
| `No InterSystems documentation corpus found` | Set `ISC_DOCS_ROOT`, or write `{"root": "…"}` to `~/.config/isc-docs/config.json`. |
| `No search index for …` | The Markdown exists but the index does not — run `build`. |
| `pdf2md requires PyMuPDF` | `pip install pymupdf`. Only `build` needs it; search and read are standard library. |
| A document reports fewer headings than bookmarks | A layout the converter has not seen. `qa_check.py --doc <ID>` names it; the font and geometry constants live at the top of `pdf2md.py`. |
