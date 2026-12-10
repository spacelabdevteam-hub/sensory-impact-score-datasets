# Contributing to Space Journey Open Sensory Impact Datasets

Thank you for helping expand open, reproducible acoustic, photic, and topographic urban benchmarks under **FAIR data principles** and **CC-BY-4.0**.

## 1. Scientific & Schema Integrity Rules
Every city benchmark follows the **Sensory Impact Score (SIS v1.1)** specification ([`/standards/sensory-impact-score/`](https://spacejourney.app/standards/sensory-impact-score/) · [CERN Zenodo DOI `10.5281/zenodo.22756473`](https://doi.org/10.5281/zenodo.22756473)):

1. **Exact CSV & JSON Parity:** Both `data/<city>_sensory_impact_sis_v1.csv` and `.json` must share identical row counts, ordering, and the 29 canonical SIS v1.1 fields.
2. **WGS84 & ESA Copernicus DEM GLO-90 Verification:** Coordinates must fall inside the metropolitan bounding box, and `relative_relief_m` / `biomechanical_exertion_index` must satisfy the deterministic SIS exertion formula.
3. **Acoustic & Photic Grounding:** Ambient decibel measurements are benchmarked against the **WHO 53 dB Lden** environmental noise guideline (`15–90 dB`).
4. **Clean UTF-8 & Zero PII:** No HTML entities, mojibake, personal data, private emails, or API credentials.

## 2. Running Zero-Dependency Validators Locally
Before opening a Pull Request, run the relevant zero-dependency Python validator:

```bash
python cities/03_london/validate_london_dataset.py
python cities/05_new_york/validate_new_york_dataset.py
```

## 3. Licensing & Attribution
All dataset contributions are licensed under **Creative Commons Attribution 4.0 International (CC-BY-4.0)** (see [LICENSE](./LICENSE)). Open-source validation scripts and notebooks are usable under the same open attribution terms.

## 4. Scientific Peer Review & Discussion
Propose new cities, acoustic calibration refinements, or methodology feedback in [GitHub Discussion #5](https://github.com/spacelabdevteam-hub/space-journey-mcp-engine/discussions/5).
