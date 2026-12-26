# Data Integrity & Security Policy

## Scope
This repository hosts open-access **CC-BY-4.0** environmental, acoustic, photic, and topographic urban benchmarks curated by **Space Journey Research Lab**.

## Integrity Guarantees
- Every commit to `main` is verified by automated zero-dependency schema validators (`Validate SIS v2.0 Datasets`), checking 33-column cross-city parity, WGS84 coordinate bounds, WHO acoustic compliance bounds, and ESA Copernicus DEM GLO-90 telemetry consistency.
- No personal data (PII), private user logs, or credentials are stored in this repository.

## Reporting Data Errors or Security Issues
- For factual, geospatial, or acoustic measurement corrections: open a GitHub Issue with the `haven_id` and supporting reference.
- For security or workflow concerns: email **spacelab.devteam@gmail.com** (response within 48 hours).
