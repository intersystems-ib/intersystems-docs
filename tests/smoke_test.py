#!/usr/bin/env python3
"""
smoke_test.py — exercise the skill the way an installed plugin is used.

Runs isc_docs.py as a subprocess against the shipped set, with a throw-away
download folder and a throw-away project, on whatever OS this runs on:

    python tests/smoke_test.py              # everything, including one fetch
    python tests/smoke_test.py --no-fetch   # offline: skip the download

Output is decoded as UTF-8 without PYTHONIOENCODING, so a script that prints in
the console's code page (cp1252 on Windows) fails here, as it would for Claude.
"""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
SCRIPT = REPO / "skills" / "intersystems-docs" / "scripts" / "isc_docs.py"
SHIPPED = "2026.3"
FETCH_VERSION = "2025.1"
FETCH_BOOKS = "GSQL"          # convert one book of the archive: keeps CI fast
KONG_PAGES = "gateway/entities/route,gateway/entities/service,api/gateway/admin-ee"

failures: list[str] = []


def run(*args: str, cwd: Path, env: dict, ok: bool = True) -> str:
    proc = subprocess.run([sys.executable, str(SCRIPT), *args], cwd=cwd,
                          env=env, capture_output=True)
    out = proc.stdout.decode("utf-8") + proc.stderr.decode("utf-8")
    if ok and proc.returncode != 0:
        raise AssertionError(f"isc_docs.py {' '.join(args)} exited "
                             f"{proc.returncode}:\n{out}")
    return out


def as_json(*args: str, cwd: Path, env: dict) -> dict:
    proc = subprocess.run([sys.executable, str(SCRIPT), *args, "--json"],
                          cwd=cwd, env=env, capture_output=True, check=True)
    return json.loads(proc.stdout.decode("utf-8"))


def check(name: str, condition: bool, detail: str = "") -> None:
    print(("ok    " if condition else "FAIL  ") + name, flush=True)
    if not condition:
        failures.append(name)
        if detail:
            print("      " + detail.replace("\n", "\n      "), flush=True)


