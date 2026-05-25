#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# dependencies = [
#     "markdownify>=0.14",
#     "beautifulsoup4>=4.12",
# ]
# ///
"""Fetch latest biomarker reference content from authoritative sources.

Pulls current optimal range guidance, biological variation data, and
clinical references. Saves fetched content alongside existing reference
files so the agent can compare and update curated ranges.

The curated reference files (optimal-ranges.md, cross-system-patterns.md,
intervention-mapping.md) are NOT overwritten. Instead, fetched content is
saved to references/fetched/ for the agent to review and incorporate.

Usage:
    uv run scripts/fetch_ranges.py            # fetch all sources
    uv run scripts/fetch_ranges.py --source fullscript  # fetch one source
    uv run scripts/fetch_ranges.py --list     # list available sources
    uv run scripts/fetch_ranges.py --dry-run  # show what would be fetched
    uv run scripts/fetch_ranges.py --help

Sources:
  fullscript   Fullscript clinical blog posts on lab markers
  optimaldx    Optimal DX functional blood chemistry ranges
  eflm         EFLM biological variation database (JSON API)
  lamkin-ggt   Lamkin Clinic GGT reference
  lamkin-alt   Lamkin Clinic ALT reference
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import re
import sys
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

from bs4 import BeautifulSoup, Tag
from markdownify import markdownify

# ===========================================================================
# AUTHORITATIVE SOURCES FOR BIOMARKER RANGES
# ===========================================================================
SOURCES: dict[str, dict] = {
    "fullscript": {
        "urls": [
            "https://fullscript.com/blog/basic-laboratory-markers",
            "https://fullscript.com/blog/11-commonly-ordered-lab-tests",
        ],
        "filename": "fetched/fullscript-lab-markers.md",
        "description": "Fullscript clinical blog posts on lab markers and functional ranges.",
        "type": "html",
    },
    "optimaldx": {
        "url": "https://www.optimaldx.com/optimal-range",
        "filename": "fetched/optimaldx-ranges.md",
        "description": "Optimal DX functional blood chemistry ranges.",
        "type": "html",
    },
    "eflm": {
        "filename": "fetched/eflm-biological-variation.md",
        "description": "EFLM biological variation database: CVI, CVG, and RCV for key biomarkers.",
        "type": "api",
        # Key analytes for functional/preventive medicine biomarker interpretation.
        # Maps display name -> EFLM analyte search term.
        "analytes": {
            "Glucose": "glucose",
            "HbA1c": "HbA1c",
            "TSH": "TSH",
            "Free T4": "free thyroxine",
            "Free T3": "free triiodothyronine",
            "ALT": "ALT",
            "GGT": "glutamyl transferase",
            "AST": "AST",
            "ALP": "alkaline phosphatase",
            "Creatinine": "creatinine",
            "Ferritin": "ferritin",
            "hs-CRP": "C-reactive protein",
            "Total Cholesterol": "cholesterol",
            "Triglycerides": "triglycerides",
            "HDL Cholesterol": "HDL",
            "LDL Cholesterol": "LDL",
            "Homocysteine": "homocysteine",
            "Vitamin D (25-OH)": "25-hydroxy vitamin D",
            "Vitamin B12": "cobalamin",
            "Folate": "folate",
            "Iron": "iron",
            "TIBC": "total iron binding",
            "Uric Acid": "uric acid",
            "Insulin": "insulin",
            "Cortisol": "cortisol",
            "Testosterone": "testosterone",
            "DHEA-S": "dehydroepiandrosterone",
            "PSA": "prostate specific antigen",
            "Albumin": "albumin",
            "Bilirubin": "bilirubin",
        },
    },
    "lamkin-ggt": {
        "url": "https://lamkinclinic.com/ggt/",
        "filename": "fetched/lamkin-ggt.md",
        "description": "Lamkin Clinic GGT reference with cardiovascular mortality evidence.",
        "type": "html",
    },
    "lamkin-alt": {
        "url": "https://lamkinclinic.com/alt/",
        "filename": "fetched/lamkin-alt.md",
        "description": "Lamkin Clinic ALT reference with U-shaped mortality evidence.",
        "type": "html",
    },
}

# Request headers
_HEADERS = {"User-Agent": "function-health-analysis/1.0"}
_TIMEOUT = 30


# --- HTTP helpers -----------------------------------------------------------


def _fetch_url(url: str) -> tuple[str, str]:
    """Fetch a URL and return (body, content_type)."""
    req = Request(url, headers=_HEADERS)
    with urlopen(req, timeout=_TIMEOUT) as resp:
        ct = resp.headers.get("Content-Type", "")
        body = resp.read().decode("utf-8", errors="replace")
        return body, ct


def _fetch_json(url: str) -> dict | list:
    """Fetch a URL expecting JSON."""
    headers = {**_HEADERS, "Accept": "application/json"}
    req = Request(url, headers=headers)
    with urlopen(req, timeout=_TIMEOUT) as resp:
        return json.loads(resp.read().decode("utf-8", errors="replace"))


# --- HTML to Markdown -------------------------------------------------------


def _html_to_markdown(html: str) -> str:
    """Convert HTML to clean markdown using BeautifulSoup + markdownify.

    1. Parse with BeautifulSoup
    2. Extract main/article content, stripping boilerplate
    3. Convert to markdown with markdownify
    4. Clean up excessive whitespace
    """
    soup = BeautifulSoup(html, "html.parser")

    # Remove script, style, noscript, svg, button, form, iframe
    for tag_name in ("script", "style", "noscript", "svg", "button", "form", "iframe"):
        for tag in soup.find_all(tag_name):
            tag.decompose()

    # Remove HTML comments
    from bs4 import Comment
    for comment in soup.find_all(string=lambda t: isinstance(t, Comment)):
        comment.extract()

    # Extract main content area
    content = soup.find("main") or soup.find("article") or soup.find("body") or soup
    if isinstance(content, Tag):
        # Remove nav, header, footer, aside
        for tag_name in ("nav", "header", "footer", "aside"):
            for tag in content.find_all(tag_name):
                tag.decompose()

    md = markdownify(
        str(content),
        heading_style="ATX",
        strip=["img", "button", "svg", "form", "iframe"],
    )

    # Clean up
    md = re.sub(r"\n{3,}", "\n\n", md)
    md = re.sub(r"[ \t]+$", "", md, flags=re.MULTILINE)
    return md.strip()


# --- EFLM Biological Variation API ------------------------------------------


_EFLM_BASE = "https://biologicalvariation.eu/api"


def _eflm_search_analyte(query: str) -> int | None:
    """Search EFLM for an analyte and return its ID, or None."""
    url = f"{_EFLM_BASE}/search/by_analyte?query={query}"
    try:
        data = _fetch_json(url)
        analytes = data.get("analytes", [])
        if analytes:
            return analytes[0]["id"]
    except Exception:
        pass
    return None


def _eflm_get_meta(analyte_id: int) -> dict | None:
    """Get meta-analysis BV data for an analyte.

    Returns dict with keys: cvi, cvg, ii, rcv_95 (bidirectional), or None.
    """
    url = f"{_EFLM_BASE}/meta_calculations/meta_by_analyte/{analyte_id}"
    try:
        data = _fetch_json(url)
    except Exception:
        return None

    # The API returns {"data": {"analyte": {...}, "metas": [...]}}
    if isinstance(data, dict) and "data" in data:
        metas = data["data"].get("metas", [])
    elif isinstance(data, list):
        metas = data
    else:
        return None

    if not metas:
        return None

    result: dict[str, float | str | None] = {}
    for m in metas:
        var_type = m.get("var_type", "")
        median = m.get("median")
        lower = m.get("lower")
        upper = m.get("upper")

        if var_type == ":cvi" and median is not None:
            result["cvi"] = float(median)
            result["cvi_range"] = f"{lower}-{upper}"
        elif var_type == ":cvg" and median is not None:
            result["cvg"] = float(median)
            result["cvg_range"] = f"{lower}-{upper}"

    # Calculate index of individuality (II = CVI / CVG)
    if "cvi" in result and "cvg" in result and result["cvg"] > 0:
        result["ii"] = round(result["cvi"] / result["cvg"], 2)

    # Calculate Reference Change Value (RCV) bidirectional 95%
    # RCV = Z * sqrt(2) * sqrt(CVA^2 + CVI^2)
    # Using Z=1.96 for 95% confidence, and assuming CVA ~ 2-3% (typical)
    # For a conservative estimate, we use just CVI (analytical variation varies by lab)
    if "cvi" in result:
        cvi = result["cvi"]
        # RCV without analytical variation (minimum meaningful change)
        rcv_min = round(1.96 * math.sqrt(2) * cvi, 1)
        result["rcv_95_bio_only"] = rcv_min

    matrix_info = None
    for m in metas:
        if m.get("matrix"):
            matrix_info = m["matrix"].get("matrix_expansion", "")
            break
    if matrix_info:
        result["matrix"] = matrix_info

    return result if result else None


def _fetch_eflm_data(analytes: dict[str, str]) -> str:
    """Fetch biological variation data for key analytes from EFLM API.

    Returns formatted markdown content.
    """
    lines = [
        "# EFLM Biological Variation Database - Key Biomarkers",
        "",
        "Data sourced from the EFLM Biological Variation Database "
        "(https://biologicalvariation.eu/).",
        "Meta-analysis estimates for within-subject (CVI) and between-subject (CVG) "
        "biological variation.",
        "",
        "## How to Use This Data",
        "",
        "- **CVI (within-subject variation)**: Natural fluctuation in an individual "
        "over time. Smaller CVI = more stable marker = smaller changes are meaningful.",
        "- **CVG (between-subject variation)**: Variation across the population. "
        "When CVG >> CVI, population reference ranges are useful.",
        "- **Index of Individuality (II = CVI/CVG)**: When II < 0.6, population "
        "reference ranges are poor at detecting individual abnormality; "
        "serial monitoring is more informative.",
        "- **RCV (Reference Change Value)**: Minimum % change between two "
        "measurements that is statistically significant (95% confidence). "
        "Values shown exclude analytical variation (lab-specific).",
        "",
        "## Biological Variation Data",
        "",
        "| Analyte | CVI (%) | CVG (%) | II | RCV 95% (bio only) | Matrix |",
        "|---------|---------|---------|-----|---------------------|--------|",
    ]

    details: list[str] = []
    found = 0
    not_found: list[str] = []

    for display_name, search_term in analytes.items():
        analyte_id = _eflm_search_analyte(search_term)
        if analyte_id is None:
            not_found.append(display_name)
            continue

        meta = _eflm_get_meta(analyte_id)
        if meta is None:
            not_found.append(display_name)
            continue

        found += 1
        cvi = meta.get("cvi", "")
        cvg = meta.get("cvg", "")
        ii = meta.get("ii", "")
        rcv = meta.get("rcv_95_bio_only", "")
        matrix = meta.get("matrix", "")

        cvi_str = f"{cvi:.1f}" if isinstance(cvi, float) else str(cvi)
        cvg_str = f"{cvg:.1f}" if isinstance(cvg, float) else str(cvg)
        ii_str = f"{ii:.2f}" if isinstance(ii, (int, float)) else str(ii)
        rcv_str = f"{rcv:.1f}%" if isinstance(rcv, (int, float)) else str(rcv)

        lines.append(
            f"| {display_name} | {cvi_str} | {cvg_str} | {ii_str} | {rcv_str} | {matrix} |"
        )

        # Detailed notes for clinically important markers
        if meta.get("cvi_range") or meta.get("cvg_range"):
            detail = f"### {display_name}\n\n"
            if meta.get("cvi_range"):
                detail += f"- CVI range across studies: {meta['cvi_range']}%\n"
            if meta.get("cvg_range"):
                detail += f"- CVG range across studies: {meta['cvg_range']}%\n"
            if isinstance(ii, (int, float)):
                if ii < 0.6:
                    detail += (
                        "- **Low individuality index**: Population reference ranges "
                        "are poor for this analyte. Serial monitoring with RCV "
                        "is strongly preferred.\n"
                    )
                elif ii > 1.4:
                    detail += (
                        "- **High individuality index**: Population reference ranges "
                        "are adequate for initial screening.\n"
                    )
            details.append(detail)

    lines.append("")

    if not_found:
        lines.append(f"\n*Not found in EFLM database: {', '.join(not_found)}*\n")

    if details:
        lines.append("## Detailed Notes\n")
        lines.extend(details)

    lines.append(f"\n---\n*{found} analytes retrieved from EFLM meta-analyses.*\n")

    return "\n".join(lines)


# --- Multi-URL HTML sources -------------------------------------------------


def _fetch_multi_url_html(urls: list[str]) -> str:
    """Fetch multiple HTML pages and combine their markdown content."""
    parts: list[str] = []
    for url in urls:
        try:
            body, _ct = _fetch_url(url)
            md = _html_to_markdown(body)
            if md:
                parts.append(f"<!-- Source: {url} -->\n\n{md}")
        except (URLError, HTTPError) as exc:
            parts.append(f"<!-- Source: {url} -->\n<!-- FETCH FAILED: {exc} -->\n")

    return "\n\n---\n\n".join(parts)


# --- Content hashing --------------------------------------------------------


def _content_hash(content: str) -> str:
    return hashlib.sha256(content.encode("utf-8")).hexdigest()[:12]


# --- Main pipeline ----------------------------------------------------------


def _fetch_source(key: str, source: dict, refs_dir: Path) -> dict:
    """Fetch a single source and save to disk.

    Returns a result dict: {key, url, status, reason?}
    """
    target = refs_dir / source["filename"]
    desc = source.get("description", "")
    source_type = source.get("type", "html")

    print(f"[{key}] {desc}")
    print(f"  -> {target}")

    try:
        if source_type == "api" and key == "eflm":
            content = _fetch_eflm_data(source["analytes"])
            header = (
                "<!-- Source: https://biologicalvariation.eu/ (JSON API) -->\n"
                "<!-- Fetched by fetch_ranges.py -->\n\n"
            )
        elif "urls" in source:
            # Multi-URL source
            urls = source["urls"]
            for u in urls:
                print(f"  Fetching: {u}")
            raw = _fetch_multi_url_html(urls)
            content = raw
            header = "<!-- Fetched by fetch_ranges.py -->\n\n"
        else:
            url = source["url"]
            print(f"  Fetching: {url}")
            body, ct = _fetch_url(url)
            content = _html_to_markdown(body)
            header = (
                f"<!-- Source: {url} -->\n"
                "<!-- Fetched by fetch_ranges.py -->\n\n"
            )

        if not content or len(content.strip()) < 50:
            print("  WARNING: empty or trivial content after conversion, skipping.")
            return {"key": key, "status": "failed", "reason": "Empty after conversion"}

        final = header + content
        target.parent.mkdir(parents=True, exist_ok=True)

        if target.exists():
            existing = target.read_text(encoding="utf-8")
            if _content_hash(existing) == _content_hash(final):
                print("  No changes.")
                return {"key": key, "status": "unchanged"}
            print("  Updated (content changed).")
            target.write_text(final, encoding="utf-8")
            return {"key": key, "status": "updated"}
        else:
            print("  New file.")
            target.write_text(final, encoding="utf-8")
            return {"key": key, "status": "new"}

    except (URLError, HTTPError) as exc:
        print(f"  FAILED: {exc}")
        return {"key": key, "status": "failed", "reason": str(exc)}
    except Exception as exc:
        print(f"  FAILED: {exc}")
        return {"key": key, "status": "failed", "reason": str(exc)}


def main() -> int:
    parser = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument(
        "--source",
        choices=list(SOURCES.keys()),
        nargs="+",
        help="Fetch only specific source(s). Default: all.",
    )
    parser.add_argument(
        "--list",
        action="store_true",
        help="List available sources and exit.",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Show what would be fetched without actually fetching.",
    )
    parser.add_argument(
        "--refs-dir",
        type=Path,
        default=None,
        help="Override the references directory (default: auto-detected).",
    )
    args = parser.parse_args()

    if args.list:
        print("Available sources:\n")
        for key, src in SOURCES.items():
            url = src.get("url", src.get("urls", ["(API)"])[0] if "urls" in src else "(API)")
            print(f"  {key:15s}  {src['description']}")
            if isinstance(url, list):
                for u in url:
                    print(f"  {'':15s}  {u}")
            else:
                print(f"  {'':15s}  {url}")
        return 0

    # Resolve references directory
    if args.refs_dir:
        refs_dir = args.refs_dir.resolve()
    else:
        script_dir = Path(__file__).resolve().parent
        skill_root = script_dir.parent
        refs_dir = skill_root / "references"

    # Select sources
    keys = args.source if args.source else list(SOURCES.keys())

    if args.dry_run:
        print("Dry run - would fetch:\n")
        for key in keys:
            src = SOURCES[key]
            target = refs_dir / src["filename"]
            exists = target.exists()
            status = "exists" if exists else "new"
            print(f"  [{key}] -> {target} ({status})")
        return 0

    # Fetch sources
    results: dict[str, list] = {"new": [], "updated": [], "unchanged": [], "failed": []}

    for key in keys:
        result = _fetch_source(key, SOURCES[key], refs_dir)
        results[result["status"]].append(result)
        print()

    # Summary
    print("--- Summary ---")
    print(f"New:       {len(results['new'])}")
    print(f"Updated:   {len(results['updated'])}")
    print(f"Unchanged: {len(results['unchanged'])}")
    print(f"Failed:    {len(results['failed'])}")

    if results["failed"]:
        print("\nFailed sources:")
        for f in results["failed"]:
            print(f"  {f['key']}: {f.get('reason', 'unknown')}")
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
