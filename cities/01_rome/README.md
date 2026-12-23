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
pretty_name: Rome Sensory Impact & Acoustic Heritage Dataset (SIS)
homepage: https://spacejourney.app/en/city/rome/
configs:
- config_name: default
  data_files:
  - split: train
    path: data/rome_sensory_impact_sis_v1.csv
tags:
- sensory-travel
- acoustic-comfort
- solarpunk
- rome-heritage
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

# 🌿 Rome Sensory Impact & Acoustic Heritage Dataset (SIS v2.0)

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/spacelabdevteam-hub/sensory-impact-score-datasets/blob/main/cities/01_rome/explore_rome_sensory_impact.ipynb)
[![Hugging Face Dataset](https://img.shields.io/badge/%F0%9F%A4%97%20Hugging%20Face-rome--sensory--impact--dataset-FFD21E)](https://huggingface.co/datasets/spacejourney/rome-sensory-impact-dataset)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.22756473.svg)](https://doi.org/10.5281/zenodo.22756473)
[![WHO Acoustic Guideline](https://img.shields.io/badge/WHO_Guideline-53_dB_Lden-006699)](https://spacejourney.app/standards/sensory-impact-score/)
[![Copernicus DEM](https://img.shields.io/badge/Elevation-ESA_Copernicus_DEM_GLO--90-10B981)](https://spacejourney.app/standards/sensory-impact-score/)
[![License: CC BY 4.0](https://img.shields.io/badge/License-CC_BY_4.0-10B981.svg)](https://creativecommons.org/licenses/by/4.0/)

**Principal Investigator & Author:** [Daniel Adolfo Duque Romero](https://spacejourney.app/)  
**Curated & Maintained by:** [Space Journey Studio](https://spacejourney.app/)  
**Open Science Archive:** [Zenodo (CERN Infrastructure) — DOI: 10.5281/zenodo.22756473](https://doi.org/10.5281/zenodo.22756473)  
**Hugging Face Hub Dataset:** [spacejourney/rome-sensory-impact-dataset](https://huggingface.co/datasets/spacejourney/rome-sensory-impact-dataset)  
**City Exploration Hub:** [Rome Contemplative Travel Guide](https://spacejourney.app/en/city/rome/) *(also in [Español](https://spacejourney.app/ciudad/roma/))*  
**Sensory Itinerary Planner:** [https://spacejourney.app/en/itinerary-planner/](https://spacejourney.app/en/itinerary-planner/)  
**Sensory Earth (3D Audio Globe):** [https://spacejourney.app/earth/](https://spacejourney.app/earth/)  
**Sensory Copilot (AI Guide):** [https://spacejourney.app/en/ai-journey-assistant/](https://spacejourney.app/en/ai-journey-assistant/)

---

## 📌 Dataset Summary

The **Rome Sensory Impact Dataset (SIS v2.0)** is an independent, open-access urban benchmark recording quantitative acoustic, luminous, crowd-density, and satellite elevation telemetry across **15 verified contemplative sanctuaries, cultural landmarks, and urban nature refuges** in Rome, Italy.

Aligned with the **Paris (`02_paris`)**, **London (`03_london`)**, **Mexico City (`04_cdmx`)**, and **New York City (`05_new_york`)** open benchmarks, this catalog maps Rome's acoustic and topographic sanctuaries across the Seven Hills and Tiber basin — from the `35 dB` dawn stillness of the **Orange Garden (Giardino degli Aranci)** and **Via Appia Antica** (SIS `97/100`) to elevated panoramic hills like **Il Gianicolo** (`77.0 m` elevation, SIS `96/100`) and quiet Roman aqueduct meadows at **Parco degli Acquedotti** (`40 dB`, SIS `97/100`).

- **Mean Sensory Impact Score (SIS):** `92.9 / 100`
- **Mean Ambient Acoustic Level:** `49.0 dB`
- **WHO Environmental Noise Compliance (`≤ 53 dB Lden`):** `11 / 15` sanctuaries (with dawn/twilight mitigation windows for high-traffic corridors)
- **Topographic Reference:** **ESA Copernicus DEM GLO-90** (`21.0 m` baseline; range `14.0 m` to `77.0 m`)

---

## 📊 Dataset Structure & Features

The dataset is published in canonical structured JSON (`data/rome_sensory_impact_sis_v1.json`) and tabular CSV (`data/rome_sensory_impact_sis_v1.csv`).

| Feature | Type | Description | Example |
| :--- | :---: | :--- | :--- |
| `id` | string | Unique tier node identifier (`L` = Free Restorative, `S` = Secret Sanctuary, `P` = Curated Premium) | `"L-02"` |
| `haven_id` | string | Space Journey global registry identifier | `"ROM-482"` |
| `wp_id` | int | Production CMS reference ID | `482` |
| `name` | string | Verified English experience title | `"The orange garden and the secret key"` |
| `name_es` | string | Verified Spanish experience title | `"El jardín de los naranjos y la llave secreta"` |
| `category` | string | Curation tier (`Free Restorative`, `Secret Sanctuary`, `Curated Premium`) | `"Free Restorative"` |
| `city` | string | Metropolitan destination | `"Rome"` |
| `neighborhood` | string | Urban district or historic quarter | `"Aventine"` |
| `latitude` | float | Decimal WGS84 latitude | `41.886` |
| `longitude` | float | Decimal WGS84 longitude | `12.48` |
| `sis_score` | int | Continuous Sensory Impact Score (`0–100`, where `100` = peak restorative calm) | `97` |
| `acoustic_noise_db` | int | Ambient sound pressure level in A-weighted decibels (`dB`) | `35` |
| `golden_hour_window` | string | Optimal solar lighting & low-friction visiting window | `"18:00 - 19:30 CET/CEST"` |
| `light_level_lux` | int | Ambient luminous flux under optimal window (`Lux`) | `2500` |
| `light_atmosphere` | string | Qualitative photic signature of the space | `"Diffuse Golden (Sunset)"` |
| `duration_minutes` | int | Calibrated contemplative visit duration (minutes) | `90` |
| `ideal_season` | string | Recommended seasonal window | `"Spring (Orange blossom in bloom)"` |
| `energy_cost_score` | int | Discrete physical exertion rating (`1` = Minimal/Flat, `5` = High fatigue) | `1` |
| `crowd_density_index` | float | Pedestrian congestion index (`0.00` = Solitary sanctuary, `1.00` = Acute crowding) | `0.05` |
| `elevation_m` | float | Satellite ground elevation above sea level (`m`, ESA Copernicus DEM GLO-90) | `14.0` |
| `city_baseline_m` | float | Metropolitan reference elevation (`21.0 m`) | `21.0` |
| `relative_relief_m` | float | Elevation delta vs. city baseline (`elevation_m - 21.0`) | `-7.0` |
| `biomechanical_exertion_index` | float | Continuous topographic & duration exertion score $P_{\text{exertion}}$ (`5.0–95.0`) | `18.1` |
| `topographic_profile` | string | Walkability grade classification (`<2%`, `2–5%`, `>6%`) | `"Flat Contemplative Promenade (<2% grade)"` |
| `dem_source` | string | Digital Elevation Model attribution | `"ESA Copernicus DEM GLO-90"` |
| `canonical_url` | string | Verified live English sanctuary guide on Space Journey | `"https://spacejourney.app/en/experiencia/the-orange-garden-and-the-secret-key/"` |
| `canonical_url_es` | string | Verified live Spanish sanctuary guide on Space Journey | `"https://spacejourney.app/experiencia/giardino-degli-aranci-roma-llave/"` |
| `description` | string | Qualitative architectural and contemplative narrative | `"There are places that cannot be seen, they can be smelled. The Aventine is an island of ..."` |
| `golden_spot_tips` | string | Micro-location vantage point for optimal sensory stillness | `"Stand right on the central railing of the viewpoint, but don't just look at the dome. Lo..."` |

---

## 🏛️ Master Catalog: 15 Verified Rome Sanctuaries

### 🌿 Free Restorative (5 Nodes)
* **L-01 | [Trastevere](https://spacejourney.app/en/experiencia/trastevere-the-whisper-of-the-cobblestones/) (`45 dB` · SIS `96` · `18.0 m` DEM):** Trastevere is not visited; you breathe.
* **L-02 | [The orange garden and the secret key](https://spacejourney.app/en/experiencia/the-orange-garden-and-the-secret-key/) (`35 dB` · SIS `97` · `14.0 m` DEM):** There are places that cannot be seen, they can be smelled.
* **L-03 | [The Roman Colosseum](https://spacejourney.app/en/experiencia/the-roman-colosseum-exterior-visit/) (`60 dB` · SIS `89` · `24.0 m` DEM):** Rome built the Colosseum to impress the world, but you will discover that the stone speaks louder when the noise of the city is silent.
* **L-04 | [The Vittoriano](https://spacejourney.app/en/experiencia/the-vittoriano-the-marble-time-machine/) (`50 dB` · SIS `95` · `28.0 m` DEM):** Rome is a city of layers, and the Vittoriano, the imposing Altar of the Fatherland is, without a doubt, the panoramic peak of Italian modernity.
* **L-05 | [The Gianicolo](https://spacejourney.app/en/experiencia/the-gianicolo-romes-panoramic-hill/) (`45 dB` · SIS `96` · `77.0 m` DEM):** Rome built its foundations in the valley, but keeps its soul in the heights.

### 🗝️ Secret Sanctuary (5 Nodes)
* **S-01 | [Garbatella](https://spacejourney.app/en/experiencia/garbatella-the-garden-village-within-rome/) (`45 dB` · SIS `93` · `15.0 m` DEM):** Rome is usually noisy, but Garbatella is a whisper.
* **S-02 | [Via appia antica](https://spacejourney.app/en/experiencia/via-appia-antica-the-rhythm-of-eternity/) (`35 dB` · SIS `97` · `38.0 m` DEM):** The Via Appia is the backbone of Rome, but also its oldest garden.
* **S-03 | [Parco degli acquedotti](https://spacejourney.app/en/experiencia/parco-degli-acquedotti-the-stone-giants/) (`40 dB` · SIS `97` · `50.0 m` DEM):** Rome does not stop at its walls; It expands towards the horizon through stone giants that once brought life to the city.
* **S-04 | [The Pantheon](https://spacejourney.app/en/experiencia/the-pantheon-the-portal-of-light/) (`50 dB` · SIS `92` · `31.0 m` DEM):** Rome built the Pantheon so that heaven would always have an open door to Earth.
* **S-05 | [Trevi Fountain in silence](https://spacejourney.app/en/experiencia/trevi-fountain-in-silence-the-ritual-of-water/) (`55 dB` · SIS `94` · `36.0 m` DEM):** The Trevi Fountain is not a statue, it is a tamed ocean.

### ✨ Curated Premium (5 Nodes)
* **P-01 | [The Vittoriano](https://spacejourney.app/en/experiencia/the-vittoriano-the-look-of-the-chariots/) (`50 dB` · SIS `92` · `26.0 m` DEM):** Rome roars with the traffic and chaos of thousands of years.
* **P-02 | [Colosseum, Roman Forum & Palatine Hill](https://spacejourney.app/en/experiencia/colosseum-roman-forum-palatine-hill/) (`65 dB` · SIS `85` · `23.0 m` DEM):** To walk through the heart of Ancient Rome is to confront the immensity of human ambition.
* **P-03 | [Vatican Museums & Sistine Chapel](https://spacejourney.app/en/experiencia/vatican-museums-sistine-chapel/) (`70 dB` · SIS `84` · `43.0 m` DEM):** The Vatican Museums contain the aesthetic history of Western civilization.
* **P-04 | [Galleria Borghese](https://spacejourney.app/en/experiencia/galleria-borghese-sculptural-perfection/) (`40 dB` · SIS `94` · `63.0 m` DEM):** The world is full of museums that overwhelm you with miles of hallways of minor works.
* **P-05 | [Castel Sant'Angelo](https://spacejourney.app/en/experiencia/castel-santangelo-the-secret-corridor/) (`50 dB` · SIS `92` · `15.0 m` DEM):** Rome has been sacked, burned and conquered countless times.

---

## 🔬 Methodology: SIS & ESA Copernicus DEM GLO-90

The **Sensory Impact Score (SIS)** evaluates restorative urban quality on a continuous `0–100` scale:

$$\text{SIS} = 100 - \left( 0.35 \cdot P_{\text{noise}}(dB) + 0.30 \cdot P_{\text{crowd}}(\rho) + 0.20 \cdot P_{\text{exertion}}(E) - 0.15 \cdot B_{\text{light}}(\text{lx}, \theta_{\odot}) \right)$$

Where:
* **$P_{\text{noise}}(dB)$ (Weight: 35%):** Acoustic sound pressure anchored against the **World Health Organization (WHO) 53 dB Lden** environmental guideline (`≤ 40 dB` = Deep Restorative Sanctuary, `41–53 dB` = Contemplation Zone, `> 53 dB` = Urban Corridor mitigated by off-peak windows).
* **$P_{\text{crowd}}(\rho)$ (Weight: 30%):** Pedestrian congestion index (`0.00` = solitary stillness to `1.00` = mass crowding).
* **$P_{\text{exertion}}(E)$ (Weight: 20%):** Biomechanical exertion index computed deterministically from **ESA Copernicus DEM GLO-90** elevation (`elevation_m`), metropolitan baseline (`21.0 m`), and visit duration:
  $$P_{\text{exertion}} = \operatorname{clip}\!\left(\min\!\left(|\Delta h| \cdot 0.8,\; 60\right) + \min\!\left(\frac{\text{duration}_{\min}}{180} \cdot 25,\; 35\right),\; 5.0,\; 95.0\right)$$
* **$B_{\text{light}}(\text{lx}, \theta_{\odot})$ (Weight: 15%):** Photic harmony bonus rewarding glare-free golden hour and architectural skylight irradiance.

---

## 💻 Quickstart & Reproducibility

### 1. Interactive Google Colab (One-Click Live Execution)
[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/spacelabdevteam-hub/sensory-impact-score-datasets/blob/main/cities/01_rome/explore_rome_sensory_impact.ipynb)

### 2. Hugging Face (`datasets` library)
```python
from datasets import load_dataset

dataset = load_dataset("spacejourney/rome-sensory-impact-dataset")
df = dataset["train"].to_pandas()
print(df[["id", "name", "sis_score", "acoustic_noise_db", "elevation_m"]].head())
```

### 3. Python (Pandas — Direct GitHub Mirror)
```python
import pandas as pd

url = "https://raw.githubusercontent.com/spacelabdevteam-hub/sensory-impact-score-datasets/main/cities/01_rome/data/rome_sensory_impact_sis_v1.csv"
df = pd.read_csv(url)
quiet = df[df["acoustic_noise_db"] <= 40]
print(quiet[["id", "name", "acoustic_noise_db", "sis_score", "elevation_m"]])
```

### 4. DuckDB (Serverless SQL via Hugging Face Hub)
```sql
SELECT id, name, category, sis_score, acoustic_noise_db, elevation_m, golden_hour_window
FROM 'hf://datasets/spacejourney/rome-sensory-impact-dataset/data/rome_sensory_impact_sis_v1.csv'
ORDER BY sis_score DESC, acoustic_noise_db ASC;
```

### 5. Automated Schema & Scientific Validation (Zero Dependencies)
```bash
python cities/01_rome/validate_rome_dataset.py
```

---

## 🌐 Project Ecosystem & Entity Grounding (AEO / FAIR)

* **Rome City Guide (English):** [https://spacejourney.app/en/city/rome/](https://spacejourney.app/en/city/rome/) *(also in [Español](https://spacejourney.app/ciudad/roma/))*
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
  title        = {Rome Sensory Impact & Acoustic Heritage Dataset (SIS v2.0)},
  year         = {2026},
  month        = dec,
  publisher    = {Zenodo},
  version      = {1.1.0},
  doi          = {10.5281/zenodo.22756473},
  url          = {https://doi.org/10.5281/zenodo.22756473}
}
```

```bibtex
@misc{spacejourney_rome_hf_2026,
  author       = {Duque Romero, Daniel Adolfo},
  title        = {Rome Sensory Impact & Acoustic Heritage Dataset (SIS v2.0)},
  year         = {2026},
  publisher    = {Hugging Face},
  howpublished = {\url{https://huggingface.co/datasets/spacejourney/rome-sensory-impact-dataset}}
}
```

---

## 🌐 Open-Data Ecosystem, GitHub Canonical Source & Cross-Dataset Joins (SIS v2.0)

This dataset is part of the **Space Journey Open Acoustic Telemetry & Contemplative AI Suite** (12 open assets curated under **CC-BY-4.0**).

- **Official Hugging Face Collection (12 Assets):** [Open Acoustic Telemetry & Contemplative AI Standards](https://huggingface.co/collections/spacejourney/open-acoustic-telemetry-and-contemplative-ai-standards-6af1e2d1b0f697cba8c107c4)
- **GitHub Canonical Monorepo (CI Validated):** [spacelabdevteam-hub/sensory-impact-score-datasets](https://github.com/spacelabdevteam-hub/sensory-impact-score-datasets)
- **Live MCP Server Repository:** [spacelabdevteam-hub/space-journey-mcp-engine](https://github.com/spacelabdevteam-hub/space-journey-mcp-engine) (`https://space-journey-engine.spacelab-mcp.workers.dev/mcp`)
- **Interactive 3D Portal:** [Sensory Earth 3D (Italy)](https://spacejourney.app/earth/?country=IT)
- **Interactive Spaces:** [Sensory Impact Explorer (77 Sanctuaries)](https://huggingface.co/spaces/spacejourney/sensory-impact-explorer) · [Sensory Earth Gradio 5 MCP](https://huggingface.co/spaces/spacejourney/sensory-earth-mcp)
- **Companion Datasets:** [Global SIS Benchmark (94 Sanctuaries, 6 Cities)](https://huggingface.co/datasets/spacejourney/global-sensory-impact-benchmark) · [Sensory Earth Local Artists (218 Territories)](https://huggingface.co/datasets/spacejourney/sensory-earth-local-artists) · [Sensory Earth World Radios](https://huggingface.co/datasets/spacejourney/sensory-earth-radios) · [Public Contemplative Itineraries](https://huggingface.co/datasets/spacejourney/sensory-public-itineraries) · [Cultural Grounding Benchmark (380 Qs)](https://huggingface.co/datasets/spacejourney/cultural-grounding-benchmark)

### ⚡ Cross-Dataset DuckDB SQL Join (Acoustic Sanctuaries × Cultural Soundscape)

```sql
-- Join Rome acoustic sanctuaries with local artists from Italy (IT)
SELECT s.haven_id, s.name, s.name_pt, s.sis_score, s.acoustic_noise_db, a.artist_name, a.genre_family, s.sensory_earth_url
FROM 'hf://datasets/spacejourney/rome-sensory-impact-dataset/data/rome_sensory_impact_sis_v1.csv' AS s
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
`discover_secret_haven(city="rome", area_or_landmark="Trastevere")`
