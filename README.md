# Cancer Records, Country Indicators, Weather and Indian City Cancer Incidence

Data Exploration and Visualization (23CS5PCDEV), BMS College of Engineering, CSE

## Team

| Member | Dataset ownership | Code | Report sections |
|---|---|---|---|
| Sushmitha M G | Global cancer | preprocessing, Objectives 1–4 | Data validation, Part A |
| Syeda Noor Mahin | Country indicators | Objectives 5, 8, 9 | Data preparation |
| Tejashwini K | Weather | Objective 10 | Limitations |
| Udbhavi U Shetty | Indian cities | india_prep, Part B charts | Part B, key insights |

GitHub: https://github.com/sushmithamgcs24-crypto/Cancer_trend_visualization

## Datasets

| Dataset | Source | Size | Coverage |
|---|---|---|---|
| Global cancer patients | https://www.kaggle.com/datasets/zahidmughal2343/global-cancer-patients-2015-2024 | 50,000 × 15 | 2015–2024, 10 countries |
| Global data: GDP, life expectancy and more | https://www.kaggle.com/datasets/arslaan5/global-data-gdp-life-expectancy-and-more | 204 × 38 | One row per country |
| World weather repository | https://www.kaggle.com/datasets/nelgiriyewithana/global-weather-repository | 170,928 × 41 | May 2024 – Oct 2026, 210 countries |
| Cancer dataset from major Indian cities | https://www.kaggle.com/datasets/basantsena/cancer-dataset-from-major-indian-cities | 8 files, 848 rows | 2012–2016 windows, 8 cities |


## Project structure
```
cancer_project/
├── README.md
├── requirements.txt
├── .gitignore
├── data/
│   ├── raw/          original files, not committed
│   └── processed/    cleaned outputs written by the pipeline
├── notebooks/
│   └── DEV_project_review.ipynb   project review notebook
├── src/
│   ├── config.py           paths, name maps, valid ranges
│   ├── utils.py            missing-value and IQR outlier tables
│   ├── preprocessing.py    global cancer, country and weather cleaning, 2024 join
│   ├── visualize.py        charts for Objectives 1–10
│   ├── india_prep.py       combines the eight Indian city files
│   └── india_visualize.py  charts for the Indian data
└── reports/
    ├── tables/       cleaning log, missing values, outliers
    └── figures/      global charts in figures/, Indian charts in figures/india/
```

## Setup

Use Python 3.11 or newer.

```bash
python -m pip install -r requirements.txt
```

## Data placement

Put all raw files directly in `data/raw/`:

- `global_cancer_patients_2015_2024.csv`
- `country_data.csv`
- `GlobalWeatherRepository.CSV`
- The eight Indian city files ending in `Sheet1.csv`:
  `Chennai_2012_2016 - Sheet1.csv`, `Delhi_2012_2014 - Sheet1.csv`, `Hyderabad_District_2014_2016 - Sheet1.csv`, `Kolkata_2012_2015 - Sheet1.csv`, `Kollam_2012_2016 - Sheet1.csv`, `Mumbai_2012_2015 - Sheet1.csv`, `Patiala_District_2012_2016 - Sheet1.csv`, `Thiruvanathapuram_2012_2016 - Sheet1.csv`

## Run

Run from the project root (the folder that contains `src`):

```bash
python -m src.preprocessing
python -m src.visualize
python -m src.india_prep
python -m src.india_visualize
```

Each command prints a short summary and writes its outputs to `data/processed/`, `reports/tables/` or `reports/figures/`.

## Cleaning summary

| Dataset | Step | Result |
|---|---|---|
| Global cancer | Duplicates, invalid entries | None found. Country names standardised (UK, USA, Russia). |
| Country indicators | Duplicates | 12 exact duplicates removed (204 → 192). |
| Country indicators | Missing values | co2_emissions is 29% missing and kept (limit is 40%). Other gaps stay missing. |
| Weather | Timestamps | Parsed to datetime; none failed. |
| Weather | Duplicates | 1 removed (same location and timestamp). |
| Weather | Invalid values | 291 out-of-range values set to missing. Rows kept. |
| Weather | Country names | Russia and three USA label variants standardised. |
| Weather | 2024 summary | Averaged per country, with the number of locations recorded. |
| Indian cities | Harmonisation | Column names, city labels and spellings unified. 848 rows. |
| Indian cities | Rates | Rate per 100,000 person-years, from the source Fraction column × 100,000. |
| Indian cities | Hyderabad | No population column, so no rates. Included in counts only. |
| Indian cities | Residual categories | "Other and Unspecified" and "CMD, O&U, LHM" kept in totals, excluded from site rankings. |

Outliers are flagged with the IQR rule and kept. Precipitation is zero on most readings, so IQR is not meaningful for it.

## Objectives

1. Distribution of records by cancer type, stage, age and gender
2. Year-wise variation in records, 2015–2024
3. Age distribution by cancer type
4. Gender comparison of cancer types and stages
5. Differences in record frequency across countries
6. Cancer stage and survival years
7. Risk factors across cancer types
8. GDP per capita and 2024 records
9. Male and female life expectancy and 2024 records
10. Weather and air quality and 2024 records
11. (India) Cancer incidence rates and dominant sites across eight Indian cities

## Key results

- Global data: no statistically significant association found for stage, risk factors, GDP, life expectancy or weather. Tests use n = 10 countries for 2024 comparisons.
- Global data appears synthetic (near-uniform distributions and near-zero correlations), so its results describe the file rather than real cancer patterns.
- India: Thiruvananthapuram has the highest rate for both sexes (about 150 per 100,000 person-years). Breast cancer leads for women in six of seven cities. Oral and pharyngeal sites are about 15–24% of male incidence.

## Limitations

- The global cancer file appears synthetic.
- Global counts are sample records, not incidence rates.
- Only 10 countries match across datasets, so the 2024 correlations are indicative only.
- Weather covers 1–6 locations per country and only 2024 is used.
- Indian rates are cumulative over ages 0–75+ and are not age-standardised.
- Hyderabad has no population data, so it has no rates.
- The Indian source tables use different time windows; rates adjust for this, but comparisons remain approximate.

## Notes

- Hyderabad's state is set to Telangana from its district name, since the file has no state column.
- Rates are cases per 100,000 person-years, not crude population rates.