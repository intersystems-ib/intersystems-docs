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
import sys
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
        "Components": {
            "title": "InterSystems components: IAM install and upgrade guides, Kubernetes Operator, VS Code, Studio, drivers, Reports, Adaptive Analytics, AI Hub",
            "urlkey": "components",
            "aliases": [
                "components",
                "component",
                "iam guide",
                "iam install",
                "ciam",
                "iko",
                "kubernetes operator",
                "vs code",
                "vscode",
                "studio",
                "drivers",
                "intersystems reports",
                "adaptive analytics"
            ],
            "url_template": "https://docs.intersystems.com/components/csp/docbook/DocBook.UI.Page.cls?KEY={id}",
            "archive_url": "https://docs.intersystems.com/components/csp/docbook/pdfs.zip",
            "archive_version": "current",
            "listed_only": True,
            "latest_only": True,
            "companion": True,
            "fallback_products": []
        },
        "Kong": {
            "title": "Kong Gateway Enterprise, which InterSystems ships as IAM (InterSystems API Manager)",
            "source": "kong",
            "aliases": [
                "kong",
                "kong gateway",
                "kong enterprise",
                "kong gateway enterprise",
                "iam",
                "api manager",
                "intersystems api manager"
            ],
            "url_template": "https://developer.konghq.com/{id}",
            "latest_only": True,
            "companion": True,
            "fallback_products": [],
            "kong_sections": [
                "Kong Gateway",
                "API Gateway Plugins",
                "How-To Guides",
                "AI Gateway",
                "AI Gateway Policies",
                "deck",
                "API Reference"
            ],
            "kong_api": [
                "api/gateway/admin-ee",
                "api/gateway/status"
            ],
            "kong_exclude": [
                "dedicated-cloud-gateways",
                "serverless-gateways",
                "konnect-platform",
                "konnect-reference-platform",
                "operator",
                "kubernetes-ingress-controller",
                "mesh",
                "event-gateway",
                "kong-harnesses",
                "ai-cost-management",
                "dev-portal",
                "observability",
                "premium-partners",
                "metering-and-billing",
                "catalog",
                "insomnia",
                "inso-cli",
                "kongctl",
                "terraform",
                "context-mesh",
                "kong-identity"
            ]
        },
    },
}


def utf8_stdio() -> None:
    """Print UTF-8 whatever the console or pipe is.

    On Windows a piped stdout defaults to the ANSI code page (cp1252), which
    cannot encode characters the manuals use (→, ≤, ✓): printing one would
    raise UnicodeEncodeError.
    """
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError):
            pass


# ---------------------------------------------------------------------------
# the library: every folder that holds documentation sets
# ---------------------------------------------------------------------------
SET_INFO = "set.json"          # per-set facts that are not in the PDFs: preview
PROJECT_FILE = ".isc-docs.json"  # a project's pinned product and version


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


def data_root() -> Path:
    """Where `fetch` stores sets by default: outside the plugin's version
    folder, so a plugin update does not lose them."""
    if os.name == "nt" and os.environ.get("LOCALAPPDATA"):
        return Path(os.environ["LOCALAPPDATA"]) / "isc-docs"
    base = os.environ.get("XDG_DATA_HOME") or Path.home() / ".local" / "share"
    return Path(base) / "isc-docs"


def user_config() -> dict:
    if USER_CONFIG.is_file():
        try:
            data = json.loads(USER_CONFIG.read_text(encoding="utf-8"))
            return data if isinstance(data, dict) else {}
        except (OSError, ValueError):
            pass
    return {}


class Library:
    """The documentation folders, highest priority first.

    `store` is where `fetch` writes; the skill's own `docs/` folder, holding the
    set that ships with the plugin, is always searched after it.  When the same
    set is in both, the store's copy wins.
    """

    def __init__(self, roots: list[Path], store: Path, origin: str):
        seen: list[Path] = []
        for root in roots:
            if root.resolve() not in [s.resolve() for s in seen]:
                seen.append(root)
        self.roots = seen
        self.store = store
        self.origin = origin            # what chose the store, for doctor

    def sets(self) -> dict[str, dict[str, Path]]:
        """{product: {version: path}} — first root that has a set wins."""
        out: dict[str, dict[str, Path]] = {}
        for root in self.roots:
            if not root.is_dir():
                continue
            for product in sorted(root.iterdir()):
                if not product.is_dir() or product.name.startswith(".") \
                        or product.name in ("skill", "scripts", "tools",
                                            "node_modules"):
                    continue
                for version in product.iterdir():
                    if version.is_dir() and not version.name.startswith(".") \
                            and ((version / "PDF").is_dir()
                                 or (version / "md").is_dir()):
                        out.setdefault(product.name, {}).setdefault(
                            version.name, version)
        return out

    def path(self, product: str, version: str) -> Path:
        return self.sets().get(product, {}).get(version) \
            or self.store / product / version

    def configs(self) -> list[Path]:
        """corpus.json files, lowest priority first."""
        return [r / CONFIG_NAME for r in reversed(self.roots)
                if (r / CONFIG_NAME).is_file()]


