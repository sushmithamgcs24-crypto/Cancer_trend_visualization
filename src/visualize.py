import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from scipy import stats

from src import config as cfg

sns.set_theme(style="whitegrid")


def save(fig, name):
    fig.tight_layout()
    fig.savefig(cfg.FIGURES / f"{name}.png", dpi=150)
    plt.close(fig)


def scatter_labels(ax, x, y, labels, xlabel, title):
    ax.scatter(x, y, color="#4C72B0")
    for xi, yi, text in zip(x, y, labels):
        ax.annotate(text, (xi, yi), fontsize=8, xytext=(4, 4), textcoords="offset points")
    rho, p = stats.spearmanr(x, y)
    ax.set_title(f"{title}\nSpearman rho = {rho:.2f}, p = {p:.3f}, n = {len(x)}")
    ax.set_xlabel(xlabel)
    ax.set_ylabel("Cancer records, 2024")


def main():
    cfg.FIGURES.mkdir(parents=True, exist_ok=True)
    cancer = pd.read_csv(cfg.PROCESSED / "cancer_clean.csv")
    cancer["Cancer_Stage"] = pd.Categorical(cancer.Cancer_Stage, categories=cfg.STAGES, ordered=True)
    analysis = pd.read_csv(cfg.PROCESSED / f"analysis_{cfg.YEAR}.csv").dropna(
        subset=["gdp_per_capita", "life_expectancy_male", "life_expectancy_female",
                "air_quality_PM2.5", "temperature_celsius"])

    # Missing values in country data
    missing = pd.read_csv(cfg.TABLES / "country_missing.csv", index_col=0)
    fig, ax = plt.subplots(figsize=(8, 4.5))
    missing["pct"].sort_values().plot(kind="barh", ax=ax, color="#4C72B0")
    ax.set_title("Missing values in country indicators")
    ax.set_xlabel("% missing")
    save(fig, "pre_country_missing")

    # Objective 1: distribution by cancer type, stage and gender
    fig, ax = plt.subplots(1, 3, figsize=(15, 4.5))
    sns.countplot(data=cancer, y="Cancer_Type", order=cancer.Cancer_Type.value_counts().index, ax=ax[0])
    sns.countplot(data=cancer, x="Cancer_Stage", ax=ax[1])
    sns.countplot(data=cancer, x="Gender", ax=ax[2])
    ax[0].set_title("Records by cancer type")
    ax[1].set_title("Records by cancer stage")
    ax[2].set_title("Records by gender")
    ax[1].tick_params(axis="x", rotation=30)
    save(fig, "obj1_distribution")

    # Objective 2: yearly counts
    yearly = cancer.groupby("Year").size()
    fig, ax = plt.subplots(figsize=(9, 4.5))
    ax.plot(yearly.index, yearly.values, marker="o")
    ax.axhline(yearly.mean(), ls="--", color="grey", label=f"mean = {yearly.mean():,.0f}")
    ax.set_title("Cancer records per year, 2015-2024")
    ax.set_xlabel("Year")
    ax.set_ylabel("Records")
    ax.legend()
    save(fig, "obj2_yearly_counts")

    # Objective 3: age by cancer type
    fig, ax = plt.subplots(figsize=(10, 4.8))
    sns.boxplot(data=cancer, x="Cancer_Type", y="Age", ax=ax, color="#9DB7D5")
    ax.set_title("Age by cancer type")
    ax.tick_params(axis="x", rotation=30)
    save(fig, "obj3_age_by_cancer_type")

    # Objective 4: gender composition
    fig, ax = plt.subplots(1, 2, figsize=(14, 5))
    for axis, col in zip(ax, ["Cancer_Type", "Cancer_Stage"]):
        pd.crosstab(cancer.Gender, cancer[col], normalize="index").mul(100).plot(
            kind="bar", stacked=True, ax=axis, colormap="Blues", edgecolor="white")
        axis.set_title(f"Gender by {col.replace('_', ' ').lower()}")
        axis.set_ylabel("% of gender group")
        axis.tick_params(axis="x", rotation=0)
        axis.legend(bbox_to_anchor=(1.02, 1), loc="upper left", fontsize=8)
    save(fig, "obj4_gender_composition")

    # Objective 5: records by country
    counts = cancer.Country_Region.value_counts()
    fig, ax = plt.subplots(figsize=(9, 5))
    sns.barplot(x=counts.values, y=counts.index, ax=ax, color="#4C72B0")
    ax.set_title("Cancer records per country (all years)")
    ax.set_xlabel("Records")
    ax.set_ylabel("")
    save(fig, "obj5_records_by_country")

    # Objective 6: survival by stage
    fig, ax = plt.subplots(figsize=(9, 4.8))
    sns.boxplot(data=cancer, x="Cancer_Stage", y="Survival_Years", ax=ax, color="#9DB7D5")
    means = cancer.groupby("Cancer_Stage", observed=True).Survival_Years.mean()
    ax.scatter(range(len(means)), means.values, color="#C44E52", zorder=3, label="mean")
    ax.set_title("Survival years by cancer stage")
    ax.legend()
    save(fig, "obj6_survival_by_stage")

    # Objective 7: risk factors
    risks = ["Genetic_Risk", "Air_Pollution", "Alcohol_Use", "Smoking", "Obesity_Level"]
    fig, ax = plt.subplots(figsize=(8, 5.5))
    sns.heatmap(cancer.groupby("Cancer_Type")[risks].mean(), annot=True, fmt=".2f", cmap="Blues", ax=ax)
    ax.set_title("Mean risk-factor score by cancer type")
    save(fig, "obj7_risk_heatmap")

    fig, ax = plt.subplots(figsize=(6, 5))
    sns.heatmap(cancer[risks].corr(), annot=True, fmt=".2f", cmap="RdBu_r", vmin=-1, vmax=1, ax=ax)
    ax.set_title("Correlation among risk factors")
    save(fig, "obj7_risk_correlation")

    # Objective 8: GDP
    fig, ax = plt.subplots(figsize=(7, 5))
    scatter_labels(ax, analysis.gdp_per_capita, analysis.cancer_records, analysis.Country,
                   "GDP per capita (USD)", "GDP per capita vs records")
    ax.set_xscale("log")
    save(fig, "obj8_gdp_vs_records")

    # Objective 9: life expectancy
    fig, ax = plt.subplots(1, 2, figsize=(12, 5))
    scatter_labels(ax[0], analysis.life_expectancy_male, analysis.cancer_records, analysis.Country,
                   "Male life expectancy (years)", "Male life expectancy")
    scatter_labels(ax[1], analysis.life_expectancy_female, analysis.cancer_records, analysis.Country,
                   "Female life expectancy (years)", "Female life expectancy")
    save(fig, "obj9_life_expectancy_vs_records")

    # Objective 10: weather
    fig, ax = plt.subplots(1, 2, figsize=(12, 5))
    scatter_labels(ax[0], analysis.temperature_celsius, analysis.cancer_records, analysis.Country,
                   "Mean temperature 2024 (°C)", "Temperature vs records")
    scatter_labels(ax[1], analysis["air_quality_PM2.5"], analysis.cancer_records, analysis.Country,
                   "Mean PM2.5 2024 (µg/m³)", "PM2.5 vs records")
    save(fig, "obj10_weather_vs_records")

    print("Saved", len(list(cfg.FIGURES.glob('*.png'))), "figures to", cfg.FIGURES)


if __name__ == "__main__":
    main()
