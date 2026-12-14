# Project title

News and Market Sentiment Analysis - elective course. Exam project - Dec 2026. Done by Shaima Jahan.

## Setup

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## Structure

- `data/`: CSV datasets
- `models/`: trained model (.pkl)
- `src/data_loader.py`: loads all CSVs into `datasets`
- `src/models.py`: loads all models into `models`
- `arXiv.ipynb`: analysis and visualisations