def find_library(explicit: str | None = None) -> Library:
    """--root alone, or: the store, then the skill's own docs/ folder.

    The store is $ISC_DOCS_ROOT, else "root" in ~/.config/isc-docs/config.json,
    else ~/.local/share/isc-docs (data_root()).
    """
    if explicit:
        root = Path(explicit).expanduser()
        return Library([root], root, "--root")
    if os.environ.get("ISC_DOCS_ROOT"):
        store, origin = Path(os.environ["ISC_DOCS_ROOT"]).expanduser(), \
            "$ISC_DOCS_ROOT"
    elif user_config().get("root"):
        store, origin = Path(user_config()["root"]).expanduser(), \
            str(USER_CONFIG)
    else:
        store, origin = data_root(), "default"
    return Library([store, BUNDLED_ROOT], store, origin)


def require_sets(lib: Library) -> None:
    if not lib.sets():
        raise SystemExit(
            "No InterSystems documentation found in "
            + ", ".join(str(r) for r in lib.roots) + ".\n"
            "Download the latest set with:  isc_docs.py fetch")


def set_info(path: Path) -> dict:
    try:
        data = json.loads((path / SET_INFO).read_text(encoding="utf-8"))
        return data if isinstance(data, dict) else {}
    except (OSError, ValueError):
        return {}


def is_preview(path: Path) -> bool:
    return bool(set_info(path).get("preview"))


def write_set_info(path: Path, **facts) -> None:
    data = set_info(path)
    data.update(facts)
    path.mkdir(parents=True, exist_ok=True)
    (path / SET_INFO).write_text(json.dumps(data, indent=1, sort_keys=True)
                                 + "\n", encoding="utf-8")


def project_pin(start: Path | None = None) -> tuple[dict, str | None]:
    """The product and version a project asks for, and what said so.

    $ISC_DOCS_PRODUCT / $ISC_DOCS_VERSION win (a project can set them in its
    .claude/settings.json "env"); else the nearest .isc-docs.json from the
    current folder up, which `isc_docs.py pin` writes.
    """
    env = {k: os.environ[f"ISC_DOCS_{k.upper()}"] for k in ("product", "version")
           if os.environ.get(f"ISC_DOCS_{k.upper()}")}
    if env:
        return env, "$ISC_DOCS_" + "/$ISC_DOCS_".join(k.upper() for k in env)
    here = (start or Path.cwd()).resolve()
    for folder in (here, *here.parents):
        path = folder / PROJECT_FILE
        if path.is_file():
            try:
                data = json.loads(path.read_text(encoding="utf-8"))
            except (OSError, ValueError) as exc:
                raise SystemExit(f"{path}: invalid JSON ({exc})")
            pin = {k: str(data[k]) for k in ("product", "version") if data.get(k)}
            if isinstance(data.get("versions"), dict):
                pin["versions"] = {str(k): str(v)
                                   for k, v in data["versions"].items() if v}
            return pin, str(path)
        if folder == Path.home().resolve():
            break
    return {}, None


def load_config(lib: Library) -> dict:
    config = json.loads(json.dumps(DEFAULT_CONFIG))
    for path in lib.configs():
        try:
            user = json.loads(path.read_text(encoding="utf-8"))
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


def available(lib: Library) -> dict[str, list[str]]:
    """{product: [versions, newest first]} for everything in the library."""
    return {product: sorted(versions, key=version_key, reverse=True)
            for product, versions in sorted(lib.sets().items())}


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
    pinned_by: str | None = None       # the project pin that chose this set
    missing: tuple | None = None       # (product, version) asked for, absent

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
    def preview(self) -> bool:
        return is_preview(self.path)

    @property
    def label(self) -> str:
        return f"{self.product} {self.version}" + (
            " (preview)" if self.preview else "")


def pick_version(versions: list[str], want: str | None,
                 previews: set[str] = frozenset()) -> tuple[str, bool]:
    """Nearest available version: highest <= want, else the closest above.

    With no version asked for, the newest release that is not a preview.
    """
    if not want:
        released = [v for v in versions if v not in previews]
        return (released or versions)[0], True
    if want in versions:
        return want, True
    target = version_key(want)
    below = [v for v in versions if version_key(v) <= target]
    if below:
        return max(below, key=version_key), False
    return min(versions, key=version_key), False


def fetch_hint(product: str, version: str | None) -> str:
    if not version:
        return (f"{product} is not downloaded — get it with: "
                f"isc_docs.py fetch --product {product}")
    return (f"{product} {version} is not downloaded — get it with: "
            f"isc_docs.py fetch --product {product} --version {version}")


def pinned_version(config: dict, pin: dict, product: str | None) -> str | None:
    """The version a project pins for one product: the main pin when it names
    that product (or names none and the product is the default), else its
    entry in "versions" ({"Kong": "3.14"}: the IAM a project runs)."""
    if not product:
        return None
    main = canonical_product(config, pin.get("product")) \
        or config.get("default_product")
    if main == product and pin.get("version"):
        return pin["version"]
    for name, version in (pin.get("versions") or {}).items():
        if canonical_product(config, name) == product:
            return version
    return None


