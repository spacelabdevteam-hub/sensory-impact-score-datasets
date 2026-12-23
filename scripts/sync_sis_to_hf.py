#!/usr/bin/env python3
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
