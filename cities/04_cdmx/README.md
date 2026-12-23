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
pretty_name: Mexico City (CDMX) Sensory Impact & Acoustic Heritage Dataset (SIS)
homepage: https://spacejourney.app/en/city/mexico-city/
configs:
- config_name: default
  data_files:
  - split: train
    path: data/cdmx_sensory_impact_sis_v1.csv
tags:
- sensory-travel
- acoustic-comfort
- solarpunk
- cdmx-heritage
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

# 🌿 Mexico City (CDMX) Sensory Impact & Acoustic Heritage Dataset (SIS v2.0)

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/spacelabdevteam-hub/sensory-impact-score-datasets/blob/main/cities/04_cdmx/explore_cdmx_sensory_impact.ipynb)
[![Hugging Face Dataset](https://img.shields.io/badge/%F0%9F%A4%97%20Hugging%20Face-cdmx--sensory--impact--dataset-FFD21E)](https://huggingface.co/datasets/spacejourney/cdmx-sensory-impact-dataset)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.22756473.svg)](https://doi.org/10.5281/zenodo.22756473)
[![WHO Acoustic Guideline](https://img.shields.io/badge/WHO_Guideline-53_dB_Lden-006699)](https://spacejourney.app/standards/sensory-impact-score/)
[![Copernicus DEM](https://img.shields.io/badge/Elevation-ESA_Copernicus_DEM_GLO--90-10B981)](https://spacejourney.app/standards/sensory-impact-score/)
[![License: CC BY 4.0](https://img.shields.io/badge/License-CC_BY_4.0-10B981.svg)](https://creativecommons.org/licenses/by/4.0/)

**Principal Investigator & Author:** [Daniel Adolfo Duque Romero](https://spacejourney.app/)  
**Curated & Maintained by:** [Space Journey Studio](https://spacejourney.app/)  
**Open Science Archive:** [Zenodo (CERN Infrastructure) — DOI: 10.5281/zenodo.22756473](https://doi.org/10.5281/zenodo.22756473)  
**Hugging Face Hub Dataset:** [spacejourney/cdmx-sensory-impact-dataset](https://huggingface.co/datasets/spacejourney/cdmx-sensory-impact-dataset)  
**City Exploration Hub:** [Mexico City (CDMX) Contemplative Travel Guide](https://spacejourney.app/en/city/mexico-city/) *(also in [Español](https://spacejourney.app/ciudad/cdmx/))*  
**Sensory Itinerary Planner:** [https://spacejourney.app/en/itinerary-planner/](https://spacejourney.app/en/itinerary-planner/)  
**Sensory Earth (3D Audio Globe):** [https://spacejourney.app/earth/](https://spacejourney.app/earth/)  
**Sensory Copilot (AI Guide):** [https://spacejourney.app/en/ai-journey-assistant/](https://spacejourney.app/en/ai-journey-assistant/)

---

## 📌 Dataset Summary

The **Mexico City (CDMX) Sensory Impact Dataset (SIS v2.0)** is an independent, open-access urban benchmark recording quantitative acoustic, luminous, crowd-density, and satellite elevation telemetry across **15 verified contemplative sanctuaries, cultural landmarks, and urban nature refuges** in Mexico City (CDMX), Mexico.

Aligned with the **Rome (`01_rome`)**, **Paris (`02_paris`)**, **London (`03_london`)**, and **New York City (`05_new_york`)** open benchmarks, this catalog maps the Valley of Mexico's high-altitude acoustic and topographic refuges (`2,234 m` to `2,919 m` elevation) — from the `15–20 dB` stillness of dawn **Xochimilco** and **Audiorama Chapultepec** (SIS `97/100`) to mountain forest monasteries like the **Ex-Convento del Desierto de los Leones** (`2,919.0 m` elevation, `30 dB`) and Solarpunk resilience nodes like **Huerto Roma Verde** (SIS `97/100`).

- **Mean Sensory Impact Score (SIS):** `92.3 / 100`
- **Mean Ambient Acoustic Level:** `39.3 dB`
- **WHO Environmental Noise Compliance (`≤ 53 dB Lden`):** `13 / 15` sanctuaries (with dawn/twilight mitigation windows for high-traffic corridors)
- **Topographic Reference:** **ESA Copernicus DEM GLO-90** (`2240.0 m` baseline; range `2232.0 m` to `2919.0 m`)

---

## 📊 Dataset Structure & Features

The dataset is published in canonical structured JSON (`data/cdmx_sensory_impact_sis_v1.json`) and tabular CSV (`data/cdmx_sensory_impact_sis_v1.csv`).

| Feature | Type | Description | Example |
| :--- | :---: | :--- | :--- |
| `id` | string | Unique tier node identifier (`L` = Free Restorative, `S` = Secret Sanctuary, `P` = Curated Premium) | `"L-02"` |
| `haven_id` | string | Space Journey global registry identifier | `"CDM-3146"` |
| `wp_id` | int | Production CMS reference ID | `3146` |
| `name` | string | Verified English experience title | `"Audiorama Chapultepec \| The refuge of silence in CDMX"` |
| `name_es` | string | Verified Spanish experience title | `"Audiorama Chapultepec \| El refugio del silencio en CDMX"` |
| `category` | string | Curation tier (`Free Restorative`, `Secret Sanctuary`, `Curated Premium`) | `"Free Restorative"` |
| `city` | string | Metropolitan destination | `"Mexico City"` |
| `neighborhood` | string | Urban district or historic quarter | `"Chapultepec Forest"` |
| `latitude` | float | Decimal WGS84 latitude | `19.4206` |
| `longitude` | float | Decimal WGS84 longitude | `-99.1813` |
| `sis_score` | int | Continuous Sensory Impact Score (`0–100`, where `100` = peak restorative calm) | `97` |
| `acoustic_noise_db` | int | Ambient sound pressure level in A-weighted decibels (`dB`) | `20` |
| `golden_hour_window` | string | Optimal solar lighting & low-friction visiting window | `"09:00 - 16:00 CST"` |
| `light_level_lux` | int | Ambient luminous flux under optimal window (`Lux`) | `1950` |
| `light_atmosphere` | string | Qualitative photic signature of the space | `"deep shadow"` |
| `duration_minutes` | int | Calibrated contemplative visit duration (minutes) | `60` |
| `ideal_season` | string | Recommended seasonal window | `"All year"` |
| `energy_cost_score` | int | Discrete physical exertion rating (`1` = Minimal/Flat, `5` = High fatigue) | `1` |
| `crowd_density_index` | float | Pedestrian congestion index (`0.00` = Solitary sanctuary, `1.00` = Acute crowding) | `0.05` |
| `elevation_m` | float | Satellite ground elevation above sea level (`m`, ESA Copernicus DEM GLO-90) | `2275.0` |
| `city_baseline_m` | float | Metropolitan reference elevation (`2240.0 m`) | `2240.0` |
| `relative_relief_m` | float | Elevation delta vs. city baseline (`elevation_m - 2240.0`) | `35.0` |
| `biomechanical_exertion_index` | float | Continuous topographic & duration exertion score $P_{\text{exertion}}$ (`5.0–95.0`) | `36.3` |
| `topographic_profile` | string | Walkability grade classification (`<2%`, `2–5%`, `>6%`) | `"Panoramic Hill Ascent (>6% grade)"` |
| `dem_source` | string | Digital Elevation Model attribution | `"ESA Copernicus DEM GLO-90"` |
| `canonical_url` | string | Verified live English sanctuary guide on Space Journey | `"https://spacejourney.app/en/experiencia/audiorama-chapultepec-the-refuge-of-silence-in-cdmx/"` |
| `canonical_url_es` | string | Verified live Spanish sanctuary guide on Space Journey | `"https://spacejourney.app/experiencia/audiorama-chapultepec-el-refugio-del-silencio/"` |
| `description` | string | Qualitative architectural and contemplative narrative | `"At the base of Cerro del Chapulín there is a portal to absolute peace. The Audiorama is ..."` |
| `golden_spot_tips` | string | Micro-location vantage point for optimal sensory stillness | `"The 'Golden Spot' is activated by occupying the blue chair with your back to the volcani..."` |

---

## 🏛️ Master Catalog: 15 Verified Mexico City (CDMX) Sanctuaries

### 🌿 Free Restorative (5 Nodes)
* **L-01 | [Roma Green Garden](https://spacejourney.app/en/experiencia/roma-green-garden-the-urban-resilience-laboratory/) (`40 dB` · SIS `97` · `2234.0 m` DEM):** In the heart of Roma Sur, the Huerto Roma Verde stands as a lung of hope and a digital refuge.
* **L-02 | [Audiorama Chapultepec](https://spacejourney.app/en/experiencia/audiorama-chapultepec-the-refuge-of-silence-in-cdmx/) (`20 dB` · SIS `97` · `2275.0 m` DEM):** At the base of Cerro del Chapulín there is a portal to absolute peace.
* **L-03 | [Morisco Kiosk](https://spacejourney.app/en/experiencia/morisco-kiosk-the-geometric-jewel-of-santa-maria/) (`45 dB` · SIS `93` · `2237.0 m` DEM):** The Kiosko Morisco is more than a monument; He is a time traveler who has crossed oceans to become the heart of Santa María la Ribera.
* **L-04 | [Mexico Park](https://spacejourney.app/en/experiencia/mexico-park-the-elliptical-oasis-of-the-countess/) (`50 dB` · SIS `92` · `2241.0 m` DEM):** In the heart of La Condesa, Parque México (officially Parque General San Martín) stands as the pinnacle of Art Deco urbanism in Latin America.
* **L-05 | [The Islands of CU](https://spacejourney.app/en/experiencia/the-islands-of-cu-the-campus-that-is-heritage/) (`55 dB` · SIS `91` · `2276.0 m` DEM):** Welcome to 'The Islands', the beating heart of the University City (CU), declared World Heritage Site by UNESCO in 2007.

### 🗝️ Secret Sanctuary (5 Nodes)
* **S-01 | [Plaza de Santo Domingo](https://spacejourney.app/en/experiencia/plaza-de-santo-domingo-the-portals-of-memory/) (`55 dB` · SIS `91` · `2234.0 m` DEM):** The Plaza de Santo Domingo is the analog operating system of Mexico City.
* **S-02 | [Plaza de San Jacinto (San Ángel)](https://spacejourney.app/en/experiencia/plaza-de-san-jacinto-san-angel-the-artists-garden/) (`50 dB` · SIS `92` · `2283.0 m` DEM):** The Plaza de San Jacinto is the living canvas of Mexico City.
* **S-03 | [Ex-Convent of the Desert of the Lions](https://spacejourney.app/en/experiencia/ex-convent-of-the-desert-of-the-lions-the-whisper-of-the-forest/) (`30 dB` · SIS `91` · `2919.0 m` DEM):** The Desert of the Lions is not a place of sand, but a refuge of life and contemplation.
* **S-04 | [Vasconcelos Library](https://spacejourney.app/en/experiencia/vasconcelos-library-the-crystal-ark-in-cdmx/) (`40 dB` · SIS `94` · `2236.0 m` DEM):** The Vasconcelos Library is the intellectual operating system of Mexico City.
* **S-05 | [Coyoacán](https://spacejourney.app/en/experiencia/coyoacan-alleys-of-frida/) (`45 dB` · SIS `93` · `2252.0 m` DEM):** Coyoacán is the "Place of the Coyotes" and the epicenter of cultural resistance.

### ✨ Curated Premium (5 Nodes)
* **P-01 | [Teotihuacán](https://spacejourney.app/en/experiencia/teotihuacan-sunrise-balloon-flight-with-a-view-of-the-pyramids/) (`25 dB` · SIS `91` · `2288.0 m` DEM):** Teotihuacán is not just an archaeological zone; It is a reminder that humanity can build on a divine scale.
* **P-02 | [Xochimilco](https://spacejourney.app/en/experiencia/xochimilco-private-channel-protocol-and-mystique-of-the-chinampas/) (`15 dB` · SIS `91` · `2232.0 m` DEM):** Xochimilco is the pulsating heart of Mexico's ecological resistance.
* **P-03 | [National Museum of Anthropology](https://spacejourney.app/en/experiencia/national-museum-of-anthropology-the-oracle-of-pre-hispanic-time/) (`35 dB` · SIS `91` · `2256.0 m` DEM):** The National Museum of Anthropology is the epicenter of Mexico's collective memory.
* **P-04 | [Pujol & Quintonil](https://spacejourney.app/en/experiencia/pujol-quintonil-the-olympus-of-mexican-haute-cuisine/) (`40 dB` · SIS `91` · `2257.0 m` DEM):** Pujol and Quintonil are not just restaurants; They are identity manifestos.
* **P-05 | [Templo Mayor](https://spacejourney.app/en/experiencia/templo-mayor-the-sacred-heart-of-the-mexica-empire/) (`45 dB` · SIS `90` · `2239.0 m` DEM):** The Major Temple is the point where the earth and the sky touch.

---

## 🔬 Methodology: SIS & ESA Copernicus DEM GLO-90

The **Sensory Impact Score (SIS)** evaluates restorative urban quality on a continuous `0–100` scale:

$$\text{SIS} = 100 - \left( 0.35 \cdot P_{\text{noise}}(dB) + 0.30 \cdot P_{\text{crowd}}(\rho) + 0.20 \cdot P_{\text{exertion}}(E) - 0.15 \cdot B_{\text{light}}(\text{lx}, \theta_{\odot}) \right)$$

Where:
* **$P_{\text{noise}}(dB)$ (Weight: 35%):** Acoustic sound pressure anchored against the **World Health Organization (WHO) 53 dB Lden** environmental guideline (`≤ 40 dB` = Deep Restorative Sanctuary, `41–53 dB` = Contemplation Zone, `> 53 dB` = Urban Corridor mitigated by off-peak windows).
* **$P_{\text{crowd}}(\rho)$ (Weight: 30%):** Pedestrian congestion index (`0.00` = solitary stillness to `1.00` = mass crowding).
* **$P_{\text{exertion}}(E)$ (Weight: 20%):** Biomechanical exertion index computed deterministically from **ESA Copernicus DEM GLO-90** elevation (`elevation_m`), metropolitan baseline (`2240.0 m`), and visit duration:
  $$P_{\text{exertion}} = \operatorname{clip}\!\left(\min\!\left(|\Delta h| \cdot 0.8,\; 60\right) + \min\!\left(\frac{\text{duration}_{\min}}{180} \cdot 25,\; 35\right),\; 5.0,\; 95.0\right)$$
* **$B_{\text{light}}(\text{lx}, \theta_{\odot})$ (Weight: 15%):** Photic harmony bonus rewarding glare-free golden hour and architectural skylight irradiance.

---

## 💻 Quickstart & Reproducibility

### 1. Interactive Google Colab (One-Click Live Execution)
[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/spacelabdevteam-hub/sensory-impact-score-datasets/blob/main/cities/04_cdmx/explore_cdmx_sensory_impact.ipynb)

### 2. Hugging Face (`datasets` library)
```python
from datasets import load_dataset

dataset = load_dataset("spacejourney/cdmx-sensory-impact-dataset")
df = dataset["train"].to_pandas()
print(df[["id", "name", "sis_score", "acoustic_noise_db", "elevation_m"]].head())
```

### 3. Python (Pandas — Direct GitHub Mirror)
```python
import pandas as pd

url = "https://raw.githubusercontent.com/spacelabdevteam-hub/sensory-impact-score-datasets/main/cities/04_cdmx/data/cdmx_sensory_impact_sis_v1.csv"
df = pd.read_csv(url)
quiet = df[df["acoustic_noise_db"] <= 40]
print(quiet[["id", "name", "acoustic_noise_db", "sis_score", "elevation_m"]])
```

### 4. DuckDB (Serverless SQL via Hugging Face Hub)
```sql
SELECT id, name, category, sis_score, acoustic_noise_db, elevation_m, golden_hour_window
FROM 'hf://datasets/spacejourney/cdmx-sensory-impact-dataset/data/cdmx_sensory_impact_sis_v1.csv'
ORDER BY sis_score DESC, acoustic_noise_db ASC;
```

### 5. Automated Schema & Scientific Validation (Zero Dependencies)
```bash
python cities/04_cdmx/validate_cdmx_dataset.py
```

---

## 🌐 Project Ecosystem & Entity Grounding (AEO / FAIR)

* **Mexico City (CDMX) City Guide (English):** [https://spacejourney.app/en/city/mexico-city/](https://spacejourney.app/en/city/mexico-city/) *(also in [Español](https://spacejourney.app/ciudad/cdmx/))*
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
  title        = {Mexico City (CDMX) Sensory Impact & Acoustic Heritage Dataset (SIS v2.0)},
  year         = {2026},
  month        = dec,
  publisher    = {Zenodo},
  version      = {1.1.0},
  doi          = {10.5281/zenodo.22756473},
  url          = {https://doi.org/10.5281/zenodo.22756473}
}
```

```bibtex
@misc{spacejourney_cdmx_hf_2026,
  author       = {Duque Romero, Daniel Adolfo},
  title        = {Mexico City (CDMX) Sensory Impact & Acoustic Heritage Dataset (SIS v2.0)},
  year         = {2026},
  publisher    = {Hugging Face},
  howpublished = {\url{https://huggingface.co/datasets/spacejourney/cdmx-sensory-impact-dataset}}
}
```

---

## 🌐 Open-Data Ecosystem, GitHub Canonical Source & Cross-Dataset Joins (SIS v2.0)

This dataset is part of the **Space Journey Open Acoustic Telemetry & Contemplative AI Suite** (12 open assets curated under **CC-BY-4.0**).

- **Official Hugging Face Collection (12 Assets):** [Open Acoustic Telemetry & Contemplative AI Standards](https://huggingface.co/collections/spacejourney/open-acoustic-telemetry-and-contemplative-ai-standards-6af1e2d1b0f697cba8c107c4)
- **GitHub Canonical Monorepo (CI Validated):** [spacelabdevteam-hub/sensory-impact-score-datasets](https://github.com/spacelabdevteam-hub/sensory-impact-score-datasets)
- **Live MCP Server Repository:** [spacelabdevteam-hub/space-journey-mcp-engine](https://github.com/spacelabdevteam-hub/space-journey-mcp-engine) (`https://space-journey-engine.spacelab-mcp.workers.dev/mcp`)
- **Interactive 3D Portal:** [Sensory Earth 3D (Mexico)](https://spacejourney.app/earth/?country=MX)
- **Interactive Spaces:** [Sensory Impact Explorer (77 Sanctuaries)](https://huggingface.co/spaces/spacejourney/sensory-impact-explorer) · [Sensory Earth Gradio 5 MCP](https://huggingface.co/spaces/spacejourney/sensory-earth-mcp)
- **Companion Datasets:** [Global SIS Benchmark (94 Sanctuaries, 6 Cities)](https://huggingface.co/datasets/spacejourney/global-sensory-impact-benchmark) · [Sensory Earth Local Artists (218 Territories)](https://huggingface.co/datasets/spacejourney/sensory-earth-local-artists) · [Sensory Earth World Radios](https://huggingface.co/datasets/spacejourney/sensory-earth-radios) · [Public Contemplative Itineraries](https://huggingface.co/datasets/spacejourney/sensory-public-itineraries) · [Cultural Grounding Benchmark (380 Qs)](https://huggingface.co/datasets/spacejourney/cultural-grounding-benchmark)

### ⚡ Cross-Dataset DuckDB SQL Join (Acoustic Sanctuaries × Cultural Soundscape)

```sql
-- Join Cdmx acoustic sanctuaries with local artists from Mexico (MX)
SELECT s.haven_id, s.name, s.name_pt, s.sis_score, s.acoustic_noise_db, a.artist_name, a.genre_family, s.sensory_earth_url
FROM 'hf://datasets/spacejourney/cdmx-sensory-impact-dataset/data/cdmx_sensory_impact_sis_v1.csv' AS s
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
`discover_secret_haven(city="mexico-city", area_or_landmark="Chapultepec")`
