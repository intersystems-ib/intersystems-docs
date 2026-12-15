#!/usr/bin/env python3
"""
common.py — corpus discovery, product/version resolution and shared helpers.

Shared by pdf2md.py, build_index.py, isc_docs.py and qa_check.py.  Standard
library only: the search side of this toolchain must run without PyMuPDF.
"""

from __future__ import annotations

import json
import os
import re
from dataclasses import dataclass, field
from pathlib import Path

CONFIG_NAME = "corpus.json"
USER_CONFIG = Path.home() / ".config" / "isc-docs" / "config.json"

DEFAULT_CONFIG = {
    "default_product": "IRISForHealth",
    "url_template": "https://docs.intersystems.com/{urlkey}{vershort}/csp/docbook/DocBook.UI.Page.cls?KEY={id}",
    "products": {
        "IRISForHealth": {
            "urlkey": "irisforhealth",
            "aliases": ["iris4h", "iris for health", "irisforhealth",
                        "iris-for-health", "health connect", "healthconnect",
                        "hc", "i4h", "iris4health"],
            "fallback_products": ["IRIS", "HealthShare", "Ensemble"],
        },
        "IRIS": {
            "urlkey": "iris",
            "aliases": ["iris", "intersystems iris", "iris data platform",
                        "data platform"],
            "fallback_products": ["IRISForHealth"],
        },
        "HealthShare": {
            "urlkey": "healthshare",
            "aliases": ["healthshare", "health share", "hs", "unified care record",
                        "ucr"],
            "fallback_products": ["IRISForHealth", "IRIS"],
        },
        "Ensemble": {
            "urlkey": "ens",
            "aliases": ["ensemble", "cache ensemble"],
            "fallback_products": ["IRISForHealth", "IRIS"],
        },
        "Cache": {
            "urlkey": "cache",
            "aliases": ["cache", "caché", "intersystems cache"],
            "fallback_products": ["IRIS"],
        },
    },
}


# ---------------------------------------------------------------------------
# corpus root
# ---------------------------------------------------------------------------
def looks_like_corpus(path: Path) -> bool:
    if not path.is_dir():
        return False
    if (path / CONFIG_NAME).is_file():
        return True
    for product in path.iterdir():
        if not product.is_dir() or product.name.startswith("."):
            continue
        for version in product.iterdir():
            if version.is_dir() and ((version / "PDF").is_dir()
                                     or (version / "md").is_dir()):
                return True
    return False


SKILL_DIR = Path(__file__).resolve().parent.parent
BUNDLED_ROOT = SKILL_DIR / "docs"


def find_root(explicit: str | None = None) -> Path:
    """--root -> $ISC_DOCS_ROOT -> user config -> the skill's own docs/ folder.

    The default is <skill>/docs, next to SKILL.md and scripts/, so an installed
    plugin keeps the manuals where a user expects to find them.
    """
    candidates: list[Path] = []
    if explicit:
        candidates.append(Path(explicit).expanduser())
    env = os.environ.get("ISC_DOCS_ROOT")
    if env:
        candidates.append(Path(env).expanduser())
    if USER_CONFIG.is_file():
        try:
            data = json.loads(USER_CONFIG.read_text())
            if data.get("root"):
                candidates.append(Path(data["root"]).expanduser())
        except (OSError, ValueError):
            pass
    candidates.append(BUNDLED_ROOT)
    for candidate in candidates:
        if looks_like_corpus(candidate):
            return candidate
    raise SystemExit(
        f"No InterSystems documentation found at {BUNDLED_ROOT}.\n"
        "Download the latest set with:  isc_docs.py fetch\n"
        "or point ISC_DOCS_ROOT (or ~/.config/isc-docs/config.json "
        '{"root": "…"}) at an existing corpus.'
    )


def load_config(root: Path) -> dict:
    config = json.loads(json.dumps(DEFAULT_CONFIG))
    path = root / CONFIG_NAME
    if path.is_file():
        try:
            user = json.loads(path.read_text())
        except ValueError as exc:
            raise SystemExit(f"{path}: invalid JSON ({exc})")
        for key, value in user.items():
            if key == "products" and isinstance(value, dict):
                for name, spec in value.items():
                    config["products"].setdefault(name, {}).update(spec)
            else:
                config[key] = value
    return config


# ---------------------------------------------------------------------------
# products and versions
# ---------------------------------------------------------------------------
def version_key(version: str) -> tuple:
    parts = re.findall(r"\d+", version)
    return tuple(int(p) for p in parts) or (0,)


def version_short(version: str) -> str:
    return version.replace(".", "")


