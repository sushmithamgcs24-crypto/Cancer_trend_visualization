from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
PROCESSED = ROOT / "data" / "processed"
TABLES = ROOT / "reports" / "tables"
FIGURES = ROOT / "reports" / "figures"
INDIA_RAW = RAW

CANCER_FILE = RAW / "global_cancer_patients_2015_2024.csv"
COUNTRY_FILE = RAW / "country_data.csv"
WEATHER_FILE = RAW / "GlobalWeatherRepository.CSV"

YEAR = 2024

CANCER_COUNTRY_MAP = {"UK": "United Kingdom", "USA": "United States", "Russia": "Russian Federation"}
WEATHER_COUNTRY_MAP = {
    "Russia": "Russian Federation",
    "United States of America": "United States",
    "USA United States of America": "United States",
}

STAGES = ["Stage 0", "Stage I", "Stage II", "Stage III", "Stage IV"]
GENDERS = ["Male", "Female", "Other"]

CANCER_RANGES = {
    "Age": (0, 120), "Genetic_Risk": (0, 10), "Air_Pollution": (0, 10),
    "Alcohol_Use": (0, 10), "Smoking": (0, 10), "Obesity_Level": (0, 10),
    "Treatment_Cost_USD": (0, 1_000_000), "Survival_Years": (0, 100),
    "Target_Severity_Score": (0, 10),
}

WEATHER_RANGES = {
    "latitude": (-90, 90), "longitude": (-180, 180),
    "temperature_celsius": (-90, 60), "humidity": (0, 100), "cloud": (0, 100),
    "pressure_mb": (800, 1100), "wind_kph": (0, 400), "precip_mm": (0, 1000),
    "uv_index": (0, 20), "visibility_km": (0, 100),
    "air_quality_PM2.5": (0, 1000), "air_quality_PM10": (0, 1500),
    "air_quality_Ozone": (0, 1000),
}
WEATHER_COLS = [
    "temperature_celsius", "humidity", "precip_mm", "wind_kph", "cloud",
    "uv_index", "air_quality_PM2.5", "air_quality_PM10", "air_quality_Ozone",
]

COUNTRY_COLS = [
    "name", "iso2", "region", "population", "gdp", "gdp_per_capita",
    "life_expectancy_male", "life_expectancy_female", "infant_mortality",
    "pop_density", "urban_population", "fertility", "co2_emissions",
]
MAX_MISSING_PCT = 40

INDIA_CITY_MAP = {
    "Hyderabad District": "Hyderabad",
    "Kollam District": "Kollam",
    "Patiala District": "Patiala",
    "Thiruvanathapuram": "Thiruvananthapuram",
}
INDIA_STATE_FILL = {"Hyderabad": "Telangana"}
INDIA_SITE_MAP = {
    "Small Intenstine": "Small Intestine",
    "Other skin": "Other Skin",
    "Oseophagus": "Oesophagus",
}
INDIA_RESIDUAL = ["Other and Unspecified", "CMD, O&U, LHM"]
