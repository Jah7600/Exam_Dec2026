# data_loader.py
# Loads every CSV in the data folder when this file is imported.

from pathlib import Path
import pandas as pd

# the data folder sits one level up from src/
DATA_DIR = Path(__file__).resolve().parent.parent / "data"

# one DataFrame per CSV, named after the file (without .csv)
datasets = {}
for csv_file in sorted(DATA_DIR.glob("*.csv")):
    datasets[csv_file.stem] = pd.read_csv(csv_file)