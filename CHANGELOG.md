# Changelog

All notable changes to the **Space Journey Open Sensory Impact Score (SIS) Urban Benchmark Datasets** are documented in this file.

## [2.0.0] - 2026-12-23
### Added
- Upgraded all 5 flagship city benchmarks (Rome, Paris, London, Mexico City, New York) from 29 to **33 columns (SIS v2.0)** with `name_pt` (full EN/ES/PT parity), `country_iso` (DuckDB SQL join key to Sensory Earth), `sensory_earth_url`, and `mcp_tool_hint`.
- Unified `global_sensory_benchmark_v3.csv` to **94 sanctuaries × 24 columns** across 6 cities (including Miami), combining trilingual metadata with ESA Copernicus DEM GLO-90 elevation telemetry.
- Added `global/validate_global_dataset.py`, `scripts/upgrade_sis_v2.py`, and safe monthly Hugging Face Hub synchronization (`scripts/sync_sis_to_hf.py`).
- Added explicit Hugging Face YAML `configs:` enabling live Apache Parquet Viewer, Search, Filter, and Statistics on `spacejourney/global-sensory-impact-benchmark`.

### Removed
- Removed legacy duplicate v1 CSV/JSON files from Paris, London, CDMX, and New York folders for clean `load_dataset()` consumption.

## [1.1.0] - 2026-12-10
### Added
- Standardized 29-column schema across Rome, Paris, London, CDMX, and New York with ESA Copernicus DEM GLO-90 relief metrics and zero-dependency CI validators.
- Archived methodology and pilot study at CERN Zenodo (`10.5281/zenodo.22756473`).
