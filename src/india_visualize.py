import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

from src import config as cfg

ORAL = ["Lip", "Tongue", "Mouth", "Salivary Gland", "Tonsil", "Oth. Oropharynx",
        "Nasopharynx", "Hypopharynx", "Pharynx Unspecified"]
FEMALE_KEY = ["Breast", "Cervix Uteri", "Ovary etc", "Corpus Uteri"]
FIG = cfg.FIGURES / "india"


def save(fig, name):
    fig.tight_layout()
    fig.savefig(FIG / f"{name}.png", dpi=150)
    plt.close(fig)


def main():
    FIG.mkdir(parents=True, exist_ok=True)
    cfg.TABLES.mkdir(parents=True, exist_ok=True)
    data = pd.read_csv(cfg.PROCESSED / "india_incidence_clean.csv")
    named = data[~data.is_residual].dropna(subset=["rate_per_100k"])

    total = named.groupby(["city", "sex"]).rate_per_100k.sum().unstack().sort_values("Male", ascending=False)
    fig, ax = plt.subplots(figsize=(10, 5))
    total.plot(kind="bar", ax=ax, color=["#C44E52", "#4C72B0"], width=0.75)
    ax.set_title("Cancer incidence rate by city and sex (all named sites)")
    ax.set_ylabel("Cases per 100,000 person-years")
    ax.set_xlabel("")
    ax.tick_params(axis="x", rotation=30)
    save(fig, "india_1_total_rate_by_city_sex")
    total.round(1).to_csv(cfg.TABLES / "india_total_rate_by_city_sex.csv")

    for number, sex in [(2, "Male"), (3, "Female")]:
        pivot = named[named.sex == sex].pivot_table(index="site", columns="city", values="rate_per_100k")
        top = pivot.mean(axis=1).sort_values(ascending=False).head(12).index
        pivot = pivot.loc[top].sort_values(by=pivot.columns[0], ascending=False)
        fig, ax = plt.subplots(figsize=(11, 6))
        sns.heatmap(pivot, annot=True, fmt=".1f", cmap="Reds", ax=ax,
                    cbar_kws={"label": "cases per 100,000 person-years"})
        ax.set_title(f"Top 12 cancer sites by rate: {sex.lower()}s")
        ax.set_xlabel("")
        ax.set_ylabel("")
        save(fig, f"india_{number}_heatmap_{sex.lower()}_sites")

    women = named[(named.sex == "Female") & named.site.isin(FEMALE_KEY)]
    pivot = women.pivot_table(index="city", columns="site", values="rate_per_100k").fillna(0)
    pivot = pivot.loc[pivot.sum(axis=1).sort_values(ascending=False).index]
    colours = {"Breast": "#C44E52", "Cervix Uteri": "#4C72B0", "Corpus Uteri": "#55A868", "Ovary etc": "#8172B2"}
    fig, ax = plt.subplots(figsize=(10, 5))
    pivot.plot(kind="bar", stacked=True, ax=ax, color=[colours[c] for c in pivot.columns], edgecolor="white")
    ax.set_title("Women: key gynaecological and breast sites, rate by city")
    ax.set_ylabel("Cases per 100,000 person-years")
    ax.set_xlabel("")
    ax.tick_params(axis="x", rotation=30)
    ax.legend(title="Site", bbox_to_anchor=(1.02, 1), loc="upper left", fontsize=9)
    save(fig, "india_4_women_key_sites")

    men = named[named.sex == "Male"].copy()
    men["group"] = np.where(men.site.isin(ORAL), "Oral and pharyngeal", "All other sites")
    share = men.pivot_table(index="city", columns="group", values="rate_per_100k", aggfunc="sum")
    share = share.div(share.sum(axis=1), axis=0).mul(100).sort_values("Oral and pharyngeal", ascending=False)
    fig, ax = plt.subplots(figsize=(10, 5))
    share.plot(kind="bar", stacked=True, ax=ax, color=["#C44E52", "#9DB7D5"], edgecolor="white")
    ax.set_title("Men: share of incidence from oral and pharyngeal sites")
    ax.set_ylabel("% of male incidence rate")
    ax.set_xlabel("")
    ax.tick_params(axis="x", rotation=30)
    ax.legend(title="", bbox_to_anchor=(1.02, 1), loc="upper left")
    save(fig, "india_5_male_oral_share")

    residual = (100 * data[data.is_residual].groupby("city").cases.sum()
                / data.groupby("city").cases.sum()).sort_values()
    fig, ax = plt.subplots(figsize=(8, 4.5))
    residual.plot(kind="barh", ax=ax, color="#9DB7D5")
    ax.set_title("Residual or ill-defined cases, share of city total")
    ax.set_xlabel("% of cases")
    ax.set_ylabel("")
    save(fig, "india_6_residual_share")

    print("Saved", len(list(FIG.glob('*.png'))), "India figures to", FIG)


if __name__ == "__main__":
    main()
