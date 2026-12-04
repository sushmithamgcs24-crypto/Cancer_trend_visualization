# Global Cancer Records, Country Indicators and Weather: Data Exploration and Visualisation

**Course:** Data Exploration and Visualization (23CS5PCDEV), BMS College of Engineering
**Team:** <Name 1 (USN)>, <Name 2 (USN)>, <Name 3 (USN)>, <Name 4 (USN)>

## Datasets

| # | Dataset | Source | Accessed | Rows x Cols |
|---|---------|--------|----------|-------------|
| 1 | Global cancer patients 2015–2024 | https://www.kaggle.com/datasets/zahidmughal2343/global-cancer-patients-2015-2024 | <date> | 50,000 x 15 |
| 2 | Global Data: GDP, Life Expectancy & More | https://www.kaggle.com/datasets/arslaan5/global-data-gdp-life-expectancy-and-more | <date> | 204 x 38 |
| 3 | World Weather Repository | https://www.kaggle.com/datasets/nelgiriyewithana/global-weather-repository | <date> | 170,928 x 41 |

Place the three raw files in `data/raw/` using the names listed in `src/config.py`.

## Project structure

```
project/
├── README.md
├── requirements.txt
├── .gitignore
├── data/
│   ├── raw/            original files (not committed)
│   └── processed/      cleaned outputs written by the pipeline
├── notebooks/          exploration and EDA notebooks
├── src/
│   ├── config.py       paths, mappings, validation rules
│   ├── utils.py        logging, missing-value, dtype and outlier helpers
│   └── preprocessing.py  cleaning pipeline (run this first)
└── reports/
    ├── tables/         before/after tables and cleaning log
    └── figures/        charts saved for the report
```

## How to run

```bash
pip install -r requirements.txt
python -m src.preprocessing
```

The pipeline prints a cleaning log and writes:
- `data/processed/cancer_clean.csv`, `country_clean.csv`, `weather_clean.csv`, `analysis_2024.csv`
- `reports/tables/cleaning_log.csv` and the missing-value, dtype, invalid-row and outlier tables

## Cleaning decisions

| Dataset | Step | Decision and reason |
|---------|------|---------------------|
| Cancer | Duplicates | Check exact rows and repeated Patient_IDs. None found. |
| Cancer | Missing values | None found, so no imputation. The code reports missing values in case the file changes. |
| Cancer | Invalid entries | Removed rows with years outside 2015–2024, unknown categories, or values outside the defined ranges. None found. |
| Cancer | Outliers | Flagged with IQR and kept. Extreme values in this data are plausible, not errors. |
| Country | Duplicates | 12 exact duplicate rows removed. |
| Country | Missing values | Columns with more than 40% missing would be dropped. None exceed the threshold. Other gaps are kept as missing. |
| Country | Country names | Matched to the reference `name` column (e.g. United Kingdom, United States, Russian Federation). |
| Weather | Timestamps | Parsed to datetime. Rows that fail parsing are removed. |
| Weather | Duplicates | Same location and timestamp counted once. One removed. |
| Weather | Invalid values | Out-of-range readings (e.g. humidity above 100) set to missing, not deleted, so other columns in the row are kept. |
| Weather | Country names | Standardised two variants of the USA label and Russia to the reference names. |
| Weather | Outliers | IQR is not suitable for precipitation, which is zero on most readings, so the precipitation fences are not meaningful. This is noted in the report. |
| Integration | Join | Only the 2024 cancer records are used with the 2024 weather summary, so counts and weather cover the same year. |

## Objectives

1. Overall distribution of cancer patient records by type, stage, age and demographics
2. Year-wise variation in records, 2015–2024
3. Age-wise distribution across age groups
4. Gender comparison of cancer types and stages
5. Geographical differences in record frequency across countries
6. Relationship between cancer stage and survival years
7. Variation of risk factors across cancer types
8. GDP per capita and cancer records (2024, matched countries)
9. Male and female life expectancy and cancer records (2024)
10. Weather and air quality by country and their association with 2024 records

## Limitations

- The cancer dataset has 50,000 records across 10 countries and appears synthetic (most numeric variables are close to uniform). Findings describe this dataset, not real disease burden.
- Record counts are not incidence rates, because the dataset has no full population counts of cases.
- The 2024 country analysis has 10 data points, so correlations are indicative only.
- Weather is a set of recent snapshots, covering roughly May–December 2024, from 1 to 6 locations per country.

## Team contributions

| Member | Dataset(s) | Code | Report sections |
|--------|-----------|------|-----------------|
| <Name 1> | | | |
| <Name 2> | | | |
| <Name 3> | | | |
| <Name 4> | | | |

GitHub repository: <link>
