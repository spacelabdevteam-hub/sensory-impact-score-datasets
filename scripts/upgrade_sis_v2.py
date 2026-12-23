#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Space Journey — All-in-One Idempotent SIS v2.0 / Global v3.1 Upgrader
Runs inside spacelabdevteam-hub/sensory-impact-score-datasets:
  1. Unifies Global Benchmark (94 rows, 24 cols: HF trilingual + GH Copernicus DEM + ISO/Earth/MCP).
  2. Upgrades all 5 city datasets (Rome, Paris, London, CDMX, New York) to 33-column SIS v2.0.
  3. Upgrades all 5 city validators + generates global/validate_global_dataset.py, global/README.md (with Parquet configs), scripts/sync_sis_to_hf.py, CITATION.cff, and .github/workflows/validate.yml.
  4. Removes legacy duplicate v1 files from Paris, London, CDMX, and New York.
  5. Executes all 6 zero-dependency validators to guarantee 100% integrity.
"""

import csv
import io
import json
import pathlib
import re
import subprocess
import sys
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
HF_GLOBAL_CSV = "https://huggingface.co/datasets/spacejourney/global-sensory-impact-benchmark/raw/main/data/global_sensory_benchmark_v3.csv"

CITIES = [
    {"folder": "01_rome", "slug": "rome", "mcp_city": "rome", "hf_repo": "spacejourney/rome-sensory-impact-dataset", "csv": "rome_sensory_impact_sis_v1.csv", "json": "rome_sensory_impact_sis_v1.json", "validator": "validate_rome_dataset.py", "country_iso": "IT", "country_name": "Italy", "sample_area": "Trastevere", "legacy": []},
    {"folder": "02_paris", "slug": "paris", "mcp_city": "paris", "hf_repo": "spacejourney/paris-sensory-impact-dataset", "csv": "paris_sensory_impact_sis_v1.csv", "json": "paris_sensory_impact_sis_v1.json", "validator": "validate_paris_dataset.py", "country_iso": "FR", "country_name": "France", "sample_area": "Le Marais", "legacy": ["data/paris_sensory_dataset_v1.csv", "data/paris_sensory_dataset_v1.json"]},
    {"folder": "03_london", "slug": "london", "mcp_city": "london", "hf_repo": "spacejourney/london-sensory-impact-dataset", "csv": "london_sensory_impact_sis_v1.csv", "json": "london_sensory_impact_sis_v1.json", "validator": "validate_london_dataset.py", "country_iso": "GB", "country_name": "United Kingdom", "sample_area": "Bloomsbury", "legacy": ["data/londres_sensory_dataset_v1.csv", "data/londres_sensory_dataset_v1.json"]},
    {"folder": "04_cdmx", "slug": "cdmx", "mcp_city": "mexico-city", "hf_repo": "spacejourney/cdmx-sensory-impact-dataset", "csv": "cdmx_sensory_impact_sis_v1.csv", "json": "cdmx_sensory_impact_sis_v1.json", "validator": "validate_cdmx_dataset.py", "country_iso": "MX", "country_name": "Mexico", "sample_area": "Chapultepec", "legacy": ["cdmx_sensory_impact_sis_v1.csv"]},
    {"folder": "05_new_york", "slug": "new_york", "mcp_city": "new-york", "hf_repo": "spacejourney/new-york-sensory-impact-dataset", "csv": "new_york_sensory_impact_sis_v1.csv", "json": "new_york_sensory_impact_sis_v1.json", "validator": "validate_new_york_dataset.py", "country_iso": "US", "country_name": "United States", "sample_area": "Central Park", "legacy": ["new-york_sensory_dataset_v1.csv"]},
]

GLOBAL_CITY_META = {
    "roma": ("IT", "rome"), "paris": ("FR", "paris"), "londres": ("GB", "london"),
    "cdmx": ("MX", "mexico-city"), "new-york": ("US", "new-york"), "miami": ("US", "miami"),
}

GLOBAL_README = """---
annotations_creators:
  - expert-generated
