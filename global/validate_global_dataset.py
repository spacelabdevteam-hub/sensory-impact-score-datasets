#!/usr/bin/env python3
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
