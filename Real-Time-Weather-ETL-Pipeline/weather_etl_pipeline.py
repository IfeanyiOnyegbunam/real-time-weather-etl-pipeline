import os
import requests
import pandas as pd
from dotenv import load_dotenv


# Load environment variables
load_dotenv()

API_KEY = os.getenv("OPENWEATHER_API_KEY")

cities = ["Lagos", "London", "New York"]

base_url = "https://api.openweathermap.org/data/2.5/weather"


# --------------------------------------------------
# 1. EXTRACT
# --------------------------------------------------

def extract_weather_data():
    raw_weather_data = []

    for city in cities:
        params = {
            "q": city,
            "appid": API_KEY,
            "units": "metric"
        }

        response = requests.get(base_url, params=params)

        if response.status_code == 200:
            data = response.json()
            raw_weather_data.append(data)
            print(f"{city}: Data extracted successfully")
        else:
            print(
                f"{city}: Failed to extract data - "
                f"Status code {response.status_code}"
            )

    return raw_weather_data


# --------------------------------------------------
# 2. TRANSFORM
# --------------------------------------------------

def transform_weather_data(raw_weather_data):
    weather_data = []

    for data in raw_weather_data:
        weather_data.append({
            "City": data["name"],
            "Temperature (°C)": data["main"]["temp"],
            "Humidity (%)": data["main"]["humidity"],
            "Weather Condition": data["weather"][0]["main"],
            "Wind Speed (m/s)": data["wind"]["speed"],
            "Date & Time": pd.to_datetime(data["dt"], unit="s")
        })

    weather_df = pd.DataFrame(weather_data)

    return weather_df


# --------------------------------------------------
# 3. DATA QUALITY CHECKS
# --------------------------------------------------

def check_data_quality(weather_df):
    print("\nData Types:")
    print(weather_df.dtypes)

    print("\nMissing Values:")
    print(weather_df.isnull().sum())

    print("\nDuplicate Rows:", weather_df.duplicated().sum())


# --------------------------------------------------
# 4. LOAD
# --------------------------------------------------

def load_weather_data(weather_df):
    weather_df.to_csv("weather_data.csv", index=False)
    weather_df.to_excel("weather_data.xlsx", index=False)

    print("\nWeather data saved successfully as CSV and Excel.")

    loaded_weather_df = pd.read_csv("weather_data.csv")

    return loaded_weather_df


# --------------------------------------------------
# 5. BASIC ANALYSIS
# --------------------------------------------------

def analyze_weather_data(weather_df):

    print("\nWeather Comparison:")
    print(
        weather_df[
            [
                "City",
                "Temperature (°C)",
                "Humidity (%)",
                "Wind Speed (m/s)"
            ]
        ].sort_values(
            "Temperature (°C)",
            ascending=False
        )
    )

    highest_temperature = weather_df.loc[
        weather_df["Temperature (°C)"].idxmax()
    ]

    highest_humidity = weather_df.loc[
        weather_df["Humidity (%)"].idxmax()
    ]

    highest_wind = weather_df.loc[
        weather_df["Wind Speed (m/s)"].idxmax()
    ]

    print(
        f"\nHighest temperature: "
        f"{highest_temperature['City']} "
        f"({highest_temperature['Temperature (°C)']}°C)"
    )

    print(
        f"Highest humidity: "
        f"{highest_humidity['City']} "
        f"({highest_humidity['Humidity (%)']}%)"
    )

    print(
        f"Highest wind speed: "
        f"{highest_wind['City']} "
        f"({highest_wind['Wind Speed (m/s)']} m/s)"
    )

    weather_condition_counts = (
        weather_df["Weather Condition"]
        .value_counts()
        .rename_axis("Weather Condition")
        .reset_index(name="Number of Cities")
    )

    print("\nWeather Conditions:")
    print(weather_condition_counts)

    warmest_temperature = weather_df["Temperature (°C)"].max()
    coolest_temperature = weather_df["Temperature (°C)"].min()

    temperature_difference = (
        warmest_temperature - coolest_temperature
    )

    print(f"\nWarmest temperature: {warmest_temperature:.2f}°C")
    print(f"Coolest temperature: {coolest_temperature:.2f}°C")
    print(
        f"Temperature difference: "
        f"{temperature_difference:.2f}°C"
    )


# --------------------------------------------------
# 6. RUN ETL PIPELINE
# --------------------------------------------------

def run_etl_pipeline():

    print("Starting Weather ETL Pipeline...\n")

    # Extract
    raw_weather_data = extract_weather_data()

    # Transform
    weather_df = transform_weather_data(raw_weather_data)

    print("\nTransformed Weather Data:")
    print(weather_df)

    # Data quality checks
    check_data_quality(weather_df)

    # Load
    loaded_weather_df = load_weather_data(weather_df)

    # Basic analysis
    analyze_weather_data(loaded_weather_df)

    print("\nETL pipeline completed successfully.")


if __name__ == "__main__":
    run_etl_pipeline()