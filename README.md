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
- `abstract_analyser.ipynb`: main analyser

# Parquet file

The research uses the arXiv Abstracts Filtered dataset from Common Pile, hosted on Hugging Face.

The original dataset is not included in this repository due to its size (approximately 1.43 GB). To recreate the local dataset, run the following Python code from the project root:

```python
import pandas as pd

base_url = (
    "https://huggingface.co/datasets/common-pile/arxiv_abstracts_filtered"
    "/resolve/refs%2Fconvert%2Fparquet/default/train/"
)

columns = ["id", "created", "text"]

parts = []

for i in range(7):
    part = pd.read_parquet(
        base_url + f"{i:04d}.parquet",
        columns=columns
    )
    parts.append(part)

df = pd.concat(parts, ignore_index=True)

df["created"] = pd.to_datetime(df["created"], errors="coerce")
df["year"] = df["created"].dt.year

df.to_parquet("data/arxiv_abstracts.parquet", index=False)
```


The downloaded dataset is required to reproduce the full research analysis. It is not required to run abstract_analyser.ipynb.