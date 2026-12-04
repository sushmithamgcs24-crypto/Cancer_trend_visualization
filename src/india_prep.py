import re

import pandas as pd

from src import config as cfg


def load_file(path):
    raw = pd.read_csv(path)
    raw.columns = [re.sub(r"\s+", " ", c).strip() for c in raw.columns]
    cases = next(c for c in raw.columns if "Incident Cancer" in c)
    fraction = [c for c in raw.columns if "Fraction of Total Population" in c]
    return pd.DataFrame({
        "city": raw["City"].str.strip(),
        "state": raw["State"].str.strip() if "State" in raw else None,
        "sex": raw["Sex"].str.strip().str.title(),
        "site": raw["Site of Cancer"].str.strip(),
        "cases": pd.to_numeric(raw[cases], errors="coerce"),
        "time_frame": raw["Time-Frame"].str.strip(),
        "age_range": raw["Cumulative Age Range"].str.replace(" ", "", regex=False),
        "fraction": pd.to_numeric(raw[fraction[0]], errors="coerce") if fraction else None,
    })


def main():
    cfg.PROCESSED.mkdir(parents=True, exist_ok=True)
    cfg.TABLES.mkdir(parents=True, exist_ok=True)

    files = sorted(cfg.INDIA_RAW.glob("*Sheet1.csv"))
    df = pd.concat([load_file(f) for f in files], ignore_index=True)

    df["city"] = df["city"].replace(cfg.INDIA_CITY_MAP)
    df["state"] = df["state"].fillna(df["city"].map(cfg.INDIA_STATE_FILL))
    df["site"] = df["site"].replace(cfg.INDIA_SITE_MAP).str.replace(r"\s+", " ", regex=True)

    years = df["time_frame"].str.extract(r"(\d{4})-(\d{4})").astype(int)
    df["start_year"], df["end_year"] = years[0], years[1]

    df = df.drop_duplicates(["city", "sex", "site"])
    df = df[df.cases.notna() & (df.cases >= 0)]

    df["rate_per_100k"] = df["fraction"] * 100_000
    df["is_residual"] = df["site"].isin(cfg.INDIA_RESIDUAL)
    df = df.drop(columns="fraction")

    df.to_csv(cfg.PROCESSED / "india_incidence_clean.csv", index=False)
    print(f"{len(files)} files, {len(df)} rows, {df.city.nunique()} cities")


if __name__ == "__main__":
    main()
