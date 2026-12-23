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
pretty_name: Paris Sensory Impact & Acoustic Heritage Dataset (SIS)
homepage: https://spacejourney.app/en/city/paris-en/
configs:
- config_name: default
  data_files:
  - split: train
    path: data/paris_sensory_impact_sis_v1.csv
tags:
- sensory-travel
- acoustic-comfort
- solarpunk
- paris-heritage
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

# 🌿 Paris Sensory Impact & Acoustic Heritage Dataset (SIS v2.0)

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/spacelabdevteam-hub/sensory-impact-score-datasets/blob/main/cities/02_paris/explore_paris_sensory_impact.ipynb)
[![Hugging Face Dataset](https://img.shields.io/badge/%F0%9F%A4%97%20Hugging%20Face-paris--sensory--impact--dataset-FFD21E)](https://huggingface.co/datasets/spacejourney/paris-sensory-impact-dataset)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.22756473.svg)](https://doi.org/10.5281/zenodo.22756473)
[![WHO Acoustic Guideline](https://img.shields.io/badge/WHO_Guideline-53_dB_Lden-006699)](https://spacejourney.app/standards/sensory-impact-score/)
[![Copernicus DEM](https://img.shields.io/badge/Elevation-ESA_Copernicus_DEM_GLO--90-10B981)](https://spacejourney.app/standards/sensory-impact-score/)
[![License: CC BY 4.0](https://img.shields.io/badge/License-CC_BY_4.0-10B981.svg)](https://creativecommons.org/licenses/by/4.0/)

**Principal Investigator & Author:** [Daniel Adolfo Duque Romero](https://spacejourney.app/)  
**Curated & Maintained by:** [Space Journey Studio](https://spacejourney.app/)  
**Open Science Archive:** [Zenodo (CERN Infrastructure) — DOI: 10.5281/zenodo.22756473](https://doi.org/10.5281/zenodo.22756473)  
**Hugging Face Hub Dataset:** [spacejourney/paris-sensory-impact-dataset](https://huggingface.co/datasets/spacejourney/paris-sensory-impact-dataset)  
**City Exploration Hub:** [Paris Contemplative Travel Guide](https://spacejourney.app/en/city/paris-en/) *(also in [Español](https://spacejourney.app/ciudad/paris/))*  
**Sensory Itinerary Planner:** [https://spacejourney.app/en/itinerary-planner/](https://spacejourney.app/en/itinerary-planner/)  
**Sensory Earth (3D Audio Globe):** [https://spacejourney.app/earth/](https://spacejourney.app/earth/)  
**Sensory Copilot (AI Guide):** [https://spacejourney.app/en/ai-journey-assistant/](https://spacejourney.app/en/ai-journey-assistant/)

---

## 📌 Dataset Summary

The **Paris Sensory Impact Dataset (SIS v2.0)** is an independent, open-access urban benchmark recording quantitative acoustic, luminous, crowd-density, and satellite elevation telemetry across **15 verified contemplative sanctuaries, cultural landmarks, and urban nature refuges** in Paris, France.

Aligned with the **Rome (`01_rome`)**, **London (`03_london`)**, **Mexico City (`04_cdmx`)**, and **New York City (`05_new_york`)** open benchmarks, this catalog maps Paris's acoustic and topographic contrasts across the Seine basin — from the `15–20 dB` subterranean and stained-glass stillness of the **Paris Catacombs** and **Sainte-Chapelle**, to biophilic elevated corridors like the **Promenade Plantée** (`35 dB`, SIS `97/100`) and hill sanctuaries such as **Parc des Buttes-Chaumont** (`95.0 m` elevation).

- **Mean Sensory Impact Score (SIS):** `91.7 / 100`
- **Mean Ambient Acoustic Level:** `36.9 dB`
- **WHO Environmental Noise Compliance (`≤ 53 dB Lden`):** `14 / 15` sanctuaries (with dawn/twilight mitigation windows for high-traffic corridors)
- **Topographic Reference:** **ESA Copernicus DEM GLO-90** (`35.0 m` baseline; range `26.0 m` to `95.0 m`)

---

## 📊 Dataset Structure & Features

The dataset is published in canonical structured JSON (`data/paris_sensory_impact_sis_v1.json`) and tabular CSV (`data/paris_sensory_impact_sis_v1.csv`), with backwards-compatible mirrors (`data/paris_sensory_dataset_v1.{csv,json}`) for legacy consumers.

| Feature | Type | Description | Example |
| :--- | :---: | :--- | :--- |
| `id` | string | Unique tier node identifier (`L` = Free Restorative, `S` = Secret Sanctuary, `P` = Curated Premium) | `"L-02"` |
| `haven_id` | string | Space Journey global registry identifier | `"PAR-3150"` |
| `wp_id` | int | Production CMS reference ID | `3150` |
| `name` | string | Verified English experience title | `"Promenade Plantée: The elevated garden of Paris"` |
| `name_es` | string | Verified Spanish experience title | `"Promenade Plantée: El jardín elevado de París"` |
| `category` | string | Curation tier (`Free Restorative`, `Secret Sanctuary`, `Curated Premium`) | `"Free Restorative"` |
| `city` | string | Metropolitan destination | `"Paris"` |
| `neighborhood` | string | Urban district or historic quarter | `"Bastille / 12ème Arrondissement"` |
| `latitude` | float | Decimal WGS84 latitude | `48.8517` |
| `longitude` | float | Decimal WGS84 longitude | `2.3705` |
| `sis_score` | int | Continuous Sensory Impact Score (`0–100`, where `100` = peak restorative calm) | `97` |
| `acoustic_noise_db` | int | Ambient sound pressure level in A-weighted decibels (`dB`) | `35` |
| `golden_hour_window` | string | Optimal solar lighting & low-friction visiting window | `"09:30 - 17:30 CET/CEST"` |
| `light_level_lux` | int | Ambient luminous flux under optimal window (`Lux`) | `2100` |
| `light_atmosphere` | string | Qualitative photic signature of the space | `"Overhead light filtered by dense vegetation"` |
| `duration_minutes` | int | Calibrated contemplative visit duration (minutes) | `90` |
| `ideal_season` | string | Recommended seasonal window | `"All year"` |
| `energy_cost_score` | int | Discrete physical exertion rating (`1` = Minimal/Flat, `5` = High fatigue) | `2` |
| `crowd_density_index` | float | Pedestrian congestion index (`0.00` = Solitary sanctuary, `1.00` = Acute crowding) | `0.05` |
| `elevation_m` | float | Satellite ground elevation above sea level (`m`, ESA Copernicus DEM GLO-90) | `39.0` |
| `city_baseline_m` | float | Metropolitan reference elevation (`35.0 m`) | `35.0` |
| `relative_relief_m` | float | Elevation delta vs. city baseline (`elevation_m - 35.0`) | `4.0` |
| `biomechanical_exertion_index` | float | Continuous topographic & duration exertion score $P_{\text{exertion}}$ (`5.0–95.0`) | `15.7` |
| `topographic_profile` | string | Walkability grade classification (`<2%`, `2–5%`, `>6%`) | `"Flat Contemplative Promenade (<2% grade)"` |
| `dem_source` | string | Digital Elevation Model attribution | `"ESA Copernicus DEM GLO-90"` |
| `canonical_url` | string | Verified live English sanctuary guide on Space Journey | `"https://spacejourney.app/en/experiencia/promenade-plantee-the-elevated-garden-of-paris/"` |
| `canonical_url_es` | string | Verified live Spanish sanctuary guide on Space Journey | `"https://spacejourney.app/experiencia/promenade-plantee-el-jardin-elevado-de-paris/"` |
| `description` | string | Qualitative architectural and contemplative narrative | `"The Promenade Plantée is a masterpiece of visionary urbanism and the absolute precursor ..."` |
| `golden_spot_tips` | string | Micro-location vantage point for optimal sensory stillness | `"The central axis on Avenue Ledru-Rollin. From this bridge, you will have the perfect ali..."` |

---

## 🏛️ Master Catalog: 15 Verified Paris Sanctuaries

### 🌿 Free Restorative (5 Nodes)
* **L-01 | [Parc des Buttes-Chaumont](https://spacejourney.app/en/experiencia/parc-des-buttes-chaumont-the-temple-over-the-abyss/) (`35 dB` · SIS `91` · `95.0 m` DEM):** The Parc des Buttes-Chaumont is a lesson in urban resilience.
* **L-02 | [Promenade Plantée](https://spacejourney.app/en/experiencia/promenade-plantee-the-elevated-garden-of-paris/) (`35 dB` · SIS `97` · `39.0 m` DEM):** The Promenade Plantée is a masterpiece of visionary urbanism and the absolute precursor of the solarpunk concept.
* **L-03 | [Jardin du Luxembourg](https://spacejourney.app/en/experiencia/jardin-du-luxembourg-the-elegance-of-the-latin-quarter/) (`40 dB` · SIS `94` · `51.0 m` DEM):** The Jardin du Luxembourg is the elegant heart of the Rive Gauche.
* **L-04 | [Square du Vert-Galant](https://spacejourney.app/en/experiencia/square-du-vert-galant-the-bow-of-the-ile-de-la-cite/) (`45 dB` · SIS `90` · `26.0 m` DEM):** The Square du Vert-Galant is an emerald triangle that floats over the Seine, marking the exact point where medieval Paris was born.
* **L-05 | [Canal Saint-Martin](https://spacejourney.app/en/experiencia/canal-saint-martin-the-bohemian-artery-of-paris/) (`50 dB` · SIS `92` · `44.0 m` DEM):** The Canal Saint-Martin is the bohemian artery that runs through the northeast of Paris, a labyrinth of water and iron that narrates the city's...

### 🗝️ Secret Sanctuary (5 Nodes)
* **S-01 | [Arènes de Lutèce](https://spacejourney.app/en/experiencia/arenes-de-lutece-the-echo-of-roman-gaul/) (`35 dB` · SIS `94` · `52.0 m` DEM):** The Arènes de Lutèce are the vibrant echo of ancient Roman Gaul in the 21st century.
* **S-02 | [Victor Hugo's Maison](https://spacejourney.app/en/experiencia/victor-hugos-maison-the-soul-of-the-place-des-vosges/) (`30 dB` · SIS `94` · `41.0 m` DEM):** The Maison de Victor Hugo is not a conventional museum; It is a three-dimensional manifesto of romantic genius.
* **S-03 | [Musée de la Vie Romantique](https://spacejourney.app/en/experiencia/musee-de-la-vie-romantique-the-garden-of-ideas/) (`28 dB` · SIS `91` · `65.0 m` DEM):** The Musée de la Vie Romantique is a space-time anomaly in the vibrant Pigalle neighborhood.
* **S-04 | [Passage des Panoramas](https://spacejourney.app/en/experiencia/passage-des-panoramas-the-glass-and-seal-labyrinth/) (`40 dB` · SIS `94` · `48.0 m` DEM):** The Passage des Panoramas is an ode to permanence.
* **S-05 | [Eiffel Tower](https://spacejourney.app/en/experiencia/eiffel-tower-the-trocadero-viewpoint/) (`65 dB` · SIS `85` · `64.0 m` DEM):** The Trocadéro is not a place to look, it is a place to contemplate scale.

### ✨ Curated Premium (5 Nodes)
* **P-01 | [Paris Catacombs](https://spacejourney.app/en/experiencia/paris-catacombs-the-empire-of-death/) (`15 dB` · SIS `91` · `65.0 m` DEM):** The Paris Catacombs represent the deepest stratum of the urban psyche.
* **P-02 | [Opéra Garnier](https://spacejourney.app/en/experiencia/opera-garnier-the-palace-of-music-and-gold-in-paris/) (`40 dB` · SIS `91` · `51.0 m` DEM):** The Palais Garnier is a temple dedicated to beauty and excess.
* **P-03 | [Musée d'Orsay](https://spacejourney.app/en/experiencia/musee-dorsay-impressionism-in-the-old-station/) (`45 dB` · SIS `90` · `51.0 m` DEM):** The Musée d'Orsay is the living testimony of the Solarpunk transformation: the reconversion of a mass transportation infrastructure into a refuge for...
* **P-04 | [Dinner on the Seine](https://spacejourney.app/en/experiencia/dinner-on-the-seine-the-glass-and-lights-cruise-in-paris/) (`30 dB` · SIS `91` · `31.0 m` DEM):** The Seine is the circulatory system of Paris.
* **P-05 | [Sainte-Chapelle](https://spacejourney.app/en/experiencia/sainte-chapelle-the-medieval-reliquary-of-light/) (`20 dB` · SIS `91` · `49.0 m` DEM):** The Sainte-Chapelle is the dream come true of the radiant Gothic.

---

## 🔬 Methodology: SIS & ESA Copernicus DEM GLO-90

The **Sensory Impact Score (SIS)** evaluates restorative urban quality on a continuous `0–100` scale:

$$\text{SIS} = 100 - \left( 0.35 \cdot P_{\text{noise}}(dB) + 0.30 \cdot P_{\text{crowd}}(\rho) + 0.20 \cdot P_{\text{exertion}}(E) - 0.15 \cdot B_{\text{light}}(\text{lx}, \theta_{\odot}) \right)$$

Where:
* **$P_{\text{noise}}(dB)$ (Weight: 35%):** Acoustic sound pressure anchored against the **World Health Organization (WHO) 53 dB Lden** environmental guideline (`≤ 40 dB` = Deep Restorative Sanctuary, `41–53 dB` = Contemplation Zone, `> 53 dB` = Urban Corridor mitigated by off-peak windows).
* **$P_{\text{crowd}}(\rho)$ (Weight: 30%):** Pedestrian congestion index (`0.00` = solitary stillness to `1.00` = mass crowding).
* **$P_{\text{exertion}}(E)$ (Weight: 20%):** Biomechanical exertion index computed deterministically from **ESA Copernicus DEM GLO-90** elevation (`elevation_m`), metropolitan baseline (`35.0 m`), and visit duration:
  $$P_{\text{exertion}} = \operatorname{clip}\!\left(\min\!\left(|\Delta h| \cdot 0.8,\; 60\right) + \min\!\left(\frac{\text{duration}_{\min}}{180} \cdot 25,\; 35\right),\; 5.0,\; 95.0\right)$$
* **$B_{\text{light}}(\text{lx}, \theta_{\odot})$ (Weight: 15%):** Photic harmony bonus rewarding glare-free golden hour and architectural skylight irradiance.

---

## 💻 Quickstart & Reproducibility

### 1. Interactive Google Colab (One-Click Live Execution)
[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/spacelabdevteam-hub/sensory-impact-score-datasets/blob/main/cities/02_paris/explore_paris_sensory_impact.ipynb)

### 2. Hugging Face (`datasets` library)
```python
from datasets import load_dataset

dataset = load_dataset("spacejourney/paris-sensory-impact-dataset")
df = dataset["train"].to_pandas()
print(df[["id", "name", "sis_score", "acoustic_noise_db", "elevation_m"]].head())
```

### 3. Python (Pandas — Direct GitHub Mirror)
```python
import pandas as pd

url = "https://raw.githubusercontent.com/spacelabdevteam-hub/sensory-impact-score-datasets/main/cities/02_paris/data/paris_sensory_impact_sis_v1.csv"
df = pd.read_csv(url)
quiet = df[df["acoustic_noise_db"] <= 40]
print(quiet[["id", "name", "acoustic_noise_db", "sis_score", "elevation_m"]])
```

### 4. DuckDB (Serverless SQL via Hugging Face Hub)
```sql
SELECT id, name, category, sis_score, acoustic_noise_db, elevation_m, golden_hour_window
FROM 'hf://datasets/spacejourney/paris-sensory-impact-dataset/data/paris_sensory_impact_sis_v1.csv'
ORDER BY sis_score DESC, acoustic_noise_db ASC;
```

### 5. Automated Schema & Scientific Validation (Zero Dependencies)
```bash
python cities/02_paris/validate_paris_dataset.py
```

---

## 🌐 Project Ecosystem & Entity Grounding (AEO / FAIR)

* **Paris City Guide (English):** [https://spacejourney.app/en/city/paris-en/](https://spacejourney.app/en/city/paris-en/) *(also in [Español](https://spacejourney.app/ciudad/paris/))*
* **Global Sensory Itinerary Planner:** [https://spacejourney.app/en/itinerary-planner/](https://spacejourney.app/en/itinerary-planner/)
* **Sensory Earth (3D Audio & Atmosphere Globe):** [https://spacejourney.app/earth/](https://spacejourney.app/earth/)
* **Sensory Copilot (AI Guide):** [https://spacejourney.app/en/ai-journey-assistant/](https://spacejourney.app/en/ai-journey-assistant/)
* **Open Science Archive (CERN Zenodo):** [https://doi.org/10.5281/zenodo.22756473](https://doi.org/10.5281/zenodo.22756473)
* **Machine-Readable AI Manifest:** [https://spacejourney.app/llms.txt](https://spacejourney.app/llms.txt)
* **Verified Remote MCP Connector (Glama):** [Space Journey MCP on Glama](https://glama.ai/mcp/connectors/dev.workers.spacelab-mcp.space-journey-engine/space-journey)
* **Official Website:** [https://spacejourney.app/](https://spacejourney.app/)

---

## 📜 Academic Citation & Attribution (BibTeX)

```bibtex
@dataset{duque_romero_2026_zenodo_22756473,
  author       = {Duque Romero, Daniel Adolfo and {Space Journey Studio}},
  title        = {Paris Sensory Impact & Acoustic Heritage Dataset (SIS v2.0)},
  year         = {2026},
  month        = dec,
  publisher    = {Zenodo},
  version      = {1.1.0},
  doi          = {10.5281/zenodo.22756473},
  url          = {https://doi.org/10.5281/zenodo.22756473}
}
```

```bibtex
@misc{spacejourney_paris_hf_2026,
  author       = {Duque Romero, Daniel Adolfo},
  title        = {Paris Sensory Impact & Acoustic Heritage Dataset (SIS v2.0)},
  year         = {2026},
  publisher    = {Hugging Face},
  howpublished = {\url{https://huggingface.co/datasets/spacejourney/paris-sensory-impact-dataset}}
}
```

---

## 🌐 Open-Data Ecosystem, GitHub Canonical Source & Cross-Dataset Joins (SIS v2.0)

This dataset is part of the **Space Journey Open Acoustic Telemetry & Contemplative AI Suite** (12 open assets curated under **CC-BY-4.0**).

- **Official Hugging Face Collection (12 Assets):** [Open Acoustic Telemetry & Contemplative AI Standards](https://huggingface.co/collections/spacejourney/open-acoustic-telemetry-and-contemplative-ai-standards-6af1e2d1b0f697cba8c107c4)
- **GitHub Canonical Monorepo (CI Validated):** [spacelabdevteam-hub/sensory-impact-score-datasets](https://github.com/spacelabdevteam-hub/sensory-impact-score-datasets)
- **Live MCP Server Repository:** [spacelabdevteam-hub/space-journey-mcp-engine](https://github.com/spacelabdevteam-hub/space-journey-mcp-engine) (`https://space-journey-engine.spacelab-mcp.workers.dev/mcp`)
- **Interactive 3D Portal:** [Sensory Earth 3D (France)](https://spacejourney.app/earth/?country=FR)
- **Interactive Spaces:** [Sensory Impact Explorer (77 Sanctuaries)](https://huggingface.co/spaces/spacejourney/sensory-impact-explorer) · [Sensory Earth Gradio 5 MCP](https://huggingface.co/spaces/spacejourney/sensory-earth-mcp)
- **Companion Datasets:** [Global SIS Benchmark (94 Sanctuaries, 6 Cities)](https://huggingface.co/datasets/spacejourney/global-sensory-impact-benchmark) · [Sensory Earth Local Artists (218 Territories)](https://huggingface.co/datasets/spacejourney/sensory-earth-local-artists) · [Sensory Earth World Radios](https://huggingface.co/datasets/spacejourney/sensory-earth-radios) · [Public Contemplative Itineraries](https://huggingface.co/datasets/spacejourney/sensory-public-itineraries) · [Cultural Grounding Benchmark (380 Qs)](https://huggingface.co/datasets/spacejourney/cultural-grounding-benchmark)

### ⚡ Cross-Dataset DuckDB SQL Join (Acoustic Sanctuaries × Cultural Soundscape)

```sql
-- Join Paris acoustic sanctuaries with local artists from France (FR)
SELECT s.haven_id, s.name, s.name_pt, s.sis_score, s.acoustic_noise_db, a.artist_name, a.genre_family, s.sensory_earth_url
FROM 'hf://datasets/spacejourney/paris-sensory-impact-dataset/data/paris_sensory_impact_sis_v1.csv' AS s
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
`discover_secret_haven(city="paris", area_or_landmark="Le Marais")`
