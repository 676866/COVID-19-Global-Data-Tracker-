# COVID-19 Global Data Tracker

A beginner-friendly data analysis project that loads the **Our World in Data** COVID-19 dataset,
cleans it, explores trends (cases, deaths, vaccinations), compares countries, and visualizes insights.
Optionally, launch a small **Streamlit** dashboard.

---

## Quickstart

```bash
# 1) Create & activate a virtual environment
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

# 2) Install dependencies
pip install -r requirements.txt



code notebooks/COVID19_Global_Tracker.ipynb
```

---

## Project Structure

```
COVID19-Global-Data-Tracker/
├─ app/
│  └─ streamlit_app.py
├─ data/
│  └─ (owid-covid-data.csv downloaded here)
├─ notebooks/
│  └─ COVID19_Global_Tracker.ipynb
├─ src/
│  ├─ data_utils.py
│  └─ plots.py
├─ .gitignore
├─ requirements.txt
└─ README.md
```

---

## Data Source

- Our World in Data (OWID): https://covid.ourworldindata.org/data/owid-covid-data.csv

> Tip: Use `python src/data_utils.py --download` to grab the latest CSV into `./data`.

---

## What You’ll Learn

- Load and explore real-world time-series datasets.
- Clean data (handle missing values, types, filters).
- Build clear visualizations (line, bar, choropleth).
- Derive metrics (death rate, vaccination coverage).
- Tell a data story in a reproducible notebook.

---

## Stretch Goals

- Interactivity (Streamlit dashboard).
- User inputs for country and date ranges.
- Add hospitalization/ICU data if available.
- Export notebook as PDF for presentation.