def available(root: Path) -> dict[str, list[str]]:
    """{product: [versions, newest first]} for everything present on disk."""
    out: dict[str, list[str]] = {}
    for product in sorted(root.iterdir()):
        if not product.is_dir() or product.name.startswith(".") or product.name in (
                "skill", "scripts", "tools", "node_modules"):
            continue
        versions = []
        for version in product.iterdir():
            if not version.is_dir() or version.name.startswith("."):
                continue
            if (version / "PDF").is_dir() or (version / "md").is_dir():
                versions.append(version.name)
        if versions:
            out[product.name] = sorted(versions, key=version_key, reverse=True)
    return out


def canonical_product(config: dict, name: str | None) -> str | None:
    if not name:
        return None
    want = name.strip().lower()
    for product, spec in config["products"].items():
        if product.lower() == want:
            return product
        if want in [a.lower() for a in spec.get("aliases", [])]:
            return product
    # tolerate "irisforhealth 2026.2" style input and unknown-but-present dirs
    for product in config["products"]:
        if want.replace(" ", "") == product.lower():
            return product
    return name


@dataclass
class Resolution:
    product: str
    version: str
    path: Path
    exact: bool = True
    notes: list[str] = field(default_factory=list)

    def __hash__(self) -> int:
        return hash(self.path)

    def __eq__(self, other) -> bool:
        return isinstance(other, Resolution) and self.path == other.path

    @property
    def md_dir(self) -> Path:
        return self.path / "md"

    @property
    def index_dir(self) -> Path:
        return self.path / "index"

    @property
    def label(self) -> str:
        return f"{self.product} {self.version}"


def pick_version(versions: list[str], want: str | None) -> tuple[str, bool]:
    """Nearest available version: highest <= want, else the closest above."""
    if not want:
        return versions[0], True
    if want in versions:
        return want, True
    target = version_key(want)
    below = [v for v in versions if version_key(v) <= target]
    if below:
        return max(below, key=version_key), False
    return min(versions, key=version_key), False


def resolve(root: Path, config: dict, product: str | None = None,
            version: str | None = None, require_index: bool = True) -> Resolution:
    have = available(root)
    if not have:
        raise SystemExit(f"No products found under {root}")

    def usable(name: str) -> list[str]:
        versions = have.get(name, [])
        if not require_index:
            return versions
        ready = [v for v in versions
                 if (root / name / v / "index" / "catalog.json").is_file()]
        return ready or versions

    notes: list[str] = []
    wanted = canonical_product(config, product) or config.get("default_product")
    chain = [wanted] if wanted else []
    chain += config["products"].get(wanted, {}).get("fallback_products", [])
    chain += [p for p in have if p not in chain]

    first = True
    for name in chain:
        versions = usable(name)
        if not versions:
            if first and product:
                notes.append(f"product {product!r} is not in this corpus")
            first = False
            continue
        chosen, exact_version = pick_version(versions, version)
        exact = exact_version and (not product or name == wanted)
        if not exact:
            if wanted and name != wanted:
                notes.append(
                    f"{wanted} {version or ''}".strip()
                    + f" not available — using {name} {chosen}")
            else:
                notes.append(
                    f"{name} {version} not available — using nearest: {chosen}")
        return Resolution(name, chosen, root / name / chosen, exact, notes)
    raise SystemExit(f"No usable documentation set under {root}")


def backfill(root: Path, res: Resolution) -> dict[str, Resolution]:
    """{doc id: older set that supplies it} for books the chosen set lacks.

    A new release — a preview especially — can ship without some books.  Each
    missing book is taken from the newest *older* version of the same product
    that has it; never from a newer one, which would describe features the
    requested release does not have.
    """
    def books(path: Path) -> set[str]:
        md = path / "md"
        return {p.stem for p in md.glob("*.md")} if md.is_dir() else set()

    have = {b.upper() for b in books(res.path)}
    out: dict[str, Resolution] = {}
    for version in available(root).get(res.product, []):
        if version_key(version) >= version_key(res.version):
            continue
        layer = Resolution(res.product, version, root / res.product / version)
        for book in sorted(books(layer.path)):
            if book.upper() not in have:
                have.add(book.upper())
                out[book] = layer
    return out


def doc_url(config: dict, product: str, version: str, doc_id: str) -> str:
    spec = config["products"].get(product, {})
    template = spec.get("url_template") or config.get(
        "url_template", DEFAULT_CONFIG["url_template"])
    return template.format(id=doc_id, urlkey=spec.get("urlkey", product.lower()),
                           vershort=version_short(version), version=version,
                           product=product)


def load_catalog(res: Resolution) -> dict:
    path = res.index_dir / "catalog.json"
    if not path.is_file():
        raise SystemExit(
            f"No index for {res.label}. Build it with:\n"
            f"  isc_docs.py build --product {res.product} --version {res.version}")
    return json.loads(path.read_text())
