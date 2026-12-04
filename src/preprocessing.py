import numpy as np
import pandas as pd

from src import config as cfg
from src.utils import iqr_table, missing_table

LOG = []


def log(dataset, step, before, after, note=""):
    LOG.append({"dataset": dataset, "step": step, "rows_before": before,
                "rows_after": after, "note": note})


def clean_cancer(raw):
    df = raw.copy()
    n = len(df)
    for col in ["Patient_ID", "Gender", "Country_Region", "Cancer_Type", "Cancer_Stage"]:
        df[col] = df[col].astype(str).str.strip()
    df["Gender"] = df["Gender"].str.title()

    exact = df.duplicated().sum()
    df = df.drop_duplicates()
    repeated = df["Patient_ID"].duplicated().sum()
    df = df.drop_duplicates("Patient_ID")
    log("cancer", "remove duplicates", n, len(df), f"{exact} exact, {repeated} repeated IDs")

    df["Age"] = pd.to_numeric(df["Age"], errors="coerce").astype("Int64")
    df["Year"] = pd.to_numeric(df["Year"], errors="coerce").astype("Int64")
    df["Gender"] = pd.Categorical(df["Gender"], categories=cfg.GENDERS)
    df["Cancer_Stage"] = pd.Categorical(df["Cancer_Stage"], categories=cfg.STAGES, ordered=True)
    df["Cancer_Type"] = df["Cancer_Type"].astype("category")
    df["Country_Region"] = df["Country_Region"].replace(cfg.CANCER_COUNTRY_MAP)

    valid = df["Year"].between(2015, 2024) & df["Gender"].notna() & df["Cancer_Stage"].notna()
    for col, (lo, hi) in cfg.CANCER_RANGES.items():
        df[col] = pd.to_numeric(df[col], errors="coerce")
        valid &= df[col].between(lo, hi)
    valid = valid.fillna(False)
    n_before = len(df)
    df = df[valid]
    log("cancer", "remove invalid entries", n_before, len(df))

    missing_table(df).to_csv(cfg.TABLES / "cancer_missing.csv")
    iqr_table(df, list(cfg.CANCER_RANGES)).to_csv(cfg.TABLES / "cancer_outliers.csv", index=False)
    return df


def clean_country(raw):
    df = raw[[c for c in cfg.COUNTRY_COLS if c in raw.columns]].copy()
    n = len(df)
    df["name"] = df["name"].str.strip()

    exact = df.duplicated().sum()
    df = df.drop_duplicates()
    log("country", "remove duplicates", n, len(df), f"{exact} exact duplicates")

    numeric = [c for c in df.columns if c not in ["name", "iso2", "region"]]
    df[numeric] = df[numeric].apply(pd.to_numeric, errors="coerce")

    missing = missing_table(df)
    missing.to_csv(cfg.TABLES / "country_missing.csv")
    df = df.drop(columns=missing.index[missing.pct > cfg.MAX_MISSING_PCT])

    valid = (df["population"].isna() | (df["population"] > 0))
    for col in ["life_expectancy_male", "life_expectancy_female"]:
        valid &= df[col].isna() | df[col].between(0, 110)
    n_before = len(df)
    df = df[valid]
    log("country", "remove invalid entries", n_before, len(df))
    return df


def clean_weather(raw):
    df = raw.copy()
    n = len(df)
    df["country"] = df["country"].str.strip().replace(cfg.WEATHER_COUNTRY_MAP)
    df["last_updated"] = pd.to_datetime(df["last_updated"], format="%Y-%m-%d %H:%M", errors="coerce")
    df = df.dropna(subset=["last_updated"])
    log("weather", "parse timestamps", n, len(df))

    n_before = len(df)
    df = df.drop_duplicates(["location_name", "country", "last_updated"])
    log("weather", "remove duplicates", n_before, len(df), "same location and timestamp")

    for col, (lo, hi) in cfg.WEATHER_RANGES.items():
        df[col] = pd.to_numeric(df[col], errors="coerce")
        df.loc[~df[col].between(lo, hi), col] = np.nan

    missing_table(df).to_csv(cfg.TABLES / "weather_missing.csv")
    iqr_table(df, cfg.WEATHER_COLS).to_csv(cfg.TABLES / "weather_outliers.csv", index=False)
    return df


def weather_by_country(weather, year):
    w = weather[weather.last_updated.dt.year == year]
    groups = w.groupby("country")
    out = groups[cfg.WEATHER_COLS].mean()
    out["n_locations"] = groups["location_name"].nunique()
    return out.reset_index().rename(columns={"country": "Country"})


def analysis_table(cancer, country, weather_agg, year):
    counts = (cancer[cancer.Year == year].groupby("Country_Region").size()
              .rename("cancer_records").reset_index()
              .rename(columns={"Country_Region": "Country"}))
    merged = counts.merge(country, left_on="Country", right_on="name", how="left")
    merged = merged.drop(columns="name").merge(weather_agg, on="Country", how="left")
    return merged


def main():
    for folder in [cfg.PROCESSED, cfg.TABLES, cfg.FIGURES]:
        folder.mkdir(parents=True, exist_ok=True)

    cancer_raw = pd.read_csv(cfg.CANCER_FILE)
    country_raw = pd.read_csv(cfg.COUNTRY_FILE, low_memory=False)
    weather_raw = pd.read_csv(cfg.WEATHER_FILE, low_memory=False)

    cancer = clean_cancer(cancer_raw)
    country = clean_country(country_raw)
    weather = clean_weather(weather_raw)
    weather_agg = weather_by_country(weather, cfg.YEAR)
    analysis = analysis_table(cancer, country, weather_agg, cfg.YEAR)

    cancer.to_csv(cfg.PROCESSED / "cancer_clean.csv", index=False)
    country.to_csv(cfg.PROCESSED / "country_clean.csv", index=False)
    weather.to_csv(cfg.PROCESSED / "weather_clean.csv", index=False)
    analysis.to_csv(cfg.PROCESSED / f"analysis_{cfg.YEAR}.csv", index=False)

    log_df = pd.DataFrame(LOG)
    log_df.to_csv(cfg.TABLES / "cleaning_log.csv", index=False)
    print(log_df.to_string(index=False))


if __name__ == "__main__":
    main()
