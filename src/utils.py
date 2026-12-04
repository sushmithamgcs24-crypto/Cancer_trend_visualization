import pandas as pd


def missing_table(df):
    missing = df.isna().sum()
    pct = (100 * missing / len(df)).round(2)
    table = pd.DataFrame({"missing": missing, "pct": pct})
    return table[table.missing > 0].sort_values("pct", ascending=False)


def iqr_table(df, columns):
    rows = []
    for col in columns:
        s = df[col].dropna()
        q1, q3 = s.quantile([0.25, 0.75])
        low, high = q1 - 1.5 * (q3 - q1), q3 + 1.5 * (q3 - q1)
        n = int(((s < low) | (s > high)).sum())
        rows.append({"column": col, "lower": low, "upper": high,
                     "outliers": n, "pct": round(100 * n / len(s), 2)})
    return pd.DataFrame(rows)