def main() -> int:
    fetch = "--no-fetch" not in sys.argv[1:]
    tmp = Path(tempfile.mkdtemp(prefix="isc-docs-smoke-"))
    data, project = tmp / "data", tmp / "project"
    (project / "sub").mkdir(parents=True)
    env = {k: v for k, v in os.environ.items()
           if not k.startswith("ISC_DOCS_") and k != "PYTHONIOENCODING"}
    env.update(XDG_DATA_HOME=str(data), LOCALAPPDATA=str(data))
    store = data / "isc-docs"
    try:
        # --- the shipped set, no downloads ---------------------------------
        res = as_json("resolve", cwd=tmp, env=env)
        check("shipped set is the default", res["version"] == SHIPPED, str(res))
        check("download folder is outside the plugin",
              Path(res["root"]) == store, res["root"])

        hits = as_json("search", "routing rule set", cwd=tmp, env=env)["hits"]
        check("search finds sections", len(hits) > 0)
        out = run("show", hits[0]["ref"], cwd=tmp, env=env)
        check("show prints a section with its URL",
              "url:  https://docs.intersystems.com/" in out, out[:400])
        out = run("show", "BGCL:827", cwd=tmp, env=env)
        check("text outside cp1252 prints", "$VIEW(address,\u22123,size)" in out,
              out[:400])
        out = run("grep", "SetlTrn|Ens.Director", "--max-count", "1",
                  cwd=tmp, env=env, ok=False)
        check("grep finds a regex alternation", "Ens.Director" in out, out[:300])
        bare = dict(env, PATH=os.pathsep.join(
            d for d in env.get("PATH", "").split(os.pathsep)
            if not (Path(d) / ("rg.exe" if os.name == "nt" else "rg")).exists()))
        out = run("grep", "SetlTrn|Ens.Director", "--max-count", "1",
                  cwd=tmp, env=bare, ok=False)
        check("grep works without ripgrep", "Ens.Director" in out, out[:300])

        # --- pinning --------------------------------------------------------
        subprocess.run(["git", "init", "-q", str(project)], check=True)
        sub = project / "sub"
        run("pin", "--version", SHIPPED, "--no-fetch", cwd=sub, env=env)
        check("pin writes .isc-docs.json at the git root",
              (project / ".isc-docs.json").is_file())
        res = as_json("resolve", cwd=sub, env=env)
        check("the pin applies from a subfolder",
              (res["pinned_by"] or "").endswith(".isc-docs.json"), str(res))
        res = as_json("resolve", "--version", "2001.1", cwd=sub, env=env)
        check("a missing release names the fetch command",
              res["missing"] == ["IRISForHealth", "2001.1"]
              and any("isc_docs.py fetch" in n for n in res["notes"]), str(res))
        res = as_json("resolve", cwd=sub,
                      env=dict(env, ISC_DOCS_VERSION="2001.1"))
        check("$ISC_DOCS_VERSION beats the file",
              res["pinned_by"] is None and res["missing"] is not None, str(res))

        # --- the components set ships; Kong is named, never a fallback ------
        hits = as_json("search", "IAM license", "--product", "components",
                       cwd=tmp, env=env)["hits"]
        check("the Components set ships and finds the IAM guide",
              bool(hits) and hits[0]["doc"].startswith("CIAM"), str(hits[:1]))
        if hits:
            out = run("show", hits[0]["ref"], "--product", "components",
                      cwd=tmp, env=env)
            check("a Components section cites docs.intersystems.com/components",
                  "/components/csp/docbook/" in out, out[:400])
        out = run("search", "routes", "--product", "iam", cwd=tmp, env=env,
                  ok=False)
        check("Kong not downloaded: says how, answers nothing else",
              "fetch --product Kong" in out and "IRISForHealth" not in out,
              out[:400])
        run("pin", "--product", "kong", "--version", "3.14", "--no-fetch",
            cwd=sub, env=env)
        pin = json.loads((project / ".isc-docs.json").read_text("utf-8"))
        check("pin records the IAM release beside the IRIS one",
              pin.get("versions") == {"Kong": "3.14"}
              and pin.get("version") == SHIPPED, str(pin))
        run("pin", "--product", "kong", "--version", "3.10", "--no-fetch",
            cwd=sub, env=env)
        run("pin", "--product", "kong", "--clear", cwd=sub, env=env)
        pin = json.loads((project / ".isc-docs.json").read_text("utf-8"))
        check("pin --clear --product kong keeps the IRIS pin",
              "versions" not in pin and pin.get("version") == SHIPPED, str(pin))
        run("pin", "--product", "kong", "--version", "3.14", "--no-fetch",
            cwd=sub, env=env)

        # --- a preview is never the default ---------------------------------
        preview = store / "IRISForHealth" / "2099.1"
        bundled = SCRIPT.parent.parent / "docs" / "IRISForHealth" / SHIPPED
        shutil.copytree(bundled / "index", preview / "index",
                        ignore=shutil.ignore_patterns("docs.sqlite*"))
        shutil.copytree(bundled / "md", preview / "md")
        (preview / "set.json").write_text('{"preview": true}\n',
                                          encoding="utf-8")
        res = as_json("resolve", cwd=tmp, env=env)
        check("a preview is not the default", res["version"] == SHIPPED,
              str(res))
        res = as_json("resolve", "--version", "2099.1", cwd=tmp, env=env)
        check("a preview answers when asked for",
              res["version"] == "2099.1" and res["preview"], str(res))
        shutil.rmtree(preview)

        # --- a real download, through pin -----------------------------------
        if fetch:
            out = run("pin", "--version", FETCH_VERSION, "--only", FETCH_BOOKS,
                      "--jobs", "2", cwd=sub, env=env)
            got = store / "IRISForHealth" / FETCH_VERSION
            check("pin downloads and builds a missing release",
                  (got / "index" / "catalog.json").is_file()
                  and (got / "set.json").is_file(), out[-800:])
            md = got / "md" / f"{FETCH_BOOKS}.md"
            check("Markdown has Unix line endings",
                  md.is_file() and b"\r\n" not in md.read_bytes())
            res = as_json("resolve", cwd=sub, env=env)
            check("the project now answers from the fetched release",
                  res["version"] == FETCH_VERSION and not res["missing"],
                  str(res))
            hits = as_json("search", "SELECT", "--doc", FETCH_BOOKS, cwd=sub,
                           env=env)["hits"]
            check("the fetched release is searchable",
                  bool(hits) and hits[0]["version"] == FETCH_VERSION)
            out = run("fetch", cwd=sub, env=env)
            check("fetch does not download a set twice", "already here" in out,
                  out[-300:])
            pin = json.loads((project / ".isc-docs.json").read_text("utf-8"))
            check("re-pinning the release keeps the IAM pin",
                  pin.get("versions") == {"Kong": "3.14"}, str(pin))

            # --- Kong: a few pages from developer.konghq.com ----------------
            out = run("fetch", "--product", "kong", "--only", KONG_PAGES,
                      cwd=sub, env=env)
            res = as_json("resolve", "--product", "iam", cwd=sub, env=env)
            check("fetch --product kong builds a Kong set",
                  res["product"] == "Kong" and Path(res["path"]).parent.parent
                  == store and (Path(res["path"]) / "index" /
                                "catalog.json").is_file(), out[-600:])
            check("the pinned IAM release is named on Kong answers",
                  any("3.14" in n for n in res["notes"]), str(res["notes"]))
            out = run("show", "gateway.entities.route#strip_path",
                      "--product", "kong", cwd=sub, env=env)
            check("a Kong section cites developer.konghq.com with its anchor",
                  "developer.konghq.com/gateway/entities/route/#strip_path"
                  in out, out[:400])
            md = (Path(res["path"]) / "md" /
                  "gateway.entities.route.md").read_text("utf-8")
            check("links between fetched Kong pages stay local",
                  "](gateway.entities.service.md" in md)
            hits = as_json("search", "create a new route in a workspace",
                           "--product", "kong", cwd=sub, env=env)["hits"]
            check("the Admin API has a section per endpoint",
                  any(h["section"].startswith("POST /{workspace}/routes")
                      for h in hits), str([h["section"] for h in hits]))
    finally:
        shutil.rmtree(tmp, ignore_errors=True)

    print(f"\n{'FAILED: ' + ', '.join(failures) if failures else 'all passed'}")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
