# Crime and Public Safety Data Analysis System

A modular Python application that loads a crime-incident dataset, cleans it, computes
statistics, draws charts with Matplotlib and writes a summary report.
Built for the course *Software Development for Data Science*.

## Objectives
1. Read incident data from CSV or JSON.
2. Detect and fix missing values, duplicates and inconsistent data types.
3. Compute mean, median, standard deviation, min, max and frequency distributions.
4. Produce five meaningful visualisations and a Markdown summary report.
5. Demonstrate good engineering practice: modular code, pytest tests, Git workflow, reproducibility.

## Features
- CLI (`main.py`) and importable package (`crime_analysis/`)
- Reproducible simulated dataset generator (seeded, 1,200 incidents, 10 attributes, deliberately "dirty")
- Cleaning report (rows, duplicates, missing values before/after)
- 5 charts: crime-type frequency, monthly trend, hourly distribution, response-time histogram, district x crime heatmap
- 21 automated tests (pytest)

## Project structure
```
crime-analysis-system/
├── main.py                  # command-line entry point
├── crime_analysis/
│   ├── config.py            # constants, valid ranges
│   ├── data_generator.py    # simulated dataset
│   ├── data_loader.py       # CSV/JSON input + validation
│   ├── preprocessing.py     # cleaning functions
│   ├── analysis.py          # statistics
│   ├── visualization.py     # Matplotlib charts
│   ├── report.py            # Markdown report
│   └── pipeline.py          # orchestration
├── tests/                   # pytest suite
├── notebooks/crime_analysis_demo.ipynb
├── data/crime_data.csv      # simulated dataset
├── output/                  # generated results
├── docs/                    # design doc, test results
├── requirements.txt
└── pytest.ini
```

## Installation
Requires Python 3.10+.

```bash
git clone <your-repo-url>
cd crime-analysis-system

# create and activate a virtual environment
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate

pip install -r requirements.txt
```

## Running the application and reproducing the results
```bash
python main.py --generate-data     # regenerate data/crime_data.csv (seed 42) and analyse it
python main.py                     # analyse the existing dataset
python main.py -i my_file.json -o my_results     # use your own data
```
Outputs appear in `output/`: `processed_crime_data.csv`, `summary_statistics.csv`,
`frequency_*.csv`, `summary_report.md` and `charts/*.png`.
Because the generator uses a fixed random seed (42), results are identical on every run.

### Run the tests
```bash
pytest -v
```

### Open the notebook
```bash
jupyter notebook notebooks/crime_analysis_demo.ipynb
```

## Dataset
Simulated (synthetic) data created by `crime_analysis/data_generator.py`.
Columns: `incident_id, date, hour, district, crime_type, severity (1-5), victim_age,
weapon_used, response_time_min, arrest_made`. To use real public data, supply a CSV/JSON
with the same columns (e.g. adapt an open city police-incident portal export).

## Data ethics
- **Privacy:** the data are synthetic; no real person or case is represented. For real data, remove names,
  addresses and exact locations, aggregate small groups and follow applicable law
  (e.g. India's DPDP Act 2023, GDPR).
- **Licensing:** the dataset and code are released for educational use under the MIT licence
  (dataset: CC0). Any real dataset must be used under its published licence and cited.
- **Responsible use:** crime statistics reflect where police patrol and what is reported, not only where
  crime occurs; models built on them can reinforce bias. Results here must not be used to profile
  individuals or communities. Always state data limitations when presenting findings.

## Limitation and future work
- *Limitation:* simulated data means insights illustrate the method, not real-world crime patterns.
- *Future improvement:* add geospatial mapping and a web dashboard (Streamlit), and support real open-data APIs.

## Git workflow
`main` holds stable work; features were developed on `develop` and merged into `main`.