language:
  - en
  - es
  - pt
license:
  - cc-by-4.0
multilinguality:
  - multilingual
size_categories:
  - n<1K
source_datasets:
  - original
task_categories:
  - tabular-classification
  - tabular-regression
  - text-retrieval
pretty_name: Space Journey Global Sensory Impact Benchmark (SIS v3.1)
homepage: https://spacejourney.app/standards/sensory-impact-score/
configs:
  - config_name: default
    data_files:
      - split: train
        path: data/global_sensory_benchmark_v3.csv
tags:
  - sensory-impact-score
  - sensory-travel
  - acoustic-comfort
  - urban-acoustics
  - sustainable-tourism
  - model-context-protocol
  - mcp
  - geospatial
  - 3d-gis
  - smart-cities
  - who-noise-guidelines
  - solarpunk
  - cultural-heritage
---

# 🌍 Space Journey — Global Sensory Impact Score (SIS v3.1) Benchmark & MCP Index

[Read the Sensory Impact Score methodology](https://spacejourney.app/standards/sensory-impact-score/?utm_source=huggingface.co&utm_medium=referral&utm_campaign=sj_datasets&utm_content=global-sensory-impact-benchmark)

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/spacelabdevteam-hub/sensory-impact-score-datasets/blob/main/explore_global_sensory_benchmark.ipynb)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.22756473.svg)](https://doi.org/10.5281/zenodo.22756473)
[![GitHub Canonical Repo](https://img.shields.io/badge/GitHub-sensory--impact--score--datasets-181717?logo=github)](https://github.com/spacelabdevteam-hub/sensory-impact-score-datasets)
[![WHO Acoustic Guideline](https://img.shields.io/badge/WHO_Guideline-53_dB_Lden-006699)](https://spacejourney.app/standards/sensory-impact-score/)
[![Live MCP Server](https://img.shields.io/badge/MCP_Endpoint-space--journey--engine-10B981)](https://github.com/spacelabdevteam-hub/space-journey-mcp-engine)
[![License: CC-BY-4.0](https://img.shields.io/badge/License-CC--BY--4.0-10B981)](https://creativecommons.org/licenses/by/4.0/)

## Dataset Summary

The **Global Sensory Impact Benchmark (SIS v3.1)** is an open, trilingual (**EN / ES / PT**), machine-readable urban benchmark quantifying acoustic comfort (`estimated_noise_db`), ESA Copernicus DEM GLO-90 elevation (`elevation_m`, `relative_relief_m`, `biomechanical_exertion_index`), optimal light windows (`optimal_window`), coordinates, and the **Sensory Impact Score (`sis_score`, 0–100)** across **94 curated urban sanctuaries in 6 flagship global cities**:

| City | ISO | Curated Sanctuaries | Deep City Dataset (33 Fields + Copernicus DEM) |
| :--- | :---: | :---: | :--- |
| **Rome** | `IT` | 15 | [spacejourney/rome-sensory-impact-dataset](https://huggingface.co/datasets/spacejourney/rome-sensory-impact-dataset) |
| **Paris** | `FR` | 15 | [spacejourney/paris-sensory-impact-dataset](https://huggingface.co/datasets/spacejourney/paris-sensory-impact-dataset) |
| **London** | `GB` | 15 | [spacejourney/london-sensory-impact-dataset](https://huggingface.co/datasets/spacejourney/london-sensory-impact-dataset) |
| **Mexico City (CDMX)** | `MX` | 15 | [spacejourney/cdmx-sensory-impact-dataset](https://huggingface.co/datasets/spacejourney/cdmx-sensory-impact-dataset) |
| **New York City** | `US` | 17 | [spacejourney/new-york-sensory-impact-dataset](https://huggingface.co/datasets/spacejourney/new-york-sensory-impact-dataset) |
| **Miami** | `US` | 17 | Included in Global Benchmark *(standalone city release scheduled Jan 2027)* |

## ⚡ Quick Start: Python `datasets` & DuckDB SQL

```python
from datasets import load_dataset

ds = load_dataset("spacejourney/global-sensory-impact-benchmark", split="train")
quiet = ds.filter(lambda x: x["sis_score"] >= 90 and x["estimated_noise_db"] <= 48)
print(f"Found {len(quiet)} ultra-quiet sanctuaries across 6 global cities")
```

```sql
SELECT g.city, g.country_iso, g.haven_id, g.name_en, g.name_pt, g.sis_score, g.estimated_noise_db, g.elevation_m, g.sensory_earth_url, g.mcp_tool_hint
FROM 'hf://datasets/spacejourney/global-sensory-impact-benchmark/data/global_sensory_benchmark_v3.csv' AS g
WHERE g.sis_score >= 90
ORDER BY g.sis_score DESC, g.estimated_noise_db ASC
LIMIT 20;
```

## 🤖 Connect Any AI Agent via MCP in 30 Seconds

```json
{
  "mcpServers": {
    "space-journey": {
      "url": "https://space-journey-engine.spacelab-mcp.workers.dev/mcp"
    }
  }
}
```

## 🌐 Open-Data Ecosystem (12 Linked Assets)

- **Official Collection:** [Open Acoustic Telemetry & Contemplative AI Standards](https://huggingface.co/collections/spacejourney/open-acoustic-telemetry-and-contemplative-ai-standards-6af1e2d1b0f697cba8c107c4)
- **GitHub Canonical Monorepo:** [spacelabdevteam-hub/sensory-impact-score-datasets](https://github.com/spacelabdevteam-hub/sensory-impact-score-datasets) · **MCP Engine:** [spacelabdevteam-hub/space-journey-mcp-engine](https://github.com/spacelabdevteam-hub/space-journey-mcp-engine)
- **Interactive Spaces:** [Sensory Impact Explorer (77 Sanctuaries)](https://huggingface.co/spaces/spacejourney/sensory-impact-explorer) · [Sensory Earth Gradio 5 MCP](https://huggingface.co/spaces/spacejourney/sensory-earth-mcp)
- **Cultural Audio & Heritage:** [Sensory Earth Local Artists (218 Territories)](https://huggingface.co/datasets/spacejourney/sensory-earth-local-artists) · [Sensory Earth World Radios](https://huggingface.co/datasets/spacejourney/sensory-earth-radios) · [Public Contemplative Itineraries](https://huggingface.co/datasets/spacejourney/sensory-public-itineraries) · [Cultural Grounding Benchmark (380 Qs)](https://huggingface.co/datasets/spacejourney/cultural-grounding-benchmark)
- **Interactive 3D Globe:** [https://spacejourney.app/earth/](https://spacejourney.app/earth/)

## 📚 Citation & Archival Provenance

```bibtex
@dataset{duque_romero_2026_sis_global,
  author       = {Duque Romero, Daniel Adolfo and Space Journey Research Lab},
  title        = {Space Journey Global Sensory Impact Score (SIS) Urban Benchmark Dataset},
  year         = {2026},
  publisher    = {CERN Zenodo},
  doi          = {10.5281/zenodo.22756473},
  url          = {https://doi.org/10.5281/zenodo.22756473}
}
```
"""

GLOBAL_VALIDATOR = '''#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Space Journey — Global Sensory Impact Benchmark (SIS v3.1) Validator."""
import csv, json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CSV_PATH = ROOT / "data" / "global_sensory_benchmark_v3.csv"
JSON_PATH = ROOT / "global" / "data" / "global_sensory_benchmark_v3.json"

REQUIRED_COLS = [
    "haven_id", "wp_id", "city", "country_iso", "name_en", "name_es", "name_pt",
    "neighborhood", "latitude", "longitude", "duration_minutes", "optimal_window",
    "sis_score", "estimated_noise_db", "elevation_m", "relative_relief_m",
    "biomechanical_exertion_index", "topographic_profile", "exp_points", "solar_coins",
    "canonical_url_en", "canonical_url_es", "sensory_earth_url", "mcp_tool_hint",
]

def main():
    with CSV_PATH.open("r", encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    jrows = json.loads(JSON_PATH.read_text(encoding="utf-8"))
    errors = []
    if len(rows) < 94: errors.append(f"Expected >= 94 rows, got {len(rows)}")
    if len(rows) != len(jrows): errors.append(f"CSV/JSON mismatch: {len(rows)} vs {len(jrows)}")
    cols = list(rows[0].keys()) if rows else []
    if cols != REQUIRED_COLS: errors.append(f"Column mismatch: {cols}")
    seen = set()
    for r in rows:
        hid = r["haven_id"]
        if hid in seen: errors.append(f"Duplicate {hid}")
        seen.add(hid)
        for req in ("name_en", "name_es", "name_pt", "country_iso", "sensory_earth_url", "mcp_tool_hint", "elevation_m"):
            if not (r.get(req) or "").strip(): errors.append(f"{hid}: empty {req}")
    if errors:
        print("GLOBAL VALIDATION FAILED:", errors)
        sys.exit(1)
    print(f"OK: Global SIS Benchmark v3.1 validated ({len(rows)} sanctuaries, {len(cols)} fields, 6 cities).")

if __name__ == "__main__":
    main()
'''

SYNC_SCRIPT = '''#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Space Journey — Safe Multi-City & Global SIS v2.0 Sync to Hugging Face Hub."""
import os, sys
from pathlib import Path
from huggingface_hub import HfApi

TARGETS = [
    {"repo_id": "spacejourney/rome-sensory-impact-dataset", "folder": "cities/01_rome", "delete_legacy": []},
    {"repo_id": "spacejourney/paris-sensory-impact-dataset", "folder": "cities/02_paris", "delete_legacy": ["data/paris_sensory_dataset_v1.csv", "data/paris_sensory_dataset_v1.json"]},
    {"repo_id": "spacejourney/london-sensory-impact-dataset", "folder": "cities/03_london", "delete_legacy": ["data/londres_sensory_dataset_v1.csv", "data/londres_sensory_dataset_v1.json"]},
    {"repo_id": "spacejourney/cdmx-sensory-impact-dataset", "folder": "cities/04_cdmx", "delete_legacy": ["cdmx_sensory_impact_sis_v1.csv"]},
    {"repo_id": "spacejourney/new-york-sensory-impact-dataset", "folder": "cities/05_new_york", "delete_legacy": ["data/new-york_sensory_dataset_v1.csv", "data/new-york_sensory_dataset_v1.json", "new-york_sensory_dataset_v1.csv"]},
    {"repo_id": "spacejourney/global-sensory-impact-benchmark", "folder": "global", "delete_legacy": []},
]

def main():
    token = (os.environ.get("HF_TOKEN") or os.environ.get("HUGGINGFACE_TOKEN") or os.environ.get("HUGGING_FACE_HUB_TOKEN") or "").strip()
    if not token:
        print("HF_TOKEN not configured in this repository. Skipping HF upload cleanly.")
        sys.exit(0)
    root = Path(os.environ.get("SIS_REPO_ROOT", ".")).resolve()
    api = HfApi(token=token)
    for t in TARGETS:
        folder = root / t["folder"]
        print(f"Syncing {folder} -> {t['repo_id']} ...")
        api.upload_folder(
            folder_path=str(folder),
            repo_id=t["repo_id"],
            repo_type="dataset",
            commit_message="chore(sis-v2): sync 33-col trilingual schema, cross-ecosystem links, and Parquet configs",
            ignore_patterns=t["delete_legacy"] or None,
            delete_patterns=t["delete_legacy"] or None,
        )
        print(f"  OK: {t['repo_id']} synced.")
    print("ALL 6 HUGGING FACE REPOSITORIES SYNCED SUCCESSFULLY.")

if __name__ == "__main__":
    main()
'''

VALIDATE_YML = """name: Validate SIS v2.0 Datasets

on:
  push:
    branches: [main]
  pull_request:
    branches: [main]
  workflow_dispatch:

jobs:
  validate-all-cities:
    name: Validate 5 City Benchmarks (SIS v2.0 · 33 Fields) + Global (94 Sanctuaries)
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.11"
      - name: Run zero-dependency city & global dataset validators
        run: |
          python cities/01_rome/validate_rome_dataset.py
          python cities/02_paris/validate_paris_dataset.py
          python cities/03_london/validate_london_dataset.py
          python cities/04_cdmx/validate_cdmx_dataset.py
          python cities/05_new_york/validate_new_york_dataset.py
          python global/validate_global_dataset.py
      - name: Verify cross-city 33-column SIS v2.0 schema parity
        run: |
          python - << 'EOF'
          import csv
          paths = [
              "cities/01_rome/data/rome_sensory_impact_sis_v1.csv",
              "cities/02_paris/data/paris_sensory_impact_sis_v1.csv",
              "cities/03_london/data/london_sensory_impact_sis_v1.csv",
              "cities/04_cdmx/data/cdmx_sensory_impact_sis_v1.csv",
              "cities/05_new_york/data/new_york_sensory_impact_sis_v1.csv",
          ]
          ref = None
          for p in paths:
              with open(p, "r", encoding="utf-8", newline="") as f:
                  cols = next(csv.reader(f))
              assert len(cols) == 33, f"{p}: expected 33 cols, got {len(cols)}"
              if ref is None: ref = cols
              assert cols == ref, f"Schema mismatch in {p}"
          print("OK: Cross-city SIS v2.0 parity verified across 5 cities (33 columns).")
          EOF
"""


def fetch(url: str) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": "SpaceJourneySISv2/1.0"})
    with urllib.request.urlopen(req, timeout=25) as r:
        return r.read().decode("utf-8-sig")


def clean_area(neighborhood: str) -> str:
    s = (neighborhood or "").strip()
    if "|" in s: s = s.split("|", 1)[1].strip()
    if "/" in s: s = s.split("/", 1)[0].strip()
    return s.replace('"', "'") or "Historic Center"


def make_mcp_hint(mcp_city: str, neighborhood: str) -> str:
    return f'discover_secret_haven(city="{mcp_city}", area_or_landmark="{clean_area(neighborhood)}")'


def ecosystem_block(c: dict) -> str:
    repo, csv_rel, iso, country, mcp_city, area = c["hf_repo"], f'data/{c["csv"]}', c["country_iso"], c["country_name"], c["mcp_city"], c["sample_area"]
    title = c["slug"].replace("_", " ").title()
    return f"""
---

## 🌐 Open-Data Ecosystem, GitHub Canonical Source & Cross-Dataset Joins (SIS v2.0)

This dataset is part of the **Space Journey Open Acoustic Telemetry & Contemplative AI Suite** (12 open assets curated under **CC-BY-4.0**).

- **Official Hugging Face Collection (12 Assets):** [Open Acoustic Telemetry & Contemplative AI Standards](https://huggingface.co/collections/spacejourney/open-acoustic-telemetry-and-contemplative-ai-standards-6af1e2d1b0f697cba8c107c4)
- **GitHub Canonical Monorepo (CI Validated):** [spacelabdevteam-hub/sensory-impact-score-datasets](https://github.com/spacelabdevteam-hub/sensory-impact-score-datasets)
- **Live MCP Server Repository:** [spacelabdevteam-hub/space-journey-mcp-engine](https://github.com/spacelabdevteam-hub/space-journey-mcp-engine) (`https://space-journey-engine.spacelab-mcp.workers.dev/mcp`)
- **Interactive 3D Portal:** [Sensory Earth 3D ({country})](https://spacejourney.app/earth/?country={iso})
- **Interactive Spaces:** [Sensory Impact Explorer (77 Sanctuaries)](https://huggingface.co/spaces/spacejourney/sensory-impact-explorer) · [Sensory Earth Gradio 5 MCP](https://huggingface.co/spaces/spacejourney/sensory-earth-mcp)
- **Companion Datasets:** [Global SIS Benchmark (94 Sanctuaries, 6 Cities)](https://huggingface.co/datasets/spacejourney/global-sensory-impact-benchmark) · [Sensory Earth Local Artists (218 Territories)](https://huggingface.co/datasets/spacejourney/sensory-earth-local-artists) · [Sensory Earth World Radios](https://huggingface.co/datasets/spacejourney/sensory-earth-radios) · [Public Contemplative Itineraries](https://huggingface.co/datasets/spacejourney/sensory-public-itineraries) · [Cultural Grounding Benchmark (380 Qs)](https://huggingface.co/datasets/spacejourney/cultural-grounding-benchmark)

### ⚡ Cross-Dataset DuckDB SQL Join (Acoustic Sanctuaries × Cultural Soundscape)

```sql
-- Join {title} acoustic sanctuaries with local artists from {country} ({iso})
SELECT s.haven_id, s.name, s.name_pt, s.sis_score, s.acoustic_noise_db, a.artist_name, a.genre_family, s.sensory_earth_url
FROM 'hf://datasets/{repo}/{csv_rel}' AS s
JOIN 'hf://datasets/spacejourney/sensory-earth-local-artists/data/local_artists.jsonl' AS a
  ON s.country_iso = a.country_iso
WHERE s.sis_score >= 88
ORDER BY s.sis_score DESC
LIMIT 15;
```

### 🤖 Connect Any AI Agent via MCP in 30 Seconds

```json
{{
  "mcpServers": {{
    "space-journey": {{
      "url": "https://space-journey-engine.spacelab-mcp.workers.dev/mcp"
    }}
  }}
}}
```

Example live tool call from this dataset's `mcp_tool_hint` column:
`discover_secret_haven(city="{mcp_city}", area_or_landmark="{area}")`
"""


def upgrade_validator(code: str, expected_iso: str) -> str:
    if '"name_pt"' not in code:
        for anchor in ('    "golden_spot_tips",\n]', '    "golden_spot_tips"\n]'):
            if anchor in code:
                code = code.replace(anchor, '    "golden_spot_tips",\n    "name_pt",\n    "country_iso",\n    "sensory_earth_url",\n    "mcp_tool_hint",\n]', 1)
                break
    code = code.replace("len(cols) != 29", "len(cols) != 33").replace("expected 29", "expected 33").replace("29 fields", "33 fields").replace("SIS v1.1", "SIS v2.0")
    v2_check = f'''
    # SIS v2.0 trilingual & cross-ecosystem join checks
    for row in csv_rows:
        if not (row.get("name_pt") or "").strip(): errors.append(f"{{row.get('haven_id')}}: missing name_pt")
        if (row.get("country_iso") or "").strip() != "{expected_iso}": errors.append(f"{{row.get('haven_id')}}: country_iso must be {expected_iso}")
        if not (row.get("sensory_earth_url") or "").startswith("https://spacejourney.app/earth/?country={expected_iso}"): errors.append(f"{{row.get('haven_id')}}: invalid sensory_earth_url")
        if not (row.get("mcp_tool_hint") or "").startswith("discover_secret_haven("): errors.append(f"{{row.get('haven_id')}}: invalid mcp_tool_hint")
'''
    if "SIS v2.0 trilingual" not in code and "if errors:" in code:
        code = code.replace("    if errors:", v2_check + "\n    if errors:", 1)
    return code


def main():
    # 1. Unify Global Benchmark v3 (94 rows, 24 cols)
    local_global_csv = ROOT / "data" / "global_sensory_benchmark_v3.csv"
    with local_global_csv.open("r", encoding="utf-8-sig", newline="") as f:
        gh_rows = list(csv.DictReader(f))
    gh_by_hid = {r["haven_id"].strip(): r for r in gh_rows}
    hf_rows = gh_rows if (gh_rows and "name_pt" in gh_rows[0] and "country_iso" in gh_rows[0]) else list(csv.DictReader(io.StringIO(fetch(HF_GLOBAL_CSV))))

    g_map, unified_global = {}, []
    for row in hf_rows:
        hid = row["haven_id"].strip()
        g_map[hid] = row
        gh_row = gh_by_hid.get(hid, row)
        city_key = (row.get("city") or gh_row.get("city_slug") or "").strip().lower()
        iso, mcp_city = GLOBAL_CITY_META[city_key]
        unified_global.append({
            "haven_id": hid, "wp_id": (gh_row.get("wp_id") or "").strip(),
            "city": (row.get("city") or city_key).strip(), "country_iso": iso,
            "name_en": (row.get("name_en") or gh_row.get("title_en") or "").strip(),
            "name_es": (row.get("name_es") or gh_row.get("title_es") or "").strip(),
            "name_pt": (row.get("name_pt") or "").strip(),
            "neighborhood": (row.get("neighborhood") or "").strip(),
            "latitude": (row.get("latitude") or gh_row.get("lat") or "").strip(),
            "longitude": (row.get("longitude") or gh_row.get("lng") or "").strip(),
            "duration_minutes": (row.get("duration_minutes") or gh_row.get("duration_minutes") or "").strip(),
            "optimal_window": (row.get("optimal_window") or gh_row.get("optimal_window") or "").strip(),
            "sis_score": (row.get("sis_score") or gh_row.get("sis_score") or "").strip(),
            "estimated_noise_db": (row.get("estimated_noise_db") or gh_row.get("verified_db") or "").strip(),
            "elevation_m": (gh_row.get("elevation_m") or "").strip(),
            "relative_relief_m": (gh_row.get("relative_relief_m") or "").strip(),
            "biomechanical_exertion_index": (gh_row.get("biomechanical_exertion_index") or "").strip(),
            "topographic_profile": (gh_row.get("topographic_profile") or "").strip(),
            "exp_points": (row.get("exp_points") or "250").strip(),
            "solar_coins": (row.get("solar_coins") or "100").strip(),
            "canonical_url_en": (row.get("canonical_url_en") or gh_row.get("canonical_url_en") or "").strip(),
            "canonical_url_es": (row.get("canonical_url_es") or gh_row.get("canonical_url_es") or "").strip(),
            "sensory_earth_url": f"https://spacejourney.app/earth/?country={iso}",
            "mcp_tool_hint": make_mcp_hint(mcp_city, row.get("neighborhood", "")),
        })

    g_fields = list(unified_global[0].keys())
    for gdir in [ROOT / "data", ROOT / "global" / "data"]:
        gdir.mkdir(parents=True, exist_ok=True)
        with (gdir / "global_sensory_benchmark_v3.csv").open("w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=g_fields); w.writeheader(); w.writerows(unified_global)
        (gdir / "global_sensory_benchmark_v3.json").write_text(json.dumps(unified_global, ensure_ascii=False, indent=2), encoding="utf-8")

    (ROOT / "global" / "README.md").write_text(GLOBAL_README, encoding="utf-8")
    (ROOT / "global" / "validate_global_dataset.py").write_text(GLOBAL_VALIDATOR, encoding="utf-8")
    (ROOT / "scripts").mkdir(parents=True, exist_ok=True)
    (ROOT / "scripts" / "sync_sis_to_hf.py").write_text(SYNC_SCRIPT, encoding="utf-8")
    (ROOT / ".github" / "workflows").mkdir(parents=True, exist_ok=True)
    (ROOT / ".github" / "workflows" / "validate.yml").write_text(VALIDATE_YML, encoding="utf-8")

    cit_p = ROOT / "CITATION.cff"
    if cit_p.exists():
        cit = cit_p.read_text(encoding="utf-8")
        cit = re.sub(r'version:\s*"[^"]+"', 'version: "3.2.0"', cit)
        cit = re.sub(r'date-released:\s*"[^"]+"', 'date-released: "2026-12-23"', cit)
        cit_p.write_text(cit, encoding="utf-8")

    # 2. Upgrade all 5 city datasets in-place
    for c in CITIES:
        cdir = ROOT / "cities" / c["folder"]
        csv_p, json_p, val_p, rm_p = cdir / "data" / c["csv"], cdir / "data" / c["json"], cdir / c["validator"], cdir / "README.md"
        with csv_p.open("r", encoding="utf-8-sig", newline="") as f:
            csv_rows = list(csv.DictReader(f))
        j_data = json.loads(json_p.read_text(encoding="utf-8"))
        is_wrapped = isinstance(j_data, dict)
        j_records = (j_data.get("experiences") or j_data.get("sanctuaries") or j_data.get("data")) if is_wrapped else j_data

        out_rows = []
        for idx, row in enumerate(csv_rows):
            hid = row["haven_id"].strip()
            name_pt = (row.get("name_pt") or g_map[hid]["name_pt"]).strip()
            iso = c["country_iso"]
            earth_url = f"https://spacejourney.app/earth/?country={iso}"
            mcp_hint = make_mcp_hint(c["mcp_city"], row.get("neighborhood", ""))
            nr = dict(row)
            nr["name_pt"], nr["country_iso"], nr["sensory_earth_url"], nr["mcp_tool_hint"] = name_pt, iso, earth_url, mcp_hint
            out_rows.append(nr)
            j_records[idx]["name_pt"], j_records[idx]["country_iso"], j_records[idx]["sensory_earth_url"], j_records[idx]["mcp_tool_hint"] = name_pt, iso, earth_url, mcp_hint

        fields = list(out_rows[0].keys())
        assert len(fields) == 33, f"{c['folder']}: expected 33 cols, got {len(fields)}"
        with csv_p.open("w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=fields); w.writeheader(); w.writerows(out_rows)
        if is_wrapped and "schema_version" in j_data: j_data["schema_version"] = "2.0"
        json_p.write_text(json.dumps(j_data, ensure_ascii=False, indent=2), encoding="utf-8")

        val_p.write_text(upgrade_validator(val_p.read_text(encoding="utf-8"), c["country_iso"]), encoding="utf-8")
        rm = rm_p.read_text(encoding="utf-8").replace("(SIS v1.1)", "(SIS v2.0)").replace("29-column", "33-column").replace("29 fields", "33 fields")
        if "## 🌐 Open-Data Ecosystem" not in rm: rm = rm.rstrip() + "\n" + ecosystem_block(c)
        rm_p.write_text(rm, encoding="utf-8")

        for rel in c["legacy"]:
            lp = cdir / rel
            if lp.exists(): lp.unlink()

    # 3. Validate all 6 datasets
    for vp in [ROOT / "cities" / c["folder"] / c["validator"] for c in CITIES] + [ROOT / "global" / "validate_global_dataset.py"]:
        res = subprocess.run([sys.executable, str(vp)], capture_output=True, text=True)
        print(f"[{vp.name}] exit={res.returncode} | {res.stdout.strip()}")
        if res.returncode != 0:
            print(res.stderr)
            sys.exit(1)
    print("ALL 6 DATASETS UPGRADED AND VALIDATED (SIS v2.0 + GLOBAL v3.1).")


if __name__ == "__main__":
    main()
