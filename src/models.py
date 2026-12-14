# models.py
# Loads every .pkl model in the models folder when this file is imported.

from pathlib import Path
import joblib

# the models folder sits one level up from src/
MODELS_DIR = Path(__file__).resolve().parent.parent / "models"

# one model per .pkl file, named after the file (without .pkl)
models = {}
for pkl_file in sorted(MODELS_DIR.glob("*.pkl")):
    models[pkl_file.stem] = joblib.load(pkl_file)