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
task_ids: []
pretty_name: New York City Sensory Impact & Acoustic Heritage Dataset (SIS)
homepage: https://spacejourney.app/en/city/new-york-en/
configs:
- config_name: default
  data_files:
  - split: train
    path: data/new_york_sensory_impact_sis_v1.csv
tags:
- sensory-travel
- acoustic-comfort
- solarpunk
- new-york-heritage
- urban-wellbeing
- restorative-routes
- copernicus-dem
- 3d-gis
- geospatial
- smart-cities
- sustainability
- environment
- urban-planning
---

# 🌿 New York City Sensory Impact & Acoustic Heritage Dataset (SIS v2.0)

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/spacelabdevteam-hub/sensory-impact-score-datasets/blob/main/cities/05_new_york/explore_new_york_sensory_impact.ipynb)
[![Hugging Face Dataset](https://img.shields.io/badge/%F0%9F%A4%97%20Hugging%20Face-new--york--sensory--impact--dataset-FFD21E)](https://huggingface.co/datasets/spacejourney/new-york-sensory-impact-dataset)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.22756473.svg)](https://doi.org/10.5281/zenodo.22756473)
[![WHO Acoustic Guideline](https://img.shields.io/badge/WHO_Guideline-53_dB_Lden-006699)](https://spacejourney.app/standards/sensory-impact-score/)
[![Copernicus DEM](https://img.shields.io/badge/Elevation-ESA_Copernicus_DEM_GLO--90-10B981)](https://spacejourney.app/standards/sensory-impact-score/)
[![License: CC BY 4.0](https://img.shields.io/badge/License-CC_BY_4.0-10B981.svg)](https://creativecommons.org/licenses/by/4.0/)

**Principal Investigator & Author:** [Daniel Adolfo Duque Romero](https://spacejourney.app/)  
**Curated & Maintained by:** [Space Journey Studio](https://spacejourney.app/)  
**Open Science Archive:** [Zenodo (CERN Infrastructure) — DOI: 10.5281/zenodo.22756473](https://doi.org/10.5281/zenodo.22756473)  
**Hugging Face Hub Dataset:** [spacejourney/new-york-sensory-impact-dataset](https://huggingface.co/datasets/spacejourney/new-york-sensory-impact-dataset)  
**City Exploration Hub:** [New York City Contemplative Travel Guide](https://spacejourney.app/en/city/new-york-en/) *(also in [Español](https://spacejourney.app/ciudad/new-york/))*  
**Sensory Itinerary Planner:** [https://spacejourney.app/en/itinerary-planner/](https://spacejourney.app/en/itinerary-planner/)  
**Sensory Earth (3D Audio Globe):** [https://spacejourney.app/earth/](https://spacejourney.app/earth/)  
**Sensory Copilot (AI Guide):** [https://spacejourney.app/en/ai-journey-assistant/](https://spacejourney.app/en/ai-journey-assistant/)

---

## 📌 Dataset Summary

The **New York City Sensory Impact Dataset (SIS v2.0)** is an independent, open-access urban benchmark recording quantitative acoustic, luminous, crowd-density, and satellite elevation telemetry across **17 verified contemplative sanctuaries, pocket waterfall parks, indoor botanical atriums, cloisters, and skyline vantage points** in New York City, United States.

Aligned with the **Rome (`01_rome`)**, **Paris (`02_paris`)**, **London (`03_london`)**, and **Mexico City (`04_cdmx`)** open benchmarks, this catalog maps Manhattan and Brooklyn's vertical acoustic contrasts — from the `30 dB` medieval stone stillness of **The Met Cloisters** (`48.0 m` elevation) and **The Morgan Library** (`58.0 m`), to biophilic Midtown refuges such as the **Ford Foundation Atrium** (`35 dB`) and **Greenacre Park** (`45 dB`), and woodland sanctuaries like **Central Park's North Woods** (`42 dB`, SIS `97/100`) and **The Ramble** (`40 dB`).

- **Mean Sensory Impact Score (SIS):** `89.8 / 100`
- **Mean Ambient Acoustic Level:** `47.8 dB` *(median `45.0 dB`; includes `85 dB` aerial rotorcraft outlier `P-05` for full dynamic-range calibration)*
- **WHO Environmental Noise Compliance (`≤ 53 dB Lden`):** `12 / 17` sanctuaries (with early-morning / golden-hour mitigation windows for high-traffic riverfront and Midtown corridors)
- **Topographic Reference:** **ESA Copernicus DEM GLO-90** (`10.0 m` New York Harbor baseline; range `0.0 m` to `90.0 m`)

---

## 📊 Dataset Structure & Features

The dataset is published in canonical structured JSON (`data/new_york_sensory_impact_sis_v1.json`) and tabular CSV (`data/new_york_sensory_impact_sis_v1.csv`), with clean backwards-compatible mirrors (`data/new-york_sensory_dataset_v1.{csv,json}`) for legacy consumers.

| Feature | Type | Description | Example |
| :--- | :---: | :--- | :--- |
| `id` | string | Unique tier node identifier (`L` = Free Restorative, `S` = Secret Sanctuary, `P` = Curated Premium) | `"L-06"` |
| `haven_id` | string | Space Journey global registry identifier | `"NEW-3062"` |
| `wp_id` | int | Production CMS reference ID | `3062` |
| `name` | string | Verified English experience title | `"Central Park (North Woods) \| The hidden forest of Manhattan, NY"` |
| `name_es` | string | Verified Spanish experience title | `"Central Park (North Woods) \| El bosque oculto de Manhattan, NY"` |
| `category` | string | Curation tier (`Free Restorative`, `Secret Sanctuary`, `Curated Premium`) | `"Free Restorative"` |
| `city` | string | Metropolitan destination | `"New York City"` |
| `neighborhood` | string | NYC borough or historic district | `"Central Park (Upper West/Harlem border)"` |
| `latitude` | float | Decimal WGS84 latitude | `40.7972` |
| `longitude` | float | Decimal WGS84 longitude | `-73.9554` |
| `sis_score` | int | Continuous Sensory Impact Score (`0–100`, where `100` = peak restorative calm) | `97` |
| `acoustic_noise_db` | int | Ambient sound pressure level in A-weighted decibels (`dB`) | `42` |
| `golden_hour_window` | string | Optimal solar lighting & low-friction visiting window | `"07:30 - 09:30 EST/EDT"` |
| `light_level_lux` | int | Ambient luminous flux under optimal window (`Lux`) | `2100` |
| `light_atmosphere` | string | Qualitative photic signature of the space | `"Natural / Filtered"` |
| `duration_minutes` | int | Calibrated contemplative visit duration (minutes) | `31` |
| `ideal_season` | string | Recommended seasonal window | `"Autumn / Spring"` |
| `energy_cost_score` | int | Discrete physical exertion rating (`1` = Minimal/Flat, `5` = High fatigue) | `2` |
| `crowd_density_index` | float | Pedestrian congestion index (`0.00` = Solitary sanctuary, `1.00` = Acute crowding) | `0.09` |
| `elevation_m` | float | Satellite ground elevation above sea level (`m`, ESA Copernicus DEM GLO-90) | `39.0` |
| `city_baseline_m` | float | New York Harbor reference elevation (`10.0 m`) | `10.0` |
| `relative_relief_m` | float | Elevation delta vs. city baseline (`elevation_m - 10.0`) | `29.0` |
| `biomechanical_exertion_index` | float | Continuous topographic & duration exertion score $P_{\text{exertion}}$ (`5.0–95.0`) | `27.5` |
| `topographic_profile` | string | Walkability grade classification (`<2%`, `2–5%`, `>6%`) | `"Panoramic Hill Ascent (>6% grade)"` |
| `dem_source` | string | Digital Elevation Model attribution | `"ESA Copernicus DEM GLO-90"` |
| `canonical_url` | string | Verified live English sanctuary guide on Space Journey | `"https://spacejourney.app/en/experiencia/central-park-north-woods-the-hidden-forest-of-manhattan-ny/"` |
| `canonical_url_es` | string | Verified live Spanish sanctuary guide on Space Journey | `"https://spacejourney.app/experiencia/central-park-north-woods-bosque-oculto-manhattan/"` |
| `description` | string | Qualitative architectural and contemplative narrative | `"Just north of the 100th Street transverse, Manhattan's grid dissolves into glacial schist..."` |
| `golden_spot_tips` | string | Micro-location vantage point for optimal sensory stillness | `"Pause on the Huddlestone Arch stone bridge overlooking the Loch cascade..."` |

---

## 🏛️ Master Catalog: 17 Verified New York City Sanctuaries

### 🌿 Free Restorative (6 Nodes)
* **L-01 | [The High Line](https://spacejourney.app/en/experiencia/the-high-line-new-yorks-elevated-linear-garden/) (`55 dB` · SIS `91` · `5.0 m` DEM):** Reclaimed elevated rail viaduct woven with native perennial meadows and Hudson sunset corridors in Chelsea.
* **L-02 | [The Vessel](https://spacejourney.app/en/experiencia/the-vessel-urban-geometry-and-vertical-flow/) (`60 dB` · SIS `89` · `3.0 m` DEM):** Copper-clad geometric lattice in Hudson Yards calibrated for off-peak vertical architectural contemplation.
* **L-03 | [Staten Island Ferry](https://spacejourney.app/en/experiencia/staten-island-ferry-new-york-harbor-overlook/) (`65 dB` · SIS `85` · `3.0 m` DEM):** Open-water harbor crossing framing Lower Manhattan and Lady Liberty with ocean breeze detachment.
* **L-04 | [Little Island](https://spacejourney.app/en/experiencia/little-island-the-park-on-the-hudson/) (`50 dB` · SIS `89` · `0.0 m` DEM):** Sculptural concrete-tulip botanical park floating above the Hudson River piers.
* **L-05 | [Roosevelt Island Tramway](https://spacejourney.app/en/experiencia/roosevelt-island-tramway-city-flight-over-the-east-river/) (`45 dB` · SIS `93` · `29.0 m` DEM):** Suspended aerial cabin gliding quietly alongside the Queensboro Bridge into Roosevelt Island's riverside stillness.
* **L-06 | [Central Park (North Woods)](https://spacejourney.app/en/experiencia/central-park-north-woods-the-hidden-forest-of-manhattan-ny/) (`42 dB` · SIS `97` · `39.0 m` DEM):** 40-acre Adirondack-style woodland ravine with stone arches, cascading streams, and NYC's highest restorative SIS score.

### 🗝️ Secret Sanctuary (6 Nodes)
* **S-01 | [The Elevated Acre](https://spacejourney.app/en/experiencia/the-elevated-acre-the-secret-garden-of-wall-street/) (`40 dB` · SIS `91` · `69.0 m` DEM):** Hidden one-acre meadow and amphitheater perched above Water Street in the Financial District.
* **S-02 | [The Morgan Library](https://spacejourney.app/en/experiencia/the-morgan-library-the-knowledge-bunker-in-new-york/) (`30 dB` · SIS `91` · `58.0 m` DEM):** Three-tier walnut-and-marble Renaissance library and Renzo Piano glass atrium offering `30 dB` indoor acoustic stillness.
* **S-03 | [Greenacre Park](https://spacejourney.app/en/experiencia/greenacre-park-midtowns-hidden-waterfall/) (`45 dB` · SIS `90` · `31.0 m` DEM):** Midtown East pocket park engineered with a 25-foot granite waterfall that masks street traffic via acoustic water resonance.
* **S-04 | [Brooklyn Heights Promenade](https://spacejourney.app/en/experiencia/brooklyn-heights-promenade-the-city-balcony/) (`50 dB` · SIS `89` · `35.0 m` DEM):** Cantilevered residential terrace framing the Lower Manhattan skyline across the East River at golden hour.
* **S-05 | [The Ramble](https://spacejourney.app/en/experiencia/the-ramble-the-secret-forest-of-central-park/) (`40 dB` · SIS `91` · `20.0 m` DEM):** Winding 36-acre wooded labyrinth inside Central Park designed by Olmsted & Vaux for birdsong and visual seclusion.
* **S-06 | [Ford Foundation Atrium](https://spacejourney.app/en/experiencia/ford-foundation-atrium-jungle-under-glass/) (`35 dB` · SIS `91` · `52.0 m` DEM):** Twelve-story glass-enclosed subtropical forest and reflecting pool steps from Tudor City and the UN.

### ✨ Curated Premium (5 Nodes)
* **P-01 | [Summit One Vanderbilt](https://spacejourney.app/en/experiencia/summit-one-vanderbilt-new-york-dive-into-the-clouds/) (`45 dB` · SIS `90` · `90.0 m` DEM):** Mirrored sky-level light refraction gallery tuned for late-afternoon cloud immersion above Midtown.
* **P-02 | [The Met Cloisters](https://spacejourney.app/en/experiencia/the-met-cloisters-new-york-medieval-mystique-on-the-hudson/) (`30 dB` · SIS `91` · `48.0 m` DEM):** Reconstructed European medieval cloisters and herb gardens high above the Hudson in Fort Tryon Park (`30 dB`).
* **P-03 | [Le Pavillon](https://spacejourney.app/en/experiencia/le-pavillon-new-york-daniel-bouluds-edible-garden/) (`55 dB` · SIS `88` · `90.0 m` DEM):** Biophilic dining sanctuary framed by black olive trees and Grand Central views inside One Vanderbilt.
* **P-04 | [Guggenheim Museum](https://spacejourney.app/en/experiencia/guggenheim-museum-new-york-the-spiral-of-modern-art/) (`40 dB` · SIS `91` · `45.0 m` DEM):** Frank Lloyd Wright's continuous oculus-lit spiral rotunda experienced during quiet opening hours on Museum Mile.
* **P-05 | [Helicopter Tour New York](https://spacejourney.app/en/experiencia/helicopter-tour-new-york-the-skyline-oracle/) (`85 dB` · SIS `80` · `0.0 m` DEM):** High-altitude urban-detachment flight included as the dataset's aerial acoustic upper-bound calibration node.

---

## 🔬 Methodology: SIS & ESA Copernicus DEM GLO-90

The **Sensory Impact Score (SIS)** evaluates restorative urban quality on a continuous `0–100` scale:

$$\text{SIS} = 100 - \left( 0.35 \cdot P_{\text{noise}}(dB) + 0.30 \cdot P_{\text{crowd}}(\rho) + 0.20 \cdot P_{\text{exertion}}(E) - 0.15 \cdot B_{\text{light}}(\text{lx}, \theta_{\odot}) \right)$$

Where:
* **$P_{\text{noise}}(dB)$ (Weight: 35%):** Acoustic sound pressure anchored against the **World Health Organization (WHO) 53 dB Lden** environmental guideline (`≤ 40 dB` = Deep Restorative Sanctuary, `41–53 dB` = Contemplation Zone, `> 53 dB` = High-Energy Corridor mitigated by off-peak windows).
* **$P_{\text{crowd}}(\rho)$ (Weight: 30%):** Pedestrian congestion index (`0.00` = solitary stillness to `1.00` = mass crowding).
* **$P_{\text{exertion}}(E)$ (Weight: 20%):** Biomechanical exertion index computed deterministically from **ESA Copernicus DEM GLO-90** elevation (`elevation_m`), New York Harbor's baseline (`10.0 m`), and visit duration:
  $$P_{\text{exertion}} = \operatorname{clip}\!\left(\min\!\left(|\Delta h| \cdot 0.8,\; 60\right) + \min\!\left(\frac{\text{duration}_{\min}}{180} \cdot 25,\; 35\right),\; 5.0,\; 95.0\right)$$
* **$B_{\text{light}}(\text{lx}, \theta_{\odot})$ (Weight: 15%):** Photic harmony bonus rewarding glare-free golden hour, forest canopy, and architectural skylight irradiance (`1,450–3,200 Lux`).

---

## 💻 Quickstart & Reproducibility

### 1. Interactive Google Colab (One-Click Live Execution)
[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/spacelabdevteam-hub/sensory-impact-score-datasets/blob/main/cities/05_new_york/explore_new_york_sensory_impact.ipynb)

### 2. Hugging Face (`datasets` library)
```python
from datasets import load_dataset

dataset = load_dataset("spacejourney/new-york-sensory-impact-dataset")
df = dataset["train"].to_pandas()
print(df[["id", "name", "sis_score", "acoustic_noise_db", "elevation_m"]].head())
```

### 3. Python (Pandas — Direct GitHub Mirror)
```python
import pandas as pd

url = "https://raw.githubusercontent.com/spacelabdevteam-hub/sensory-impact-score-datasets/main/cities/05_new_york/data/new_york_sensory_impact_sis_v1.csv"
df = pd.read_csv(url)

# Filter Deep Restorative Sanctuaries (Acoustic Noise <= 40 dB)
quiet_nyc = df[df["acoustic_noise_db"] <= 40]
print(quiet_nyc[["id", "name", "acoustic_noise_db", "sis_score", "elevation_m"]])
```

### 4. DuckDB (Serverless SQL via Hugging Face Hub)
```sql
SELECT id, name, category, sis_score, acoustic_noise_db, elevation_m, golden_hour_window
FROM 'hf://datasets/spacejourney/new-york-sensory-impact-dataset/data/new_york_sensory_impact_sis_v1.csv'
ORDER BY sis_score DESC, acoustic_noise_db ASC;
```

### 5. Automated Schema & Scientific Validation (Zero Dependencies)
```bash
python cities/05_new_york/validate_new_york_dataset.py
```

---

## 🌐 Project Ecosystem & Live Implementations

* **New York City Guide (English):** [https://spacejourney.app/en/city/new-york-en/](https://spacejourney.app/en/city/new-york-en/) *(also in [Español](https://spacejourney.app/ciudad/new-york/))*
* **Global Sensory Itinerary Planner:** [https://spacejourney.app/en/itinerary-planner/](https://spacejourney.app/en/itinerary-planner/)
* **Sensory Earth (3D Audio & Atmosphere Globe):** [https://spacejourney.app/earth/](https://spacejourney.app/earth/)
* **Sensory Copilot (AI Guide):** [https://spacejourney.app/en/ai-journey-assistant/](https://spacejourney.app/en/ai-journey-assistant/)
* **Open Science Archive (CERN Zenodo):** [https://doi.org/10.5281/zenodo.22756473](https://doi.org/10.5281/zenodo.22756473)
* **Machine-Readable AI Manifest:** [https://spacejourney.app/llms.txt](https://spacejourney.app/llms.txt)
* **Verified Remote MCP Connector (Glama):** [Space Journey MCP on Glama](https://glama.ai/mcp/connectors/dev.workers.spacelab-mcp.space-journey-engine/space-journey)
* **Official Website:** [https://spacejourney.app/](https://spacejourney.app/)

---

## 📜 Academic Citation & Attribution (BibTeX)

If you use the New York City SIS dataset or methodology in academic research, open urban mobility tools, or AI evaluation benchmarks, please cite:

```bibtex
@dataset{duque_romero_2026_zenodo_22756473,
  author       = {Duque Romero, Daniel Adolfo and {Space Journey Studio}},
  title        = {New York City Sensory Impact & Acoustic Heritage Dataset (SIS v2.0)},
  year         = {2026},
  month        = dec,
  publisher    = {Zenodo},
  version      = {1.1.0},
  doi          = {10.5281/zenodo.22756473},
  url          = {https://doi.org/10.5281/zenodo.22756473}
}
```

Or cite the Hugging Face Hub repository:

```bibtex
@misc{spacejourney_new_york_hf_2026,
  author       = {Duque Romero, Daniel Adolfo},
  title        = {New York City Sensory Impact & Acoustic Heritage Dataset (SIS v2.0)},
  year         = {2026},
  publisher    = {Hugging Face},
  howpublished = {\url{https://huggingface.co/datasets/spacejourney/new-york-sensory-impact-dataset}}
}
```

---

## 🌐 Open-Data Ecosystem, GitHub Canonical Source & Cross-Dataset Joins (SIS v2.0)

This dataset is part of the **Space Journey Open Acoustic Telemetry & Contemplative AI Suite** (12 open assets curated under **CC-BY-4.0**).

- **Official Hugging Face Collection (12 Assets):** [Open Acoustic Telemetry & Contemplative AI Standards](https://huggingface.co/collections/spacejourney/open-acoustic-telemetry-and-contemplative-ai-standards-6af1e2d1b0f697cba8c107c4)
- **GitHub Canonical Monorepo (CI Validated):** [spacelabdevteam-hub/sensory-impact-score-datasets](https://github.com/spacelabdevteam-hub/sensory-impact-score-datasets)
- **Live MCP Server Repository:** [spacelabdevteam-hub/space-journey-mcp-engine](https://github.com/spacelabdevteam-hub/space-journey-mcp-engine) (`https://space-journey-engine.spacelab-mcp.workers.dev/mcp`)
- **Interactive 3D Portal:** [Sensory Earth 3D (United States)](https://spacejourney.app/earth/?country=US)
- **Interactive Spaces:** [Sensory Impact Explorer (77 Sanctuaries)](https://huggingface.co/spaces/spacejourney/sensory-impact-explorer) · [Sensory Earth Gradio 5 MCP](https://huggingface.co/spaces/spacejourney/sensory-earth-mcp)
- **Companion Datasets:** [Global SIS Benchmark (94 Sanctuaries, 6 Cities)](https://huggingface.co/datasets/spacejourney/global-sensory-impact-benchmark) · [Sensory Earth Local Artists (218 Territories)](https://huggingface.co/datasets/spacejourney/sensory-earth-local-artists) · [Sensory Earth World Radios](https://huggingface.co/datasets/spacejourney/sensory-earth-radios) · [Public Contemplative Itineraries](https://huggingface.co/datasets/spacejourney/sensory-public-itineraries) · [Cultural Grounding Benchmark (380 Qs)](https://huggingface.co/datasets/spacejourney/cultural-grounding-benchmark)

### ⚡ Cross-Dataset DuckDB SQL Join (Acoustic Sanctuaries × Cultural Soundscape)

```sql
-- Join New York acoustic sanctuaries with local artists from United States (US)
SELECT s.haven_id, s.name, s.name_pt, s.sis_score, s.acoustic_noise_db, a.artist_name, a.genre_family, s.sensory_earth_url
FROM 'hf://datasets/spacejourney/new-york-sensory-impact-dataset/data/new_york_sensory_impact_sis_v1.csv' AS s
JOIN 'hf://datasets/spacejourney/sensory-earth-local-artists/data/local_artists.jsonl' AS a
  ON s.country_iso = a.country_iso
WHERE s.sis_score >= 88
ORDER BY s.sis_score DESC
LIMIT 15;
```

### 🤖 Connect Any AI Agent via MCP in 30 Seconds

```json
{
  "mcpServers": {
    "space-journey": {
      "url": "https://space-journey-engine.spacelab-mcp.workers.dev/mcp"
    }
  }
}
```

Example live tool call from this dataset's `mcp_tool_hint` column:
`discover_secret_haven(city="new-york", area_or_landmark="Central Park")`