def is_latest_only(config: dict, product: str | None) -> bool:
    """A product whose publisher keeps only the current documentation
    (Kong's site, the Components archive): its newest set always answers."""
    return bool(config["products"].get(product or "", {}).get("latest_only"))


def resolve(lib: Library, config: dict, product: str | None = None,
            version: str | None = None, require_index: bool = True,
            use_pin: bool = True) -> Resolution:
    have = available(lib)
    if not have:
        require_sets(lib)
        raise SystemExit("No products found")
    sets = lib.sets()

    pin, pinned_by = project_pin() if use_pin else ({}, None)
    if version:
        pinned_by = None                # an explicit version beats the pin
    elif product:
        # a product asked for by name keeps the version pinned for it
        version = pinned_version(config, pin, canonical_product(config, product))
        if not version:
            pinned_by = None
    else:
        product, version = pin.get("product"), pin.get("version")
        if not (product or version):
            pinned_by = None

    def usable(name: str) -> list[str]:
        versions = have.get(name, [])
        if not require_index:
            return versions
        ready = [v for v in versions
                 if (sets[name][v] / "index" / "catalog.json").is_file()]
        return ready or versions

    notes: list[str] = []
    missing = None
    wanted = canonical_product(config, product) or config.get("default_product")
    if is_latest_only(config, wanted):
        return resolve_latest(lib, config, wanted, version, pinned_by,
                              usable(wanted), require_index)
    if version and version not in have.get(wanted, []) \
            and wanted in config["products"]:
        missing = (wanted, version)
    chain = [wanted] if wanted else []
    chain += config["products"].get(wanted, {}).get("fallback_products", [])
    chain += [p for p in have if p not in chain
              and not config["products"].get(p, {}).get("companion")]

    first = True
    for name in chain:
        versions = usable(name)
        if not versions:
            if first and product:
                notes.append(f"product {product!r} is not in this corpus")
            first = False
            continue
        previews = {v for v in versions if is_preview(sets[name][v])}
        chosen, exact_version = pick_version(versions, version, previews)
        exact = exact_version and (not product or name == wanted)
        if not exact:
            if wanted and name != wanted:
                notes.append(
                    f"{wanted} {version or ''}".strip()
                    + f" not available — using {name} {chosen}")
            else:
                notes.append(
                    f"{name} {version} not available — using nearest: {chosen}")
        if missing:
            notes.append(fetch_hint(*missing)
                         + (f" (pinned by {pinned_by})" if pinned_by else ""))
        return Resolution(name, chosen, sets[name][chosen], exact, notes,
                          pinned_by if exact else None, missing)
    raise SystemExit("No usable documentation set in "
                     + ", ".join(str(r) for r in lib.roots))


def resolve_latest(lib: Library, config: dict, product: str,
                   version: str | None, pinned_by: str | None,
                   versions: list[str], require_index: bool) -> Resolution:
    """The newest set of a latest-only product, never another product's.

    Its publisher documents one release, marking what changed in which
    version inline; a version asked for or pinned is reported, so the reader
    knows which of those marks apply, but cannot be downloaded.
    """
    if not versions:
        if require_index:
            raise SystemExit("! " + fetch_hint(product, None))
        return Resolution(product, version or "", lib.store / product
                          / (version or "current"), False,
                          missing=(product, None))
    chosen = versions[0]
    notes = []
    if version and version != chosen and \
            config["products"][product].get("archive_version"):
        notes.append(f"{product} is published as one current set; "
                     f"version {version} does not apply")
    elif version and version != chosen:
        who = f" ({pinned_by})" if pinned_by else ""
        notes.append(f"{product} documentation exists only for the newest "
                     f"release, {chosen}; you run {version}{who}: anything "
                     f"marked as new in a release after {version} does not "
                     f"apply")
    return Resolution(product, chosen, lib.sets()[product][chosen],
                      not notes, notes, pinned_by)


def backfill(lib: Library, res: Resolution) -> dict[str, Resolution]:
    """{doc id: older set that supplies it} for books the chosen set lacks.

    A new release — a preview especially — can ship without some books.  Each
    missing book is taken from the newest *older* version of the same product
    that has it; never from a newer one, which would describe features the
    requested release does not have.
    """
    def books(path: Path) -> set[str]:
        md = path / "md"
        return {p.stem for p in md.glob("*.md")} if md.is_dir() else set()

    if is_latest_only(load_config(lib), res.product):
        return {}                       # older copies are superseded, not gaps
    have = {b.upper() for b in books(res.path)}
    out: dict[str, Resolution] = {}
    sets = lib.sets().get(res.product, {})
    for version in available(lib).get(res.product, []):
        if version_key(version) >= version_key(res.version):
            continue
        layer = Resolution(res.product, version, sets[version])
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
    return json.loads(path.read_text(encoding="utf-8"))
