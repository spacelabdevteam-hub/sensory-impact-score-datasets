---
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
