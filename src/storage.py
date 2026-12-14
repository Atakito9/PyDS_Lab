"""storage.py – Lab 6: files, folders and saving results.

WHAT GOES HERE
    All paths of the project (with pathlib) and functions that save and read
    results: cleaned data to data/processed/, tables to results/tables/,
    figures to results/figures/. Other modules import the paths from here.

EXAMPLE (reference project – basketball shots)
    save_table(zone_summary, "zones.csv")   -> results/tables/zones.csv
    save_json({"rows": 218000}, "run.json") -> results/tables/run.json
    figure_path("court_heatmap.png")        -> results/figures/court_heatmap.png
"""

# Your code from Lab 6 goes below.

import csv
import json
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent
PROCESSED_DIR = PROJECT_DIR / "data" / "processed"
RESULTS_DIR = PROJECT_DIR / "results"
TABLES_DIR = RESULTS_DIR / "tables"
FIGURES_DIR = RESULTS_DIR / "figures"


def figure_path(name):
    """Return the path for a figure inside results/figures/, creating the folder if needed."""
    return ensure_folder(FIGURES_DIR) / name


def ensure_folder(folder):
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    return folder


def list_files(folder, pattern="*"):
    return sorted(p.name for p in Path(folder).glob(pattern))


def save_table(rows, name, folder=TABLES_DIR):
    if not rows:
        raise ValueError("Cannot save an empty table.")
    path = ensure_folder(folder) / name
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)
    return path


def load_table(name, folder=TABLES_DIR):
    with open(Path(folder) / name, "r", newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def save_json(data, name, folder=TABLES_DIR):
    path = ensure_folder(folder) / name
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    return path


def load_json(name, folder=TABLES_DIR):
    with open(Path(folder) / name, "r", encoding="utf-8") as f:
        return json.load(f)